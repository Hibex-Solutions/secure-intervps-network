"""Coleta dos fatos do nó: percorre o catálogo, monta o documento e o anonimiza."""

from __future__ import annotations

import platform
from datetime import UTC, datetime
from typing import Any

from hibex_sivn import __version__
from hibex_sivn.facts.anonymize import Anonymizer, person_accounts
from hibex_sivn.facts.catalog import (
    CATALOG,
    QUERY_COMMANDS,
    Command,
    Dir,
    Exists,
    File,
    Source,
)
from hibex_sivn.facts.runner import Fact, Runner
from hibex_sivn.facts.system import RealSystem, System

# Versão do formato do JSON. Sem promessa de estabilidade antes da 1.0 do SIVN.
FORMAT_VERSION = 1


def _gather(runner: Runner, fact_id: str, source: Source) -> dict[str, Fact]:
    if isinstance(source, Command):
        return {
            fact_id: runner.command(
                source.argv, needs_root=source.needs_root, ok_codes=source.ok_codes
            )
        }
    if isinstance(source, File):
        return {fact_id: runner.file(source.path)}
    if isinstance(source, Dir):
        return {fact_id: runner.directory(source.path)}
    if isinstance(source, Exists):
        return {fact_id: runner.presence(source.path)}
    listing = runner.directory(source.path)
    facts = {fact_id: listing}
    if listing.available:
        for name in listing.output:
            facts[f"{fact_id}/{name}"] = runner.file(f"{source.path}/{name}")
    return facts


def collect(
    label: str | None = None, system: System | None = None, now: datetime | None = None
) -> dict[str, Any]:
    """Coleta todos os fatos e devolve o documento já anonimizado. Só lê."""
    system = system or RealSystem()
    runner = Runner(system, QUERY_COMMANDS)
    areas: dict[str, dict[str, Fact]] = {}
    for area, sources in CATALOG.items():
        areas[area] = {}
        for fact_id, source in sources.items():
            areas[area].update(_gather(runner, fact_id, source))
    hostname = system.hostname()
    areas["host"] = {
        "hostname": Fact("hostname", output=hostname),
        "collector-python": Fact("python", output=platform.python_version()),
    }

    passwd = areas["users"]["passwd"]
    accounts = person_accounts(passwd.output) if passwd.available else []
    document = {
        "format": FORMAT_VERSION,
        "tool_version": __version__,
        "collected_at": (now or datetime.now(UTC)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "label": label,
        "running_as_root": runner.root,
        "areas": {
            area: {k: f.to_json() for k, f in facts.items()} for area, facts in areas.items()
        },
    }
    return Anonymizer(hostname=hostname, accounts=accounts).document(document)
