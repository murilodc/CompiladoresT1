from __future__ import annotations

from collections import deque
from typing import Any

EPSILON = None

TOKEN_SPECS = [
    {"code": "E0", "label": "BRANCO", "skip": True},
    {"code": "E1", "label": "SELECT", "skip": False},
    {"code": "E2", "label": "FROM", "skip": False},
    {"code": "E3", "label": "WHERE", "skip": False},
    {"code": "E4", "label": "ASTERISCO", "skip": False},
    {"code": "E5", "label": "VIRGULA", "skip": False},
    {"code": "E6", "label": "PONTO_E_VIRGULA", "skip": False},
    {"code": "E7", "label": "IGUAL", "skip": False},
    {"code": "E8", "label": "NUMERO", "skip": False},
    {"code": "E9", "label": "IDENTIFICADOR", "skip": False},
]


def _new_nfa() -> dict[str, Any]:
    return {
        "next": 0,
        "start": None,
        "transitions": {},
        "accepting": {},
        "alphabet": set(),
    }


def _new_state(nfa: dict[str, Any]) -> int:
    state = nfa["next"]
    nfa["next"] += 1
    nfa["transitions"].setdefault(state, {})
    return state


def _add_transition(nfa: dict[str, Any], origin: int, symbol: str | None, target: int) -> None:
    nfa["transitions"].setdefault(origin, {}).setdefault(symbol, set()).add(target)
    nfa["transitions"].setdefault(target, {})
    if symbol is not None:
        nfa["alphabet"].add(symbol)


def _literal_fragment(nfa: dict[str, Any], literal: str, case_insensitive: bool = False) -> tuple[int, int]:
    states = [_new_state(nfa) for _ in range(len(literal) + 1)]
    for i, char in enumerate(literal):
        symbols = {char}
        if case_insensitive and char.isalpha():
            symbols = {char.lower(), char.upper()}
        for symbol in symbols:
            _add_transition(nfa, states[i], symbol, states[i + 1])
    return states[0], states[-1]


def _plus_fragment(nfa: dict[str, Any], symbols: set[str]) -> tuple[int, int]:
    start = _new_state(nfa)
    accept = _new_state(nfa)
    for symbol in symbols:
        _add_transition(nfa, start, symbol, accept)
        _add_transition(nfa, accept, symbol, accept)
    return start, accept


def _identifier_fragment(nfa: dict[str, Any]) -> tuple[int, int]:
    letters = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    alnum = letters | set("0123456789")
    start = _new_state(nfa)
    accept = _new_state(nfa)
    for symbol in letters:
        _add_transition(nfa, start, symbol, accept)
    for symbol in alnum:
        _add_transition(nfa, accept, symbol, accept)
    return start, accept


def build_sql_nfa() -> dict[str, Any]:
    nfa = _new_nfa()
    nfa["start"] = _new_state(nfa)

    for spec in TOKEN_SPECS:
        label = spec["label"]
        if label == "BRANCO":
            start, accept = _plus_fragment(nfa, {" ", "\t", "\r", "\n"})
        elif label == "SELECT":
            start, accept = _literal_fragment(nfa, "select", case_insensitive=True)
        elif label == "FROM":
            start, accept = _literal_fragment(nfa, "from", case_insensitive=True)
        elif label == "WHERE":
            start, accept = _literal_fragment(nfa, "where", case_insensitive=True)
        elif label == "ASTERISCO":
            start, accept = _literal_fragment(nfa, "*")
        elif label == "VIRGULA":
            start, accept = _literal_fragment(nfa, ",")
        elif label == "PONTO_E_VIRGULA":
            start, accept = _literal_fragment(nfa, ";")
        elif label == "IGUAL":
            start, accept = _literal_fragment(nfa, "=")
        elif label == "NUMERO":
            start, accept = _plus_fragment(nfa, set("0123456789"))
        elif label == "IDENTIFICADOR":
            start, accept = _identifier_fragment(nfa)
        else:
            raise ValueError(f"Token nao suportado: {label}")

        _add_transition(nfa, nfa["start"], EPSILON, start)
        nfa["accepting"][accept] = spec

    return nfa


def epsilon_closure(nfa: dict[str, Any], states: set[int]) -> frozenset[int]:
    closure = set(states)
    stack = list(states)
    while stack:
        state = stack.pop()
        for target in nfa["transitions"].get(state, {}).get(EPSILON, set()):
            if target not in closure:
                closure.add(target)
                stack.append(target)
    return frozenset(closure)


def transition(nfa: dict[str, Any], states: frozenset[int], symbol: str) -> set[int]:
    result: set[int] = set()
    for state in states:
        result.update(nfa["transitions"].get(state, {}).get(symbol, set()))
    return result


