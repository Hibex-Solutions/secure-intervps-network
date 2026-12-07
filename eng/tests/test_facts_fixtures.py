"""Nenhum JSON de fatos entra no repositório com dados sensíveis (design §3 da node-spikes)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from hibex_sivn.facts.anonymize import find_leaks

FACTS_DIR = Path(__file__).resolve().parent / "fixtures" / "facts"


def leaks_in(directory: Path) -> dict[str, list[str]]:
    found = {}
    for path in sorted(directory.glob("*.json")):
        leaks = find_leaks(json.loads(path.read_text(encoding="utf-8")))
        if leaks:
            found[path.name] = leaks
    return found


class FixturesTest(unittest.TestCase):
    def test_committed_facts_have_no_sensitive_data(self) -> None:
        self.assertEqual(leaks_in(FACTS_DIR), {})

    def test_scanner_catches_planted_data(self) -> None:
        planted = {
            "areas": {
                "network": {
                    "addresses": {"output": "inet 51.38.12.34/24 link/ether fa:16:3e:00:00:01"}
                },
                "wireguard": {"allowed-ips": {"output": "Q" * 42 + "A= 10.50.1.2/32"}},
                "ipv6": {"x": {"output": "2a01:4f8:c17:1::1"}},
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "planted.json").write_text(json.dumps(planted), encoding="utf-8")
            Path(tmp, "clean.json").write_text(json.dumps({"a": "203.0.113.1"}), encoding="utf-8")
            found = leaks_in(Path(tmp))
        self.assertEqual(list(found), ["planted.json"])
        self.assertEqual(len(found["planted.json"]), 4)


if __name__ == "__main__":
    unittest.main()
