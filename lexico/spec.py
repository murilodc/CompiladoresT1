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
    TokenSpec("E1", "SE", r"se"),
    TokenSpec("E2", "SAI", r"sai"),
    TokenSpec("E3", "FOI", r"foi"),
    TokenSpec("E4", "ROTULO_VARIAVEL", r"[faei][faei]*e"),
]
