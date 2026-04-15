from __future__ import annotations

import argparse
from pathlib import Path

from lexico import build_default_analyzer


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Projeto 1 de Compiladores: reconhecedor lexico para um subconjunto simples de SQL."
    )
    parser.add_argument("arquivo", help="Arquivo de entrada a ser analisado.")
    parser.add_argument(
        "--mostrar-automatos",
        action="store_true",
        help="Mostra as tabelas do AFND combinado e do AFD determinizado.",
    )
    return parser.parse_args()


def print_symbol_table() -> None:
    print("\nTabela de Simbolos:")
    print(f"{'Linha':<8}{'Codigo':<8}{'Identificador':<20}{'Rotulo'}")
    print("-" * 60)


def main() -> None:
    args = parse_args()
    analyzer = build_default_analyzer()

    source = Path(args.arquivo).read_text(encoding="utf-8")
    result = analyzer.analyze(source)

    print(result.tape_as_text())
    print_symbol_table()
    for entry in result.symbol_table:
        print(f"{entry.line:<8}{entry.code:<8}{entry.identifier:<20}{entry.label}")

    if result.errors:
        print("\nErros Lexicos:")
        for error in result.errors:
            print(f"Linha {error.line}: {error.lexeme!r} -> {error.message}")

    if args.mostrar_automatos:
        print("\nAFND combinado:")
        print(analyzer.nfa_table())
        print("\nAFD determinizado com estado de erro:")
        print(analyzer.dfa_table())


if __name__ == "__main__":
    main()
