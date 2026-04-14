from __future__ import annotations

from dataclasses import dataclass

from .automata import DFA, build_combined_nfa, determinize, format_dfa_table, format_nfa_table
from .spec import DEFAULT_TOKEN_SPECS, TokenSpec


@dataclass(frozen=True)
class SymbolTableEntry:
    line: int
    identifier: str
    label: str
    code: str


@dataclass(frozen=True)
class LexicalError:
    line: int
    lexeme: str
    message: str


@dataclass(frozen=True)
class LexicalResult:
    tape: list[str]
    symbol_table: list[SymbolTableEntry]
    errors: list[LexicalError]

    def tape_as_text(self) -> str:
        return "FITA: " + " ".join(self.tape + ["$"])


class LexicalAnalyzer:
    def __init__(self, token_specs: list[TokenSpec]) -> None:
        self.token_specs = token_specs
        self.nfa = build_combined_nfa(token_specs)
        self.dfa = determinize(self.nfa, token_specs)

    def analyze(self, source: str) -> LexicalResult:
        index = 0
        line = 1
        tape: list[str] = []
        symbol_table: list[SymbolTableEntry] = []
        errors: list[LexicalError] = []

        while index < len(source):
            state = self.dfa.start_state
            last_accept: tuple[int, TokenSpec] | None = None
            cursor = index

            while cursor < len(source):
                next_state = self.dfa.next_state(state, source[cursor])
                if next_state == self.dfa.error_state:
                    break
                state = next_state
                cursor += 1
                token_spec = self.dfa.accepting_state(state)
                if token_spec is not None:
                    last_accept = (cursor, token_spec)

            if last_accept is None:
                lexeme = source[index]
                errors.append(LexicalError(line=line, lexeme=lexeme, message="Caractere nao reconhecido pelo AFD."))
                tape.append("X")
                symbol_table.append(
                    SymbolTableEntry(line=line, identifier=lexeme, label="ERRO_LEXICO", code="X")
                )
                if lexeme == "\n":
                    line += 1
                index += 1
                continue

            end, token_spec = last_accept
            lexeme = source[index:end]
            line_increment = lexeme.count("\n")

            if not token_spec.skip:
                tape.append(token_spec.code)
                symbol_table.append(
                    SymbolTableEntry(
                        line=line,
                        identifier=lexeme,
                        label=token_spec.label,
                        code=token_spec.code,
                    )
                )

            line += line_increment
            index = end

        return LexicalResult(tape=tape, symbol_table=symbol_table, errors=errors)

    def nfa_table(self) -> str:
        return format_nfa_table(self.nfa)

    def dfa_table(self) -> str:
        return format_dfa_table(self.dfa)


def build_default_analyzer() -> LexicalAnalyzer:
    return LexicalAnalyzer(list(DEFAULT_TOKEN_SPECS))
