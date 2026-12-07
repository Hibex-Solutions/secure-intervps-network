"""Anonimização dos fatos (spec node-facts, requisito Anonimização)."""

from __future__ import annotations

import unittest

from hibex_sivn.facts.anonymize import Anonymizer, find_leaks, person_accounts

PASSWD = """root:x:0:0:root:/root:/bin/bash
ubuntu:x:1000:1000:Ubuntu:/home/ubuntu:/bin/bash
admin-user:x:1001:1001::/home/admin-user:/bin/bash
admin-maria:x:1002:1002::/home/admin-maria:/bin/bash
deploy-user:x:1003:1003::/home/deploy-user:/bin/bash
joao:x:1004:1004::/home/joao:/bin/bash
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
"""
KEY = "Q" * 42 + "A="


class AddressTest(unittest.TestCase):
    def test_public_ipv4_is_consistent_across_facts(self) -> None:
        a = Anonymizer()
        first = a.text("inet 51.38.12.34/24 brd 51.38.12.255")
        second = a.text("ListenAddress 51.38.12.34")
        self.assertEqual(first, "inet 203.0.113.1/24 brd 203.0.113.2")
        self.assertEqual(second, "ListenAddress 203.0.113.1")

    def test_private_loopback_and_docker_ranges_stay(self) -> None:
        text = "10.50.1.1 172.17.0.1 192.168.1.5 127.0.0.1 169.254.1.1 100.64.0.1 0.0.0.0"
        self.assertEqual(Anonymizer().text(text), text)

    def test_public_ipv6(self) -> None:
        a = Anonymizer()
        out = a.text("inet6 2a01:4f8:c17:1::1/64 scope global; fe80::1/64 scope link; ::1")
        self.assertEqual(out, "inet6 2001:db8::1/64 scope global; fe80::1/64 scope link; ::1")
        self.assertEqual(a.text("2a01:4f8:c17:1:0::1"), "2001:db8::1")

    def test_time_and_versions_are_not_addresses(self) -> None:
        text = "12:34:56 docker 28.1.1 kernel 6.17.0-5-generic"
        self.assertEqual(Anonymizer().text(text), text)

    def test_mac(self) -> None:
        a = Anonymizer()
        out = a.text("link/ether fa:16:3e:12:34:56 brd ff:ff:ff:ff:ff:ff")
        self.assertEqual(out, "link/ether 00:00:5e:00:53:01 brd ff:ff:ff:ff:ff:ff")


class IdentityTest(unittest.TestCase):
    def test_hostname(self) -> None:
        a = Anonymizer(hostname="vps-1a2b3c")
        self.assertEqual(a.text("127.0.1.1 vps-1a2b3c"), "127.0.1.1 node-host")
        self.assertEqual(a.text("vps-1a2b3c-old"), "vps-1a2b3c-old")

    def test_person_accounts_are_replaced_and_norm_accounts_stay(self) -> None:
        names = person_accounts(PASSWD)
        self.assertEqual(names, ["admin-maria", "joao"])
        out = Anonymizer(accounts=names).text(PASSWD)
        self.assertIn("admin-person-1:x:1002", out)
        self.assertIn("/home/admin-person-1:", out)
        self.assertIn("person-1:x:1004", out)
        for kept in ("ubuntu:x:1000", "admin-user:x:1001", "deploy-user:x:1003", "root:x:0"):
            self.assertIn(kept, out)

    def test_account_as_whole_word_only(self) -> None:
        out = Anonymizer(accounts=["joao"]).text("joaozinho %joao ALL=(ALL) joao.txt")
        self.assertEqual(out, "joaozinho %person-1 ALL=(ALL) person-1.txt")


class KeyTest(unittest.TestCase):
    def test_wireguard_key(self) -> None:
        self.assertEqual(Anonymizer().text(f"peer: {KEY}"), "peer: <chave>")

    def test_ssh_key(self) -> None:
        out = Anonymizer().text("ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOx maria@laptop")
        self.assertEqual(out, "ssh-ed25519 <chave> maria@laptop")


class DocumentTest(unittest.TestCase):
    def test_whole_document_including_keys(self) -> None:
        a = Anonymizer(hostname="vps-1a2b3c", accounts=["admin-maria"])
        doc = {"dir": ["admin-maria", "README"], "51.38.12.34": {"out": "vps-1a2b3c"}, "n": 3}
        self.assertEqual(
            a.document(doc),
            {"dir": ["admin-person-1", "README"], "203.0.113.1": {"out": "node-host"}, "n": 3},
        )

    def test_find_leaks(self) -> None:
        clean = {"a": "203.0.113.7 00:00:5e:00:53:01 10.0.0.1 2001:db8::1 <chave>"}
        self.assertEqual(find_leaks(clean), [])
        dirty = {"a": ["51.38.12.34", "fa:16:3e:12:34:56", KEY, "2a01:4f8::1"]}
        self.assertEqual(len(find_leaks(dirty)), 4)

    def test_anonymized_output_has_no_leaks(self) -> None:
        raw = "51.38.12.34 2a01:4f8::1 fa:16:3e:12:34:56 " + KEY
        self.assertEqual(find_leaks(Anonymizer().text(raw)), [])


if __name__ == "__main__":
    unittest.main()
