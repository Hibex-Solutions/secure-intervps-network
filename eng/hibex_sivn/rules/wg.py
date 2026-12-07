"""Verificações das chaves WireGuard que não têm ID na norma."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator

from hibex_sivn.definition.model import Definition
from hibex_sivn.rules.base import Finding, fail, warn
from hibex_sivn.rules.v0_1 import registry


@registry.rule("pending", None)
def pending_bootstrap(definition: Definition) -> Iterator[Finding]:
    for node in definition.nodes.values():
        if node.wg_public_key is None:
            yield warn(node.name, "sem wg_public_key (nó pendente de bootstrap)")
    for operator in definition.operators.values():
        if operator.wg_public_key is None:
            yield warn(operator.name, "sem wg_public_key (operador pendente de bootstrap)")


@registry.rule("duplicate-key", None)
def unique_public_keys(definition: Definition) -> Iterator[Finding]:
    holders: dict[str, list[str]] = defaultdict(list)
    peers = [*definition.nodes.values(), *definition.operators.values()]
    for peer in peers:
        if peer.wg_public_key is not None:
            holders[peer.wg_public_key].append(peer.name)
    for names in holders.values():
        if len(names) > 1:
            yield fail("arquivo", f"a mesma wg_public_key aparece em {', '.join(names)}")
