"""Regras de retenção de backup (área BKP)."""

from __future__ import annotations

from collections.abc import Iterator

from hibex_sivn.definition.model import Definition, Retention
from hibex_sivn.rules.base import Finding, fail
from hibex_sivn.rules.v0_1 import registry


@registry.rule("SIVN-BKP-008", "backup")
def retention_declared_or_default(definition: Definition) -> Iterator[Finding]:
    # O esquema garante inteiros positivos e o carregador aplica 7/5/12/5 a cada nível ausente.
    yield from ()


@registry.rule("SIVN-BKP-009", "backup")
def central_keeps_at_least_db(definition: Definition) -> Iterator[Finding]:
    for level in Retention.LEVELS:
        central = getattr(definition.central_retention, level)
        db = getattr(definition.db_retention, level)
        if central < db:
            yield fail(
                "rede",
                f"no nível {level}, o nó backup retém {central} (central_retention.{level}) e "
                f"os nós db retêm {db} (db_retention.{level}); o nó backup deve reter pelo menos "
                "tantos quanto os nós db",
            )
