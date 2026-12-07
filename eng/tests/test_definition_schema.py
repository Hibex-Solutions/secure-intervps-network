"""Cenários de estrutura da spec `definition-file`, validados contra o esquema publicado."""

from __future__ import annotations

import unittest
from typing import Any

from hibex_sivn.definition.loader import load_schema
from hibex_sivn.rules import KNOWN_STANDARDS
from hibex_sivn.schema import Validator, unsupported_keywords
from tests.helpers import base_data


def structure_errors(data: dict[str, Any]) -> dict[str, str]:
    return {error.path: error.message for error in Validator(load_schema()).validate(data)}


class SchemaFileTest(unittest.TestCase):
    def test_schema_uses_only_supported_keywords(self) -> None:
        self.assertEqual(unsupported_keywords(load_schema()), [])

    def test_schema_versions_match_rule_registry(self) -> None:
        self.assertEqual(
            sorted(load_schema()["properties"]["standard"]["enum"]), sorted(KNOWN_STANDARDS)
        )

    def test_reference_file_is_valid(self) -> None:
        self.assertEqual(structure_errors(base_data()), {})


class StructureScenarioTest(unittest.TestCase):
    def assert_error(self, data: dict[str, Any], path: str, *fragments: str) -> None:
        errors = structure_errors(data)
        self.assertIn(path, errors, f"erros encontrados: {errors}")
        for fragment in fragments:
            self.assertIn(fragment, errors[path])

    def test_missing_required_field(self) -> None:
        data = base_data()
        del data["nodes"]["web-01"]["vpn_ip"]
        self.assert_error(data, "nodes.web-01.vpn_ip", "campo obrigatório ausente")

    def test_wrong_type(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["services"][0]["port"] = "5432"
        self.assert_error(data, "nodes.db-01.services[0].port", "número inteiro")

    def test_typo_is_unknown_field(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["services"][0]["alow_roles"] = ["web"]
        self.assert_error(data, "nodes.db-01.services[0].alow_roles", "campo não previsto")

    def test_private_key_field_is_refused(self) -> None:
        data = base_data()
        data["nodes"]["web-01"]["wg_private_key"] = "..."
        self.assert_error(data, "nodes.web-01.wg_private_key", "campo não previsto")

    def test_unknown_field_at_every_level(self) -> None:
        for path in ([], ["network"], ["nodes", "web-01"], ["operators", "maria"], ["backup"]):
            with self.subTest(path=path):
                data = base_data()
                data.setdefault("backup", {})
                target = data
                for key in path:
                    target = target[key]
                target["extra"] = 1
                self.assert_error(data, ".".join([*path, "extra"]), "campo não previsto")

    def test_interface_name_is_not_configurable(self) -> None:
        data = base_data()
        data["network"]["wg_interface"] = "wg0"
        self.assert_error(data, "network.wg_interface", "campo não previsto")

    def test_invalid_node_name(self) -> None:
        data = base_data()
        data["nodes"]["Web_01"] = data["nodes"].pop("web-01")
        self.assert_error(data, "nodes.Web_01", "nome inválido", "hostname")

    def test_node_name_too_long(self) -> None:
        data = base_data()
        data["nodes"]["w" * 64] = data["nodes"].pop("web-01")
        self.assert_error(data, "nodes." + "w" * 64, "máximo é 63")

    def test_role_not_in_list(self) -> None:
        data = base_data()
        data["nodes"]["web-01"]["role"] = "cache"
        self.assert_error(data, "nodes.web-01.role", '"web", "db", "backup"')

    def test_operator_name_too_long(self) -> None:
        data = base_data()
        data["operators"]["m" * 27] = data["operators"].pop("maria")
        self.assert_error(data, "operators." + "m" * 27, "27 caracteres", "máximo é 26")

    def test_invalid_operator_kind(self) -> None:
        data = base_data()
        data["operators"]["maria"]["kind"] = "bot"
        self.assert_error(data, "operators.maria.kind", '"person", "automation"')

    def test_malformed_public_key(self) -> None:
        data = base_data()
        data["nodes"]["web-01"]["wg_public_key"] = "abc"
        self.assert_error(data, "nodes.web-01.wg_public_key", "chave pública WireGuard")

    def test_public_key_is_optional(self) -> None:
        data = base_data()
        del data["nodes"]["backup-01"]["wg_public_key"]
        del data["operators"]["maria"]["wg_public_key"]
        self.assertEqual(structure_errors(data), {})

    def test_service_invalid_source_role(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["services"][0]["allow_roles"] = ["cache"]
        self.assert_error(data, "nodes.db-01.services[0].allow_roles[0]", '"web", "db", "backup"')

    def test_service_port_range(self) -> None:
        for port in (0, 65536):
            with self.subTest(port=port):
                data = base_data()
                data["nodes"]["db-01"]["services"][0]["port"] = port
                self.assert_error(data, "nodes.db-01.services[0].port")

    def test_service_protocol(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["services"][0]["protocol"] = "sctp"
        self.assert_error(data, "nodes.db-01.services[0].protocol", '"tcp", "udp"')

    def test_retention_not_positive(self) -> None:
        data = base_data()
        data["backup"] = {"db_retention": {"daily": 0}}
        self.assert_error(data, "backup.db_retention.daily", "no mínimo 1")

    def test_unknown_standard(self) -> None:
        data = base_data()
        data["standard"] = "9.0"
        self.assert_error(data, "standard", '"9.0"', '"0.1"')

    def test_missing_standard(self) -> None:
        data = base_data()
        del data["standard"]
        self.assert_error(data, "standard", "campo obrigatório ausente")

    def test_invalid_addresses(self) -> None:
        for path, value in (
            (("nodes", "web-01", "vpn_ip"), "10.50.1.256"),
            (("nodes", "web-01", "public_ip"), "203.0.113"),
            (("network", "workload_cidr"), "10.50.0.0"),
        ):
            with self.subTest(path=path):
                data = base_data()
                target = data
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value
                self.assert_error(data, ".".join(path), "formato esperado")


if __name__ == "__main__":
    unittest.main()
