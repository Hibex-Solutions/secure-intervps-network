"""Executor do coletor: lista fixa, tempo-limite e motivos de indisponibilidade."""

from __future__ import annotations

import subprocess
import unittest

from hibex_sivn.facts.runner import Reason, RefusedCommand, Runner
from hibex_sivn.facts.system import Completed
from tests.facts_helpers import FakeSystem

ALLOWED = frozenset({("echo", "oi"), ("sshd", "-T"), ("systemctl", "is-active", "ufw")})


def runner(system: FakeSystem) -> Runner:
    return Runner(system, ALLOWED, timeout=1.0)


class AllowListTest(unittest.TestCase):
    def test_command_outside_list_is_refused_before_running(self) -> None:
        system = FakeSystem(commands={("rm", "-rf", "/"): Completed(0, "", "")})
        with self.assertRaises(RefusedCommand):
            runner(system).command(("rm", "-rf", "/"))
        self.assertEqual(system.calls, [])

    def test_allowed_command_runs(self) -> None:
        system = FakeSystem(commands={("echo", "oi"): Completed(0, "oi\n", "")})
        fact = runner(system).command(("echo", "oi"))
        self.assertTrue(fact.available)
        self.assertEqual(fact.output, "oi\n")
        self.assertEqual(fact.source, "command: echo oi")


class ReasonTest(unittest.TestCase):
    def test_not_found(self) -> None:
        fact = runner(FakeSystem(installed=set())).command(("echo", "oi"))
        self.assertEqual(fact.reason, Reason.NOT_FOUND)

    def test_needs_root_without_root_is_not_run(self) -> None:
        system = FakeSystem(commands={("sshd", "-T"): Completed(0, "x", "")}, root=False)
        fact = runner(system).command(("sshd", "-T"), needs_root=True)
        self.assertEqual(fact.reason, Reason.PERMISSION)
        self.assertEqual(system.calls, [])

    def test_permission_message_from_command(self) -> None:
        response = Completed(1, "", "permission denied while trying to connect")
        fact = runner(FakeSystem(commands={("echo", "oi"): response})).command(("echo", "oi"))
        self.assertEqual(fact.reason, Reason.PERMISSION)

    def test_timeout(self) -> None:
        system = FakeSystem(commands={("echo", "oi"): subprocess.TimeoutExpired})
        fact = runner(system).command(("echo", "oi"))
        self.assertEqual(fact.reason, Reason.TIMEOUT)

    def test_command_error(self) -> None:
        system = FakeSystem(commands={("echo", "oi"): Completed(5, "", "deu ruim")})
        fact = runner(system).command(("echo", "oi"))
        self.assertEqual((fact.reason, fact.detail, fact.exit_code), (Reason.ERROR, "deu ruim", 5))

    def test_accepted_nonzero_code(self) -> None:
        system = FakeSystem(
            commands={("systemctl", "is-active", "ufw"): Completed(3, "inactive\n", "")}
        )
        fact = runner(system).command(("systemctl", "is-active", "ufw"), ok_codes=frozenset({0, 3}))
        self.assertTrue(fact.available)
        self.assertEqual(fact.exit_code, 3)


class FileTest(unittest.TestCase):
    def test_file_reasons(self) -> None:
        system = FakeSystem(files={"/a": "conteúdo", "/b": PermissionError})
        r = runner(system)
        self.assertEqual(r.file("/a").output, "conteúdo")
        self.assertEqual(r.file("/b").reason, Reason.PERMISSION)
        self.assertEqual(r.file("/c").reason, Reason.NOT_FOUND)

    def test_directory_and_presence(self) -> None:
        system = FakeSystem(dirs={"/d": ["b", "a"], "/e": PermissionError})
        r = runner(system)
        self.assertEqual(r.directory("/d").output, ["a", "b"])
        self.assertEqual(r.directory("/e").reason, Reason.PERMISSION)
        self.assertIs(r.presence("/d").output, True)
        self.assertIs(r.presence("/x").output, False)

    def test_fact_json(self) -> None:
        fact = runner(FakeSystem(installed=set())).command(("echo", "oi"))
        self.assertEqual(
            fact.to_json(),
            {
                "source": "command: echo oi",
                "status": "unavailable",
                "reason": "not-found",
                "detail": "comando não encontrado",
                "exit_code": None,
                "output": None,
            },
        )


if __name__ == "__main__":
    unittest.main()
