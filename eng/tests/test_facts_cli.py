"""Cenários de ponta a ponta da spec `node-facts`, com o sistema simulado."""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from unittest import mock

from hibex_sivn import cli
from hibex_sivn.facts import collect
from hibex_sivn.facts.anonymize import find_leaks
from hibex_sivn.facts.catalog import QUERY_COMMANDS
from hibex_sivn.facts.system import Completed
from tests.facts_helpers import FakeSystem

PUBLIC_IP = "51.38.12.34"
PASSWD = (
    "root:x:0:0:root:/root:/bin/bash\n"
    "ubuntu:x:1000:1000::/home/ubuntu:/bin/bash\n"
    "admin-maria:x:1001:1001::/home/admin-maria:/bin/bash\n"
)
WG_KEY = "Q" * 42 + "A="


def node(**overrides: Any) -> FakeSystem:
    """Um nó simulado com o IP público em dois fatos, uma conta de pessoa e chaves."""
    commands: dict[tuple[str, ...], Any] = {argv: Completed(0, "", "") for argv in QUERY_COMMANDS}
    commands[("sshd", "-T")] = Completed(
        0, f"listenaddress {PUBLIC_IP}:22\nallowusers admin-maria\n", ""
    )
    commands[("ip", "-j", "addr")] = Completed(
        0, f'[{{"local": "{PUBLIC_IP}", "address": "fa:16:3e:12:34:56"}}]', ""
    )
    commands[("wg", "show", "all", "allowed-ips")] = Completed(
        0, f"sivn0\t{WG_KEY}\t10.50.1.2/32\n", ""
    )
    system = FakeSystem(
        commands=commands,
        files={"/etc/passwd": PASSWD, "/etc/os-release": 'PRETTY_NAME="Ubuntu 26.04 LTS"\n'},
        dirs={"/etc/ssh": ["sshd_config", "ssh_host_ed25519_key", "ssh_host_ed25519_key.pub"]},
        host="vps-1a2b3c",
    )
    for key, value in overrides.items():
        setattr(system, key, value)
    return system


def run(system: FakeSystem, *args: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with (
        mock.patch("hibex_sivn.facts.collect.RealSystem", return_value=system),
        contextlib.redirect_stdout(out),
        contextlib.redirect_stderr(err),
    ):
        code = cli.main(["facts", *args])
    return code, out.getvalue(), err.getvalue()


def fact(document: dict[str, Any], area: str, fact_id: str) -> dict[str, Any]:
    return document["areas"][area][fact_id]


class InvocationTest(unittest.TestCase):
    def test_stdout_is_one_json_document(self) -> None:
        code, out, _ = run(node())
        self.assertEqual(code, 0)
        document = json.loads(out)
        self.assertEqual(document["format"], 1)

    def test_output_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fatos.json"
            code, out, _ = run(node(), "--output", str(path))
            self.assertEqual((code, out), (0, ""))
            json.loads(path.read_text(encoding="utf-8"))

    def test_unwritable_output_exits_2(self) -> None:
        code, _, err = run(node(), "--output", "/nao/existe/fatos.json")
        self.assertEqual(code, 2)
        self.assertIn("não foi possível escrever", err)


class ReadOnlyTest(unittest.TestCase):
    def test_only_catalog_commands_are_run(self) -> None:
        system = node()
        run(system)
        self.assertTrue(system.calls)
        self.assertTrue(set(system.calls) <= QUERY_COMMANDS)


class UnavailableTest(unittest.TestCase):
    def test_docker_missing(self) -> None:
        installed = {argv[0] for argv in QUERY_COMMANDS} - {"docker"}
        code, out, _ = run(node(installed=installed))
        self.assertEqual(code, 0)
        docker = fact(json.loads(out), "docker", "info")
        self.assertEqual((docker["status"], docker["reason"]), ("unavailable", "not-found"))
        self.assertEqual(docker["detail"], "comando não encontrado")

    def test_without_root(self) -> None:
        code, out, err = run(node(root=False))
        self.assertEqual(code, 0)
        document = json.loads(out)
        self.assertFalse(document["running_as_root"])
        self.assertEqual(fact(document, "ssh", "effective-config")["reason"], "permission")
        self.assertEqual(fact(document, "firewall", "nft-ruleset")["reason"], "permission")
        self.assertEqual(fact(document, "os", "kernel")["status"], "ok")
        self.assertIn("sudo", err)

    def test_stuck_command_does_not_stop_collection(self) -> None:
        system = node()
        system.commands[("timedatectl", "show")] = subprocess.TimeoutExpired
        code, out, _ = run(system)
        self.assertEqual(code, 0)
        document = json.loads(out)
        self.assertEqual(fact(document, "time", "timedatectl")["reason"], "timeout")
        self.assertEqual(fact(document, "network", "routes")["status"], "ok")


class AnonymizationTest(unittest.TestCase):
    def test_public_ip_consistent_across_facts(self) -> None:
        _, out, _ = run(node())
        document = json.loads(out)
        self.assertNotIn(PUBLIC_IP, out)
        self.assertIn("203.0.113.1:22", fact(document, "ssh", "effective-config")["output"])
        self.assertIn('"203.0.113.1"', fact(document, "network", "addresses")["output"])

    def test_person_account_hostname_mac_and_keys(self) -> None:
        _, out, _ = run(node())
        self.assertNotIn("admin-maria", out)
        self.assertIn("admin-person-1:x:1001", out)
        self.assertIn("ubuntu:x:1000", out)
        self.assertNotIn("vps-1a2b3c", out)
        self.assertEqual(json.loads(out)["areas"]["host"]["hostname"]["output"], "node-host")
        self.assertNotIn("fa:16:3e", out)
        self.assertNotIn(WG_KEY, out)
        self.assertIn("ssh_host_ed25519_key", out)
        self.assertEqual(find_leaks(json.loads(out)), [])


class FormatTest(unittest.TestCase):
    def test_label_and_utc_time(self) -> None:
        document = collect(
            label="vm-local", system=node(), now=datetime(2026, 12, 7, 15, 4, 5, tzinfo=UTC)
        )
        self.assertEqual(document["label"], "vm-local")
        self.assertEqual(document["collected_at"], "2026-12-07T15:04:05Z")
        self.assertEqual(document["tool_version"], cli.__version__)

    def test_source_of_each_fact(self) -> None:
        document = collect(system=node())
        ssh = fact(document, "ssh", "effective-config")
        self.assertEqual(ssh["source"], "command: sshd -T")
        self.assertEqual(ssh["status"], "ok")
        self.assertEqual(fact(document, "os", "os-release")["source"], "file: /etc/os-release")
        for area in document["areas"].values():
            for item in area.values():
                self.assertEqual(
                    set(item), {"source", "status", "reason", "detail", "exit_code", "output"}
                )

    def test_sudoers_files_are_read_one_by_one(self) -> None:
        system = node()
        system.dirs["/etc/sudoers.d"] = ["90-cloud-init-users"]
        system.files["/etc/sudoers.d/90-cloud-init-users"] = "ubuntu ALL=(ALL) NOPASSWD:ALL\n"
        document = collect(system=system)
        self.assertIn(
            "NOPASSWD", fact(document, "users", "sudoers.d/90-cloud-init-users")["output"]
        )


if __name__ == "__main__":
    unittest.main()
