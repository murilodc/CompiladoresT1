from __future__ import annotations

import argparse
from pathlib import Path

from lfa import analyze, build_sql_nfa, determinize, format_afd_table, format_nfa_table


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Reconhecedor lexico SQL (AFND -> AFD).")
    parser.add_argument("arquivo", help="Arquivo de entrada para analise lexica.")
    parser.add_argument(
        "--mostrar-automatos",
        action="store_true",
        help="Mostra as tabelas do AFND e do AFD.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source = Path(args.arquivo).read_text(encoding="utf-8")

    nfa = build_sql_nfa()
    afd = determinize(nfa)
    result = analyze(afd, source)

    print("FITA: " + " ".join(result["tape"] + ["$"]))

    print("\nTabela de Simbolos:")
    print(f"{'Linha':<8}{'Codigo':<8}{'Lexema':<20}{'Rotulo'}")
    print("-" * 60)
    for item in result["table"]:
        print(f"{item['line']:<8}{item['code']:<8}{item['lexeme']:<20}{item['label']}")

    if result["errors"]:
        print("\nErros Lexicos:")
        for error in result["errors"]:
            print(f"Linha {error['line']}: {error['lexeme']!r} -> {error['message']}")

    if args.mostrar_automatos:
        print("\nAFND combinado:")
        print(format_nfa_table(nfa))
        print("\nAFD determinizado com estado de erro:")
        print(format_afd_table(afd))


if __name__ == "__main__":
    main()
