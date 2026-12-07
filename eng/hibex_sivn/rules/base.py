"""Tipos e registro das regras da camada 2 (ADR-0024): uma função por ID da norma."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from enum import StrEnum

from hibex_sivn.definition.model import Definition

SITE = "https://vpsnetwork.hibex.co"


class Level(StrEnum):
    """Nível de um resultado. Os valores são contrato da saída em JSON."""

    OK = "ok"
    WARN = "warn"
    FAIL = "fail"


@dataclass(frozen=True)
class Finding:
    """Um problema encontrado por uma regra: falha ou aviso."""

    level: Level
    subject: str
    message: str


@dataclass(frozen=True)
class Result:
    """Resultado de uma regra para um sujeito (nó, operador, rede ou arquivo)."""

    rule: str
    level: Level
    subject: str | None
    message: str
    link: str | None


Check = Callable[[Definition], Iterable[Finding]]


@dataclass(frozen=True)
class Rule:
    """Uma verificação do arquivo.

    `area` é o arquivo da área na norma (como `addressing`) e forma o link. Verificações sem ID
    na norma (como `pending`) têm `area` nula: não têm link e só aparecem quando acham algo.
    """

    id: str
    area: str | None
    check: Check

    @property
    def normative(self) -> bool:
        return self.area is not None

    def link(self, standard: str) -> str | None:
        if self.area is None:
            return None
        return f"{SITE}/v{standard}/standards/{self.area}#{self.id.lower()}"


def fail(subject: str, message: str) -> Finding:
    return Finding(Level.FAIL, subject, message)


def warn(subject: str, message: str) -> Finding:
    return Finding(Level.WARN, subject, message)


class Registry:
    """As regras verificadas para uma versão da norma, na ordem em que são registradas."""

    def __init__(self) -> None:
        self.rules: list[Rule] = []

    def rule(self, rule_id: str, area: str | None) -> Callable[[Check], Check]:
        def register(check: Check) -> Check:
            self.rules.append(Rule(rule_id, area, check))
            return check

        return register