def determinize(nfa: dict[str, Any]) -> dict[str, Any]:
    priority = {spec["label"]: i for i, spec in enumerate(TOKEN_SPECS)}
    alphabet = sorted(nfa["alphabet"])

    start_subset = epsilon_closure(nfa, {nfa["start"]})
    names = {start_subset: "D0"}
    queue = deque([start_subset])
    states: dict[str, dict[str, Any]] = {}

    while queue:
        subset = queue.popleft()
        name = names[subset]
        accepting_specs = [nfa["accepting"][state] for state in subset if state in nfa["accepting"]]
        token = min(accepting_specs, key=lambda spec: priority[spec["label"]]) if accepting_specs else None

        state_data = {"subset": subset, "transitions": {}, "token": token}
        for symbol in alphabet:
            target_subset = epsilon_closure(nfa, transition(nfa, subset, symbol))
            if not target_subset:
                continue
            if target_subset not in names:
                names[target_subset] = f"D{len(names)}"
                queue.append(target_subset)
            state_data["transitions"][symbol] = names[target_subset]
        states[name] = state_data

    error_state = "X"
    states[error_state] = {"subset": frozenset(), "transitions": {}, "token": None}
    for state_data in states.values():
        for symbol in alphabet:
            state_data["transitions"].setdefault(symbol, error_state)
    states[error_state]["transitions"] = {symbol: error_state for symbol in alphabet}

    return {"start": "D0", "error": error_state, "alphabet": alphabet, "states": states}


def analyze(afd: dict[str, Any], source: str) -> dict[str, Any]:
    tape: list[str] = []
    table: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    line = 1
    index = 0
    while index < len(source):
        state = afd["start"]
        cursor = index
        last_accept: tuple[int, dict[str, Any]] | None = None

        while cursor < len(source):
            symbol = source[cursor]
            next_state = afd["states"][state]["transitions"].get(symbol, afd["error"])
            if next_state == afd["error"]:
                break
            state = next_state
            cursor += 1
            token = afd["states"][state]["token"]
            if token is not None:
                last_accept = (cursor, token)

        if last_accept is None:
            lexeme = source[index]
            errors.append({"line": line, "lexeme": lexeme, "message": "Caractere nao reconhecido"})
            tape.append("X")
            table.append({"line": line, "code": "X", "label": "ERRO_LEXICO", "lexeme": lexeme})
            if lexeme == "\n":
                line += 1
            index += 1
            continue

        end, token = last_accept
        lexeme = source[index:end]
        if not token["skip"]:
            tape.append(token["code"])
            table.append({"line": line, "code": token["code"], "label": token["label"], "lexeme": lexeme})

        line += lexeme.count("\n")
        index = end

    return {"tape": tape, "table": table, "errors": errors}


def _display(symbol: str) -> str:
    display = {"\n": r"\\n", "\t": r"\\t", "\r": r"\\r", " ": "<esp>"}
    return display.get(symbol, symbol)


def format_nfa_table(nfa: dict[str, Any]) -> str:
    alphabet = sorted(nfa["alphabet"])
    header = ["Estado", "eps"] + [_display(s) for s in alphabet]
    lines = [" | ".join(header), "-+-".join("-" * len(h) for h in header)]

    for state in sorted(nfa["transitions"]):
        marker = "->" if state == nfa["start"] else "  "
        marker += "*" if state in nfa["accepting"] else " "
        row = [f"{marker}q{state}"]
        row.append(",".join(f"q{x}" for x in sorted(nfa["transitions"][state].get(EPSILON, set()))) or "-")
        for symbol in alphabet:
            row.append(",".join(f"q{x}" for x in sorted(nfa["transitions"][state].get(symbol, set()))) or "-")
        lines.append(" | ".join(row))
    return "\n".join(lines)


def format_afd_table(afd: dict[str, Any]) -> str:
    header = ["Estado"] + [_display(s) for s in afd["alphabet"]] + ["Token"]
    lines = [" | ".join(header), "-+-".join("-" * len(h) for h in header)]

    def order_key(name: str) -> tuple[int, int]:
        if name == afd["error"]:
            return (1, 10**9)
        return (0, int(name[1:]))

    for name in sorted(afd["states"], key=order_key):
        state = afd["states"][name]
        marker = "->" if name == afd["start"] else "  "
        marker += "*" if state["token"] else " "
        row = [marker + name]
        for symbol in afd["alphabet"]:
            row.append(state["transitions"][symbol])
        row.append(state["token"]["label"] if state["token"] else "-")
        lines.append(" | ".join(row))

    return "\n".join(lines)
