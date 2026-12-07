"""Camada 2 da validação: as regras da norma que se verificam só com o arquivo (ADR-0024)."""

from __future__ import annotations

from hibex_sivn.definition.model import Definition

# Os módulos de área registram as suas regras ao serem importados.
from hibex_sivn.rules import addr, bkp, role, wg  # noqa: F401
from hibex_sivn.rules.base import Finding, Level, Result, Rule
from hibex_sivn.rules.v0_1 import registry as _v0_1

# Ordem das áreas no relatório: a mesma da norma. Verificações sem ID vêm por último.
_AREA_ORDER = ("roles", "addressing", "firewall", "backup", None)


def _ordered(rules: list[Rule]) -> list[Rule]:
    return sorted(rules, key=lambda rule: (_AREA_ORDER.index(rule.area), rule.id))


KNOWN_STANDARDS: dict[str, list[Rule]] = {"0.1": _ordered(_v0_1.rules)}


def rules_for(standard: str) -> list[Rule]:
    """As verificações feitas no arquivo para uma versão da norma."""
    return KNOWN_STANDARDS[standard]


def evaluate(definition: Definition) -> list[Result]:
    """Avalia o arquivo. Cada regra da norma aparece como cumprida, com falha ou com aviso."""
    results: list[Result] = []
    for rule in rules_for(definition.standard):
        link = rule.link(definition.standard)
        findings = list(rule.check(definition))
        for finding in findings:
            results.append(Result(rule.id, finding.level, finding.subject, finding.message, link))
        if not findings and rule.normative:
            results.append(Result(rule.id, Level.OK, None, "cumprida", link))
    return results


__all__ = ["KNOWN_STANDARDS", "Finding", "Level", "Result", "Rule", "evaluate", "rules_for"]
