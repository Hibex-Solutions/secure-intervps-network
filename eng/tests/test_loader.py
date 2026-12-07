"""Leitura do arquivo e valores padrão (spec `definition-file`)."""

from __future__ import annotations

import tempfile
import unittest
from ipaddress import IPv4Address
from pathlib import Path

from hibex_sivn.definition import ReadError, StructureError, load, load_text
from tests.helpers import VALID_MINIMAL, base_data, to_toml


class ReadTest(unittest.TestCase):
    def test_invalid_toml_reports_line_and_column(self) -> None:
        text = VALID_MINIMAL.read_text().replace('role = "web"', 'role = "web')
        with self.assertRaises(ReadError) as ctx:
            load_text(text)
        self.assertRegex(str(ctx.exception), r"linha \d+, coluna \d+")

    def test_missing_file(self) -> None:
        with self.assertRaises(ReadError) as ctx:
            load("/nao/existe/sivn-network.toml")
        self.assertIn("arquivo não encontrado", str(ctx.exception))

    def test_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ReadError):
            load(tmp)

    def test_not_utf8(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sivn-network.toml"
            path.write_bytes(b'standard = "\xff"\n')
            with self.assertRaises(ReadError):
                load(path)

    def test_structure_errors_are_all_reported(self) -> None:
        data = base_data()
        del data["nodes"]["web-01"]["vpn_ip"]
        data["operators"]["maria"]["kind"] = "bot"
        with self.assertRaises(StructureError) as ctx:
            load_text(to_toml(data))
        paths = {error.path for error in ctx.exception.errors}
        self.assertEqual(paths, {"nodes.web-01.vpn_ip", "operators.maria.kind"})
        self.assertEqual(ctx.exception.standard, "0.1")

    def test_to_toml_round_trip(self) -> None:
        self.assertEqual(load_text(to_toml(base_data())), load(VALID_MINIMAL))


class ModelTest(unittest.TestCase):
    def test_reference_file(self) -> None:
        definition = load(VALID_MINIMAL)
        self.assertEqual(definition.standard, "0.1")
        self.assertEqual(list(definition.nodes), ["web-01", "db-01", "backup-01"])
        self.assertEqual(definition.nodes["db-01"].vpn_ip, IPv4Address("10.50.2.1"))
        self.assertEqual(definition.operators["maria"].kind, "person")


class DefaultsTest(unittest.TestCase):
    def test_default_port(self) -> None:
        self.assertEqual(load(VALID_MINIMAL).network.wg_port, 51820)

    def test_declared_port(self) -> None:
        data = base_data()
        data["network"]["wg_port"] = 51999
        self.assertEqual(load_text(to_toml(data)).network.wg_port, 51999)

    def test_service_defaults(self) -> None:
        service = load(VALID_MINIMAL).nodes["db-01"].services[0]
        self.assertEqual(service.protocol, "tcp")
        self.assertFalse(service.allow_operators)

    def test_backup_section_missing(self) -> None:
        definition = load(VALID_MINIMAL)
        for retention in (definition.db_retention, definition.central_retention):
            self.assertEqual(
                (retention.daily, retention.weekly, retention.monthly, retention.yearly),
                (7, 5, 12, 5),
            )

    def test_partial_retention_fills_missing_levels(self) -> None:
        data = base_data()
        data["backup"] = {"central_retention": {"monthly": 24}}
        definition = load_text(to_toml(data))
        self.assertEqual(definition.central_retention.monthly, 24)
        self.assertEqual(definition.central_retention.daily, 7)
        self.assertEqual(definition.db_retention.monthly, 12)

    def test_operators_optional(self) -> None:
        data = base_data()
        del data["operators"]
        self.assertEqual(load_text(to_toml(data)).operators, {})


if __name__ == "__main__":
    unittest.main()
