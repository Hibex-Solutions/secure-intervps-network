"""Acesso ao sistema do nó, isolado para que os testes possam simular comandos e arquivos."""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass
from typing import Protocol

# Caminho e idioma fixos: a saída dos comandos não depende do ambiente de quem roda.
SEARCH_PATH = "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
COMMAND_ENV = {"PATH": SEARCH_PATH, "LC_ALL": "C", "LANG": "C"}


@dataclass(frozen=True)
class Completed:
    """Resultado de um comando que terminou (com qualquer código de saída)."""

    exit_code: int
    stdout: str
    stderr: str


class System(Protocol):
    """O que o coletor precisa da máquina. Nada aqui escreve."""

    def which(self, name: str) -> str | None: ...

    def run(self, argv: tuple[str, ...], timeout: float) -> Completed: ...

    def read_file(self, path: str) -> str: ...

    def list_dir(self, path: str) -> list[str]: ...

    def exists(self, path: str) -> bool: ...

    def is_root(self) -> bool: ...

    def hostname(self) -> str: ...


class RealSystem:
    """A máquina de verdade. Comandos sem shell; arquivos abertos só para leitura."""

    def which(self, name: str) -> str | None:
        return shutil.which(name, path=SEARCH_PATH)

    def run(self, argv: tuple[str, ...], timeout: float) -> Completed:
        process = subprocess.run(
            list(argv),
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
            env=COMMAND_ENV,
            stdin=subprocess.DEVNULL,
            check=False,
        )
        return Completed(process.returncode, process.stdout, process.stderr)

    def read_file(self, path: str) -> str:
        with open(path, "rb") as handle:
            return handle.read().decode("utf-8", errors="replace")

    def list_dir(self, path: str) -> list[str]:
        return sorted(os.listdir(path))

    def exists(self, path: str) -> bool:
        return os.path.exists(path)

    def is_root(self) -> bool:
        return os.geteuid() == 0

    def hostname(self) -> str:
        return os.uname().nodename
