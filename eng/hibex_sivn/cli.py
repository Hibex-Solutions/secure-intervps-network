"""Interface de linha de comando do ferramental."""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections.abc import Sequence

from hibex_sivn import __version__, facts
from hibex_sivn.definition import ReadError, StructureError, load
from hibex_sivn.report import Report
from hibex_sivn.rules import Level, evaluate

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_ERROR = 2

DEFAULT_FILE = "sivn-network.toml"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hibex-sivn",
        description="Ferramental do Secure Inter-VPS Network (SIVN).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", metavar="COMANDO")
    commands.required = True

    validate = commands.add_parser(
        "validate",
        help="valida um arquivo de definição (sivn-network.toml)",
        description=(
            "Valida a estrutura e as regras da norma de um arquivo de definição. "
            "Só lê o arquivo: nada é alterado. Códigos de saída: 0 conforme (mesmo com avisos), "
            "1 com falha, 2 arquivo ilegível, estrutura inválida ou uso errado."
        ),
    )
    validate.add_argument(
        "file",
        nargs="?",
        default=DEFAULT_FILE,
        metavar="ARQUIVO",
        help=f"arquivo de definição (padrão: {DEFAULT_FILE} no diretório atual)",
    )
    validate.add_argument("--json", action="store_true", help="escreve o resultado em JSON")
    validate.add_argument(
        "--strict", action="store_true", help="avisos também fazem o comando sair com o código 1"
    )
    facts_cmd = commands.add_parser(
        "facts",
        help="coleta os fatos do nó em JSON anonimizado (pesquisa e diagnóstico)",
        description=(
            "Coleta, sem alterar nada, o estado do nó (sistema, usuários, SSH, firewall, Docker, "
            "rede) e escreve um JSON anonimizado. Rode no próprio nó, de preferência com sudo. "
            "O formato do JSON pode mudar antes da versão 1.0. Códigos de saída: 0 JSON gerado "
            "(mesmo com fatos indisponíveis), 2 erro ao escrever a saída ou uso errado."
        ),
    )
    facts_cmd.add_argument("--output", metavar="ARQUIVO", help="escreve o JSON no arquivo")
    facts_cmd.add_argument(
        "--label",
        metavar="RÓTULO",
        help="rótulo do ambiente, como vm-local ou ovhcloud-public-cloud",
    )
    return parser


def run_facts(output: str | None, label: str | None) -> int:
    document = facts.collect(label=label)
    if not document["running_as_root"]:
        print(
            "aviso: rodando sem root; os fatos que exigem root ficam indisponíveis. "
            "Rode com sudo para uma coleta completa.",
            file=sys.stderr,
        )
    text = json.dumps(document, ensure_ascii=False, indent=2) + "\n"
    if output is None:
        sys.stdout.write(text)
        return EXIT_OK
    try:
        with open(output, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError as exc:
        print(f"erro: não foi possível escrever {output}: {exc.strerror}", file=sys.stderr)
        return EXIT_ERROR
    return EXIT_OK


def validate(path: str) -> Report:
    """Lê e avalia um arquivo de definição. Não altera nada."""
    report = Report(file=path)
    try:
        definition = load(path)
    except ReadError as exc:
        report.read_error = str(exc)
        return report
    except StructureError as exc:
        report.structure_errors = exc.errors
        report.standard = exc.standard
        return report
    report.standard = definition.standard
    report.results = evaluate(definition)
    return report


def exit_code(report: Report, strict: bool) -> int:
    if not report.valid:
        return EXIT_ERROR
    if not report.conformant or (strict and report.count(Level.WARN) > 0):
        return EXIT_FAIL
    return EXIT_OK


def _use_color() -> bool:
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return EXIT_OK if exc.code == 0 else EXIT_ERROR

    if args.command == "facts":
        return run_facts(args.output, args.label)

    report = validate(args.file)
    if args.json:
        print(report.to_json())
    else:
        print(report.to_text(color=_use_color()))
    return exit_code(report, args.strict)
