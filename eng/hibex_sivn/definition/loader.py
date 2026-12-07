"""Leitura do arquivo de definição: TOML, camada de estrutura (esquema) e modelo (ADR-0024)."""

from __future__ import annotations

import json
import re
import tomllib
from functools import cache
from pathlib import Path
from typing import Any

from hibex_sivn.definition.model import Definition
from hibex_sivn.schema import SchemaError, Validator

SCHEMA_PATH = Path(__file__).resolve().parents[2] / "schemas" / "sivn-network.schema.json"

# Até o Python 3.13, a linha e a coluna só aparecem no texto da exceção do tomllib.
_POSITION = re.compile(r"\s*\(at line (\d+), column (\d+)\)\s*$")


class ReadError(Exception):
    """O arquivo não pôde ser lido ou não é TOML válido."""


class StructureError(Exception):
    """O arquivo não segue o esquema. Traz todos os erros encontrados."""

    def __init__(self, errors: list[SchemaError], standard: str | None) -> None:
        super().__init__(f"{len(errors)} erro(s) de estrutura")
        self.errors = errors
        self.standard = standard


@cache
def load_schema() -> dict[str, Any]:
    with SCHEMA_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def _toml_error(exc: tomllib.TOMLDecodeError) -> ReadError:
    line = getattr(exc, "lineno", None)
    column = getattr(exc, "colno", None)
    message = str(getattr(exc, "msg", None) or exc)
    match = _POSITION.search(message)
    if match:
        line, column = int(match.group(1)), int(match.group(2))
        message = message[: match.start()]
    if line is None:
        return ReadError(f"TOML inválido: {message}")
    return ReadError(f"TOML inválido na linha {line}, coluna {column}: {message}")


def load_text(text: str) -> Definition:
    """Lê o conteúdo de um arquivo de definição e devolve o modelo validado na estrutura."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise _toml_error(exc) from exc

    validator = Validator(load_schema())
    errors = validator.validate(data)
    standard = data.get("standard") if isinstance(data.get("standard"), str) else None
    if errors:
        raise StructureError(errors, standard)
    return Definition.from_data(validator.apply_defaults(data))


def load(path: str | Path) -> Definition:
    """Lê um arquivo de definição do disco. Só lê: nunca altera o arquivo."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ReadError(f"arquivo não encontrado: {path}") from exc
    except IsADirectoryError as exc:
        raise ReadError(f"{path} é um diretório, não um arquivo") from exc
    except UnicodeDecodeError as exc:
        raise ReadError(f"o arquivo {path} não está em UTF-8") from exc
    except OSError as exc:
        raise ReadError(f"não foi possível ler {path}: {exc.strerror}") from exc
    return load_text(text)
