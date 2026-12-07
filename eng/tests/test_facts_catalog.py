"""O catálogo só tem consultas: cada ferramenta só pode usar os seus subcomandos de leitura."""

from __future__ import annotations

import unittest

from hibex_sivn.facts.catalog import CATALOG, QUERY_COMMANDS, Command

# Ferramenta -> como reconhecer uma consulta. Acrescentar uma ferramenta exige revisar esta lista.
READ_ONLY = {
    "uname": lambda a: a == ("-r",),
    "dpkg-query": lambda a: a[0] == "-W",
    "systemctl": lambda a: a[0] in {"is-enabled", "is-active", "list-timers"},
    "sshd": lambda a: a == ("-T",),
    "ufw": lambda a: a[0] == "status",
    "nft": lambda a: a[0] == "list",
    "iptables-save": lambda a: a == (),
    "ip6tables-save": lambda a: a == (),
    "iptables": lambda a: a == ("-V",),
    "docker": lambda a: a[0] in {"version", "info"},
    "timedatectl": lambda a: a == ("show",),
    "ip": lambda a: a[0] == "-j" and a[1] in {"addr", "route"},
    "ss": lambda a: a == ("-tulpnH",),
    "wg": lambda a: a[0] == "show",
    "cloud-init": lambda a: a[0] == "status",
}


class CatalogTest(unittest.TestCase):
    def test_every_command_is_a_known_read_only_query(self) -> None:
        for argv in QUERY_COMMANDS:
            with self.subTest(argv=argv):
                self.assertIn(argv[0], READ_ONLY, "ferramenta nova: revise READ_ONLY")
                self.assertTrue(READ_ONLY[argv[0]](argv[1:]), "subcomando que não é consulta")

    def test_allow_list_is_derived_from_catalog(self) -> None:
        commands = {
            s.argv for area in CATALOG.values() for s in area.values() if isinstance(s, Command)
        }
        self.assertEqual(commands, QUERY_COMMANDS)

    def test_no_user_data_is_read(self) -> None:
        sources = [repr(s) for area in CATALOG.values() for s in area.values()]
        self.assertFalse(any("user-data" in s or "user_data" in s for s in sources))


if __name__ == "__main__":
    unittest.main()
