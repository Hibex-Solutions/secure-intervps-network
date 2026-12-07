"""Executor dos fatos: só comandos da lista fixa, com tempo-limite e motivo para cada falta."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any

from hibex_sivn.facts.system import System

TIMEOUT_SECONDS = 10.0

_PERMISSION_HINTS = (
    "permission denied",
    "operation not permitted",
    "must be root",
    "are you root",
    "need to be root",
    "requires root",
    "you need root",
)


class Reason(StrEnum):
    """Por que um fato ficou indisponível. Os valores são contrato do JSON."""

    NOT_FOUND = "not-found"
    PERMISSION = "permission"
    TIMEOUT = "timeout"
    ERROR = "error"


class RefusedCommand(Exception):
    """Tentativa de executar um comando que não está na lista de comandos de consulta."""


@dataclass
class Fact:
    """Um fato coletado: de onde veio, se foi obtido e o conteúdo."""

    source: str
    output: Any = None
    exit_code: int | None = None
    reason: Reason | None = None
    detail: str | None = None

    @property
    def available(self) -> bool:
        return self.reason is None

    def to_json(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "status": "ok" if self.available else "unavailable",
            "reason": self.reason.value if self.reason else None,
            "detail": self.detail,
            "exit_code": self.exit_code,
            "output": self.output,
        }


@dataclass
class Runner:
    """Executa só o que a lista permite e transforma cada falha num fato indisponível."""

    system: System
    allowed: frozenset[tuple[str, ...]]
    timeout: float = TIMEOUT_SECONDS
    root: bool = field(init=False)

    def __post_init__(self) -> None:
        self.root = self.system.is_root()

    def command(
        self,
        argv: tuple[str, ...],
        *,
        needs_root: bool = False,
        ok_codes: frozenset[int] = frozenset({0}),
    ) -> Fact:
        if argv not in self.allowed:
            raise RefusedCommand(f"comando fora da lista de consulta: {' '.join(argv)}")
        source = "command: " + " ".join(argv)
        if self.system.which(argv[0]) is None:
            return Fact(source, reason=Reason.NOT_FOUND, detail="comando não encontrado")
        if needs_root and not self.root:
            return Fact(source, reason=Reason.PERMISSION, detail="exige root")
        try:
            done = self.system.run(argv, self.timeout)
        except subprocess.TimeoutExpired:
            return Fact(source, reason=Reason.TIMEOUT, detail=f"passou de {self.timeout:g} s")
        except FileNotFoundError:
            return Fact(source, reason=Reason.NOT_FOUND, detail="comando não encontrado")
        except PermissionError:
            return Fact(source, reason=Reason.PERMISSION, detail="sem permissão para executar")
        if done.exit_code in ok_codes:
            return Fact(source, output=done.stdout, exit_code=done.exit_code)
        message = (done.stderr or done.stdout).strip()
        if any(hint in message.lower() for hint in _PERMISSION_HINTS):
            return Fact(source, exit_code=done.exit_code, reason=Reason.PERMISSION, detail=message)
        return Fact(source, exit_code=done.exit_code, reason=Reason.ERROR, detail=message)

    def file(self, path: str) -> Fact:
        source = "file: " + path
        try:
            return Fact(source, output=self.system.read_file(path))
        except FileNotFoundError:
            return Fact(source, reason=Reason.NOT_FOUND, detail="arquivo não encontrado")
        except PermissionError:
            return Fact(source, reason=Reason.PERMISSION, detail="sem permissão de leitura")
        except IsADirectoryError:
            return Fact(source, reason=Reason.ERROR, detail="é um diretório")

    def directory(self, path: str) -> Fact:
        source = "dir: " + path
        try:
            return Fact(source, output=self.system.list_dir(path))
        except FileNotFoundError:
            return Fact(source, reason=Reason.NOT_FOUND, detail="diretório não encontrado")
        except PermissionError:
            return Fact(source, reason=Reason.PERMISSION, detail="sem permissão de leitura")
        except NotADirectoryError:
            return Fact(source, reason=Reason.ERROR, detail="não é um diretório")

    def presence(self, path: str) -> Fact:
        return Fact("exists: " + path, output=self.system.exists(path))
