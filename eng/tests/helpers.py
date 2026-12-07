"""Utilitários dos testes: a definição de referência e a conversão de volta para TOML."""

from __future__ import annotations

import copy
import tomllib
from pathlib import Path
from typing import Any

FIXTURES = Path(__file__).resolve().parent / "fixtures"
VALID_MINIMAL = FIXTURES / "valid-minimal.toml"


def fake_key(char: str) -> str:
    """Uma chave pública WireGuard falsa, mas com formato válido."""
    return f"{char * 42}A="


def base_data() -> dict[str, Any]:
    """Os dados da rede mínima conforme, prontos para alterar em cada teste."""
    with VALID_MINIMAL.open("rb") as handle:
        return copy.deepcopy(tomllib.load(handle))


def _value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(value, list):
        return "[" + ", ".join(_value(item) for item in value) + "]"
    if isinstance(value, dict):
        return "{ " + ", ".join(f'"{k}" = {_value(v)}' for k, v in value.items()) + " }"
    return str(value)


def to_toml(data: dict[str, Any]) -> str:
    """Converte os dados de teste em TOML (só o necessário para estes testes)."""
    lines: list[str] = []

    def table(prefix: str, content: dict[str, Any]) -> None:
        scalars = {
            k: v
            for k, v in content.items()
            if not isinstance(v, dict)
            and not (isinstance(v, list) and v and isinstance(v[0], dict))
        }
        if prefix:
            lines.append(f"\n[{prefix}]")
        for key, value in scalars.items():
            lines.append(f'"{key}" = {_value(value)}')
        for key, value in content.items():
            name = f'{prefix}."{key}"' if prefix else f'"{key}"'
            if isinstance(value, dict):
                table(name, value)
            elif isinstance(value, list) and value and isinstance(value[0], dict):
                for item in value:
                    lines.append(f"\n[[{name}]]")
                    for k, v in item.items():
                        lines.append(f'"{k}" = {_value(v)}')

    table("", data)
    return "\n".join(lines) + "\n"


def evaluate_data(data: dict[str, Any]) -> list[Any]:
    """Carrega os dados como um arquivo de verdade e devolve os resultados das regras."""
    from hibex_sivn.definition import load_text
    from hibex_sivn.rules import evaluate

    return evaluate(load_text(to_toml(data)))


def findings(data: dict[str, Any], rule: str) -> list[Any]:
    """Os resultados de uma regra que não são `ok`."""
    return [r for r in evaluate_data(data) if r.rule == rule and r.level != "ok"]
