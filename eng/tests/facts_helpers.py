"""Sistema simulado para testar o coletor sem tocar na máquina."""

from __future__ import annotations

import subprocess
from collections.abc import Callable
from dataclasses import dataclass, field

from hibex_sivn.facts.system import Completed

Response = Completed | type[BaseException] | BaseException


@dataclass
class FakeSystem:
    """Comandos e arquivos declarados no teste; qualquer outro "não existe"."""

    commands: dict[tuple[str, ...], Response] = field(default_factory=dict)
    files: dict[str, str | type[BaseException]] = field(default_factory=dict)
    dirs: dict[str, list[str] | type[BaseException]] = field(default_factory=dict)
    installed: set[str] | None = None
    root: bool = True
    host: str = "web-prod-7"
    calls: list[tuple[str, ...]] = field(default_factory=list)
    on_run: Callable[[tuple[str, ...]], None] | None = None

    def which(self, name: str) -> str | None:
        if self.installed is not None:
            return f"/usr/bin/{name}" if name in self.installed else None
        known = {argv[0] for argv in self.commands}
        return f"/usr/bin/{name}" if name in known else None

    def run(self, argv: tuple[str, ...], timeout: float) -> Completed:
        self.calls.append(argv)
        response = self.commands.get(argv, Completed(0, "", ""))
        if isinstance(response, Completed):
            return response
        if response is subprocess.TimeoutExpired:
            raise subprocess.TimeoutExpired(list(argv), timeout)
        raise response if isinstance(response, BaseException) else response()

    def read_file(self, path: str) -> str:
        value = self.files.get(path, FileNotFoundError)
        if isinstance(value, str):
            return value
        raise value()

    def list_dir(self, path: str) -> list[str]:
        value = self.dirs.get(path, FileNotFoundError)
        if isinstance(value, list):
            return sorted(value)
        raise value()

    def exists(self, path: str) -> bool:
        return path in self.files or path in self.dirs

    def is_root(self) -> bool:
        return self.root

    def hostname(self) -> str:
        return self.host
