"""Relatório do `validate`: texto para pessoas (pt-BR) e JSON para automação."""

from __future__ import annotations

import json
from dataclasses import dataclass, field

from hibex_sivn.rules import Level, Result
from hibex_sivn.schema import SchemaError

# Rótulos das verificações sem ID na norma, no relatório em texto.
CHECK_LABELS = {"pending": "pendente", "duplicate-key": "chave-repetida"}
LEVEL_LABELS = {Level.FAIL: "FALHA", Level.WARN: "AVISO", Level.OK: "OK"}
COLORS = {"FALHA": "31", "AVISO": "33", "OK": "32", "ERRO": "31"}


@dataclass
class Report:
    """Tudo o que o `validate` apurou sobre um arquivo."""

    file: str
    standard: str | None = None
    read_error: str | None = None
    structure_errors: list[SchemaError] = field(default_factory=list)
    results: list[Result] = field(default_factory=list)

    def count(self, level: Level) -> int:
        return sum(1 for result in self.results if result.level == level)

    @property
    def valid(self) -> bool:
        """O arquivo foi lido e tem a estrutura correta, então as regras foram avaliadas."""
        return self.read_error is None and not self.structure_errors

    @property
    def conformant(self) -> bool:
        return self.valid and self.count(Level.FAIL) == 0

    def to_json(self) -> str:
        document = {
            "standard": self.standard,
            "file": self.file,
            "read_error": self.read_error,
            "structure_errors": [
                {"path": error.path, "message": error.message} for error in self.structure_errors
            ],
            "results": [
                {
                    "rule": result.rule,
                    "level": result.level.value,
                    "subject": result.subject,
                    "message": result.message,
                    "link": result.link,
                }
                for result in self.results
            ],
            "conformant": self.conformant,
            "counts": {
                level.value: self.count(level) for level in (Level.FAIL, Level.WARN, Level.OK)
            },
        }
        return json.dumps(document, ensure_ascii=False, indent=2)

    def to_text(self, color: bool = False) -> str:
        def tag(label: str) -> str:
            padded = f"{label:<6}"
            return f"\033[{COLORS[label]}m{padded}\033[0m" if color else padded

        norm = f" (norma {self.standard})" if self.standard else ""
        lines = [f"Arquivo: {self.file}{norm}", ""]

        if self.read_error is not None:
            lines += [f"{tag('ERRO')} {self.read_error}", "", "Resultado: arquivo não lido"]
            return "\n".join(lines)

        if self.structure_errors:
            lines += [
                f"{tag('ERRO')} {error.path}: {error.message}" for error in self.structure_errors
            ]
            total = len(self.structure_errors)
            lines += [
                "",
                f"Resultado: ESTRUTURA INVÁLIDA ({_plural(total, 'erro', 'erros')}); "
                "as regras da norma não foram avaliadas",
            ]
            return "\n".join(lines)

        width = max((len(_rule_label(r.rule)) for r in self.results), default=0)
        for level in (Level.FAIL, Level.WARN):
            for result in self.results:
                if result.level != level:
                    continue
                label = f"{_rule_label(result.rule):<{width}}"
                text = f"{result.subject}: {result.message}"
                lines.append(f"{tag(LEVEL_LABELS[level])} {label}  {text}")
                if result.link:
                    lines.append(f"{'':<6} {'':<{width}}  {result.link}")
        ok = self.count(Level.OK)
        lines.append(f"{tag('OK')} {_plural(ok, 'regra cumprida', 'regras cumpridas')}")

        verdict = "CONFORME" if self.conformant else "NÃO CONFORME"
        fails = _plural(self.count(Level.FAIL), "falha", "falhas")
        warns = _plural(self.count(Level.WARN), "aviso", "avisos")
        lines += ["", f"Resultado: {verdict} ({fails}, {warns})"]
        return "\n".join(lines)


def _rule_label(rule: str) -> str:
    return CHECK_LABELS.get(rule, rule)


def _plural(count: int, singular: str, plural: str) -> str:
    return f"{count} {singular if count == 1 else plural}"
