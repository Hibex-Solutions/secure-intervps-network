"""Regras de papel (área ROLE) e de serviços de banco (SIVN-FW-006)."""

from __future__ import annotations

from collections.abc import Iterator

from hibex_sivn.definition.model import Definition
from hibex_sivn.rules.base import Finding, fail
from hibex_sivn.rules.v0_1 import registry

ROLES = ("web", "db", "backup")


@registry.rule("SIVN-ROLE-001", "roles")
def exactly_one_role(definition: Definition) -> Iterator[Finding]:
    # O esquema já garante um único campo `role` com um dos valores aceitos.
    for node in definition.nodes.values():
        if node.role not in ROLES:
            yield fail(node.name, f"papel {node.role!r} não existe; aceitos: web, db e backup")


@registry.rule("SIVN-ROLE-002", "roles")
def one_node_per_role(definition: Definition) -> Iterator[Finding]:
    present = {node.role for node in definition.nodes.values()}
    for role in ROLES:
        if role not in present:
            yield fail(
                "rede", f"falta um nó `{role}`: a rede precisa de pelo menos um de cada papel"
            )


@registry.rule("SIVN-FW-006", "firewall")
def services_only_on_db(definition: Definition) -> Iterator[Finding]:
    for node in definition.nodes.values():
        if node.services and node.role != "db":
            names = ", ".join(service.name for service in node.services)
            yield fail(
                node.name,
                f"serviços de banco só existem em nós `db`, mas este nó é `{node.role}` "
                f"e declara: {names}",
            )
