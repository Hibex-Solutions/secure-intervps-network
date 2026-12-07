"""Cenários das regras da norma na spec `definition-file`."""

from __future__ import annotations

import unittest

from hibex_sivn.rules import Level, rules_for
from tests.helpers import base_data, evaluate_data, fake_key, findings


class RegistryTest(unittest.TestCase):
    def test_reference_file_complies_with_every_rule(self) -> None:
        results = evaluate_data(base_data())
        normative = [rule.id for rule in rules_for("0.1") if rule.normative]
        self.assertEqual([r.rule for r in results], normative)
        self.assertTrue(all(r.level == Level.OK for r in results))

    def test_rules_verified_in_0_1(self) -> None:
        ids = {rule.id for rule in rules_for("0.1") if rule.normative}
        expected = {"SIVN-ROLE-001", "SIVN-ROLE-002", "SIVN-FW-006", "SIVN-BKP-008"}
        expected |= {f"SIVN-ADDR-00{n}" for n in range(1, 6)} | {"SIVN-BKP-009"}
        self.assertEqual(ids, expected)

    def test_links_point_to_declared_version(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["vpn_ip"] = "10.50.1.5"
        [result] = findings(data, "SIVN-ADDR-002")
        self.assertEqual(
            result.link, "https://vpsnetwork.hibex.co/v0.1/standards/addressing#sivn-addr-002"
        )


class RoleTest(unittest.TestCase):
    def test_missing_role(self) -> None:
        data = base_data()
        del data["nodes"]["backup-01"]
        [result] = findings(data, "SIVN-ROLE-002")
        self.assertEqual(result.level, Level.FAIL)
        self.assertIn("falta um nó `backup`", result.message)

    def test_more_than_one_node_per_role_is_allowed(self) -> None:
        data = base_data()
        data["nodes"]["web-02"] = {**data["nodes"]["web-01"], "vpn_ip": "10.50.1.2"}
        del data["nodes"]["web-02"]["wg_public_key"]
        self.assertEqual(findings(data, "SIVN-ROLE-002"), [])


class ServiceTest(unittest.TestCase):
    def test_service_on_web_node(self) -> None:
        data = base_data()
        data["nodes"]["web-01"]["services"] = [
            {"name": "redis", "port": 6379, "allow_roles": ["web"]}
        ]
        [result] = findings(data, "SIVN-FW-006")
        self.assertEqual(result.subject, "web-01")
        self.assertIn("só existem em nós `db`", result.message)


class AddressingTest(unittest.TestCase):
    def test_workload_range_not_slash16(self) -> None:
        data = base_data()
        data["network"]["workload_cidr"] = "10.50.0.0/24"
        [result] = findings(data, "SIVN-ADDR-001")
        self.assertIn("/16", result.message)

    def test_workload_range_with_host_bits(self) -> None:
        data = base_data()
        data["network"]["workload_cidr"] = "10.50.1.0/16"
        self.assertEqual(len(findings(data, "SIVN-ADDR-001")), 1)

    def test_node_outside_workload_range(self) -> None:
        data = base_data()
        data["nodes"]["web-01"]["vpn_ip"] = "10.60.1.1"
        [result] = findings(data, "SIVN-ADDR-001")
        self.assertEqual(result.subject, "web-01")
        self.assertEqual(findings(data, "SIVN-ADDR-002"), [])

    def test_wrong_role_octet(self) -> None:
        data = base_data()
        data["nodes"]["db-01"]["vpn_ip"] = "10.50.1.5"
        [result] = findings(data, "SIVN-ADDR-002")
        self.assertEqual(result.subject, "db-01")
        self.assertIn("10.50.2.x", result.message)

    def test_custom_workload_base(self) -> None:
        data = base_data()
        data["network"]["workload_cidr"] = "10.60.0.0/16"
        for name, ip in (
            ("web-01", "10.60.1.1"),
            ("db-01", "10.60.1.2"),
            ("backup-01", "10.60.3.1"),
        ):
            data["nodes"][name]["vpn_ip"] = ip
        [result] = findings(data, "SIVN-ADDR-002")
        self.assertIn("10.60.2.x", result.message)

    def test_last_octet(self) -> None:
        for ip in ("10.50.1.0", "10.50.1.255"):
            with self.subTest(ip=ip):
                data = base_data()
                data["nodes"]["web-01"]["vpn_ip"] = ip
                [result] = findings(data, "SIVN-ADDR-002")
                self.assertIn("entre 1 e 254", result.message)

    def test_wrong_operator_kind_octet(self) -> None:
        data = base_data()
        data["operators"]["ci"] = {"kind": "automation", "vpn_ip": "172.16.1.9"}
        [result] = findings(data, "SIVN-ADDR-003")
        self.assertEqual(result.subject, "ci")
        self.assertIn("172.16.2.x", result.message)

    def test_operator_outside_range_and_bad_range(self) -> None:
        data = base_data()
        data["operators"]["maria"]["vpn_ip"] = "172.20.1.1"
        [result] = findings(data, "SIVN-ADDR-003")
        self.assertIn("fora da faixa", result.message)
        data["network"]["operator_cidr"] = "172.16.0.0/12"
        [result] = findings(data, "SIVN-ADDR-003")
        self.assertIn("/16", result.message)

    def test_repeated_address(self) -> None:
        data = base_data()
        data["network"]["operator_cidr"] = "10.50.0.0/16"
        data["operators"]["maria"]["vpn_ip"] = "10.50.1.1"
        [result] = findings(data, "SIVN-ADDR-004")
        self.assertIn("web-01", result.message)
        self.assertIn("maria", result.message)

    def test_overlapping_ranges(self) -> None:
        data = base_data()
        data["network"]["operator_cidr"] = "10.50.0.0/16"
        result = findings(data, "SIVN-ADDR-005")
        self.assertEqual([r.level for r in result], [Level.FAIL])

    def test_docker_overlap_is_warning(self) -> None:
        data = base_data()
        data["network"]["operator_cidr"] = "172.17.0.0/16"
        data["operators"]["maria"]["vpn_ip"] = "172.17.1.1"
        [result] = findings(data, "SIVN-ADDR-005")
        self.assertEqual(result.level, Level.WARN)
        self.assertIn("Docker", result.message)


class BackupTest(unittest.TestCase):
    def test_central_keeps_less(self) -> None:
        data = base_data()
        data["backup"] = {"central_retention": {"monthly": 6}}
        [result] = findings(data, "SIVN-BKP-009")
        self.assertIn("monthly", result.message)

    def test_central_keeps_more(self) -> None:
        data = base_data()
        data["backup"] = {"central_retention": {"monthly": 24}}
        self.assertEqual(findings(data, "SIVN-BKP-009"), [])


class KeyTest(unittest.TestCase):
    def test_pending_node_is_warning(self) -> None:
        data = base_data()
        del data["nodes"]["backup-01"]["wg_public_key"]
        [result] = findings(data, "pending")
        self.assertEqual(result.level, Level.WARN)
        self.assertEqual(result.subject, "backup-01")
        self.assertIn("pendente de bootstrap", result.message)
        self.assertIsNone(result.link)

    def test_repeated_key(self) -> None:
        data = base_data()
        data["operators"]["maria"]["wg_public_key"] = fake_key("A")
        [result] = findings(data, "duplicate-key")
        self.assertEqual(result.level, Level.FAIL)
        self.assertIn("web-01", result.message)
        self.assertIn("maria", result.message)


if __name__ == "__main__":
    unittest.main()
