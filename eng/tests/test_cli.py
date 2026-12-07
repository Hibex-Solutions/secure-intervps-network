"""Cenários de ponta a ponta da spec `validate-command`."""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

from hibex_sivn import cli
from tests.helpers import VALID_MINIMAL, base_data, to_toml

ENG = Path(__file__).resolve().parents[1]


def run_cli(*args: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main(list(args))
    return code, out.getvalue(), err.getvalue()


def run_process(*args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONPATH": str(ENG)}
    return subprocess.run(
        [sys.executable, "-m", "hibex_sivn", *args],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


class FileTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)

    def write(self, data: dict[str, Any], name: str = "sivn-network.toml") -> str:
        path = self.dir / name
        path.write_text(to_toml(data), encoding="utf-8")
        return str(path)


class UsageTest(unittest.TestCase):
    def test_without_command_is_usage_error(self) -> None:
        code, _, err = run_cli()
        self.assertEqual(code, cli.EXIT_ERROR)
        self.assertIn("COMANDO", err)

    def test_help_exits_ok(self) -> None:
        code, out, _ = run_cli("--help")
        self.assertEqual(code, cli.EXIT_OK)
        self.assertIn("validate", out)

    def test_unknown_option_is_usage_error(self) -> None:
        code, _, _ = run_cli("validate", "--nope")
        self.assertEqual(code, cli.EXIT_ERROR)


class InvocationTest(FileTestCase):
    def test_default_file_in_current_directory(self) -> None:
        self.write(base_data())
        process = run_process("validate", cwd=self.dir)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertIn("Arquivo: sivn-network.toml", process.stdout)
        self.assertIn("CONFORME", process.stdout)

    def test_missing_file(self) -> None:
        process = run_process("validate", cwd=self.dir)
        self.assertEqual(process.returncode, 2)
        self.assertIn("arquivo não encontrado", process.stdout)

    def test_file_is_not_changed(self) -> None:
        for data in (base_data(), {**base_data(), "extra": 1}):
            with self.subTest(valid="extra" not in data):
                path = Path(self.write(data))
                before = (path.read_bytes(), path.stat().st_mtime_ns)
                run_cli("validate", str(path))
                run_cli("validate", "--json", str(path))
                self.assertEqual((path.read_bytes(), path.stat().st_mtime_ns), before)
                self.assertEqual([p.name for p in self.dir.iterdir()], ["sivn-network.toml"])


class TextReportTest(FileTestCase):
    def test_rule_failure_line(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["vpn_ip"] = "10.50.1.5"
        code, out, _ = run_cli("validate", self.write(data))
        self.assertEqual(code, cli.EXIT_FAIL)
        [line] = [line for line in out.splitlines() if line.startswith("FALHA")]
        self.assertIn("SIVN-ADDR-002", line)
        self.assertIn("db-01", line)
        self.assertIn("10.50.2.x", line)
        self.assertIn("https://vpsnetwork.hibex.co/v0.1/standards/addressing#sivn-addr-002", out)
        self.assertIn("Resultado: NÃO CONFORME (1 falha, 0 avisos)", out)

    def test_conformant_with_warning(self) -> None:
        data = base_data()
        del data["nodes"]["backup-01"]["wg_public_key"]
        code, out, _ = run_cli("validate", self.write(data))
        self.assertEqual(code, cli.EXIT_OK)
        self.assertIn("AVISO  pendente", out)
        self.assertIn("Resultado: CONFORME (0 falhas, 1 aviso)", out)

    def test_rules_met_are_counted_not_listed(self) -> None:
        code, out, _ = run_cli("validate", str(VALID_MINIMAL))
        self.assertEqual(code, cli.EXIT_OK)
        self.assertIn("OK     10 regras cumpridas", out)
        self.assertNotIn("SIVN-", out)

    def test_structure_errors_with_path(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["services"][0]["port"] = "5432"
        code, out, _ = run_cli("validate", self.write(data))
        self.assertEqual(code, cli.EXIT_ERROR)
        self.assertIn(
            "ERRO   nodes.db-01.services[0].port: o valor deve ser um número inteiro", out
        )
        self.assertNotIn("SIVN-", out)

    def test_no_color_when_not_a_terminal(self) -> None:
        _, out, _ = run_cli("validate", str(VALID_MINIMAL))
        self.assertNotIn("\033[", out)


class JsonTest(FileTestCase):
    def json_of(self, *args: str) -> tuple[int, dict[str, Any]]:
        code, out, _ = run_cli("validate", "--json", *args)
        return code, json.loads(out)

    def test_failure(self) -> None:
        data = base_data()
        del data["nodes"]["backup-01"]
        code, document = self.json_of(self.write(data))
        self.assertEqual(code, cli.EXIT_FAIL)
        self.assertEqual(document["standard"], "0.1")
        self.assertFalse(document["conformant"])
        [result] = [r for r in document["results"] if r["rule"] == "SIVN-ROLE-002"]
        self.assertEqual(result["level"], "fail")
        self.assertEqual(result["subject"], "rede")
        self.assertTrue(result["link"].endswith("/v0.1/standards/roles#sivn-role-002"))
        self.assertEqual(document["counts"]["fail"], 1)

    def test_conformant_lists_every_rule(self) -> None:
        code, document = self.json_of(str(VALID_MINIMAL))
        self.assertEqual(code, cli.EXIT_OK)
        self.assertTrue(document["conformant"])
        self.assertEqual(document["counts"], {"fail": 0, "warn": 0, "ok": 10})
        self.assertEqual({r["level"] for r in document["results"]}, {"ok"})

    def test_structure_and_read_errors(self) -> None:
        code, document = self.json_of(self.write({**base_data(), "extra": 1}))
        self.assertEqual(code, cli.EXIT_ERROR)
        self.assertEqual(
            document["structure_errors"], [{"path": "extra", "message": "campo não previsto"}]
        )
        code, document = self.json_of(str(self.dir / "nao-existe.toml"))
        self.assertEqual(code, cli.EXIT_ERROR)
        self.assertIn("arquivo não encontrado", document["read_error"])

    def test_stdout_is_only_json(self) -> None:
        process = run_process("validate", "--json", str(VALID_MINIMAL), cwd=self.dir)
        json.loads(process.stdout)
        self.assertEqual(process.stderr, "")


class ExampleTemplateTest(unittest.TestCase):
    def test_example_validates_with_exit_0(self) -> None:
        template = ENG / "templates" / "sivn-network.example.toml"
        self.assertTrue(template.read_text().startswith("#:schema https://vpsnetwork.hibex.co/"))
        code, out, _ = run_cli("validate", str(template))
        self.assertEqual(code, cli.EXIT_OK, out)
        self.assertIn("Resultado: CONFORME (0 falhas, 4 avisos)", out)


class ExitCodeTest(FileTestCase):
    def pending(self) -> str:
        data = base_data()
        del data["nodes"]["backup-01"]["wg_public_key"]
        return self.write(data)

    def test_conformant_with_warning_exits_0(self) -> None:
        self.assertEqual(run_cli("validate", self.pending())[0], 0)

    def test_strict_exits_1_on_warning(self) -> None:
        self.assertEqual(run_cli("validate", "--strict", self.pending())[0], 1)

    def test_unknown_field_exits_2(self) -> None:
        self.assertEqual(run_cli("validate", self.write({**base_data(), "extra": 1}))[0], 2)

    def test_rule_failure_exits_1(self) -> None:
        data = base_data()
        data["operators"]["maria"]["vpn_ip"] = "172.16.1.1"
        data["operators"]["joao"] = {"kind": "person", "vpn_ip": "172.16.1.1"}
        code, out, _ = run_cli("validate", self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("SIVN-ADDR-004", out)

    def test_invalid_toml_exits_2(self) -> None:
        path = self.dir / "sivn-network.toml"
        path.write_text('standard = "0.1\n', encoding="utf-8")
        code, out, _ = run_cli("validate", str(path))
        self.assertEqual(code, 2)
        self.assertIn("linha 1", out)


if __name__ == "__main__":
    unittest.main()
