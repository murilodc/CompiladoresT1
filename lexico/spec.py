from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TokenSpec:
    code: str
    label: str
    pattern: str
    skip: bool = False


DEFAULT_TOKEN_SPECS = [
    TokenSpec("E0", "BRANCO", r"[ \t\r\n]+", skip=True),
    TokenSpec("E1", "SELECT", r"[Ss][Ee][Ll][Ee][Cc][Tt]"),
    TokenSpec("E2", "FROM", r"[Ff][Rr][Oo][Mm]"),
    TokenSpec("E3", "WHERE", r"[Ww][Hh][Ee][Rr][Ee]"),
    TokenSpec("E4", "ASTERISCO", r"\*"),
    TokenSpec("E5", "VIRGULA", r","),
    TokenSpec("E6", "PONTO_E_VIRGULA", r";"),
    TokenSpec("E7", "IGUAL", r"="),
    TokenSpec("E8", "NUMERO", r"[0-9]+"),
    TokenSpec("E9", "IDENTIFICADOR", r"[A-Za-z][A-Za-z0-9]*"),
]
