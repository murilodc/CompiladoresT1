from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from typing import Iterable

from .regex_parser import RegexToken, to_postfix
from .spec import TokenSpec


EPSILON = None


@dataclass
class NFA:
    start_state: int
    transitions: dict[int, dict[str | None, set[int]]] = field(default_factory=dict)
    accepting: dict[int, TokenSpec] = field(default_factory=dict)
    alphabet: set[str] = field(default_factory=set)

    def add_transition(self, origin: int, symbol: str | None, target: int) -> None:
        self.transitions.setdefault(origin, {}).setdefault(symbol, set()).add(target)
        self.transitions.setdefault(target, {})
        if symbol is not None:
            self.alphabet.add(symbol)

    def transition(self, states: Iterable[int], symbol: str) -> set[int]:
        result: set[int] = set()
        for state in states:
            result.update(self.transitions.get(state, {}).get(symbol, set()))
        return result

    def epsilon_closure(self, states: Iterable[int]) -> frozenset[int]:
        closure = set(states)
        stack = list(states)
        while stack:
            state = stack.pop()
            for target in self.transitions.get(state, {}).get(EPSILON, set()):
                if target not in closure:
                    closure.add(target)
                    stack.append(target)
        return frozenset(closure)


@dataclass
class DFAState:
    name: str
    nfa_states: frozenset[int]
    transitions: dict[str, str] = field(default_factory=dict)
    token_spec: TokenSpec | None = None


@dataclass
class DFA:
    start_state: str
    states: dict[str, DFAState]
    alphabet: list[str]
    error_state: str

    def next_state(self, current_state: str, symbol: str) -> str:
        if symbol not in self.alphabet:
            return self.error_state
        return self.states[current_state].transitions.get(symbol, self.error_state)

    def accepting_state(self, state_name: str) -> TokenSpec | None:
        return self.states[state_name].token_spec


class _StateFactory:
    def __init__(self) -> None:
        self._next_id = 0

    def new(self) -> int:
        state = self._next_id
        self._next_id += 1
        return state


def _apply_postfix(postfix: list[RegexToken], factory: _StateFactory) -> NFA:
    stack: list[tuple[int, int, dict[int, dict[str | None, set[int]]], set[str]]] = []

    def clone_transitions(
        transitions: dict[int, dict[str | None, set[int]]]
    ) -> dict[int, dict[str | None, set[int]]]:
        cloned: dict[int, dict[str | None, set[int]]] = {}
        for state, edges in transitions.items():
            cloned[state] = {symbol: set(targets) for symbol, targets in edges.items()}
        return cloned

    for token in postfix:
        if token.kind in {"CHAR", "SET"}:
            start = factory.new()
            end = factory.new()
            transitions: dict[int, dict[str | None, set[int]]] = {start: {}, end: {}}
            alphabet: set[str] = set()
            symbols = {token.value} if token.kind == "CHAR" else set(token.value)
            for symbol in symbols:
                transitions[start].setdefault(symbol, set()).add(end)
                alphabet.add(symbol)
            stack.append((start, end, transitions, alphabet))
            continue

        if token.kind != "OP":
            raise ValueError("Token inesperado no postfix.")

        if token.value == ".":
            right = stack.pop()
            left = stack.pop()
            transitions = clone_transitions(left[2])
            for state, edges in right[2].items():
                transitions.setdefault(state, {})
                for symbol, targets in edges.items():
                    transitions[state].setdefault(symbol, set()).update(targets)
            transitions.setdefault(left[1], {}).setdefault(EPSILON, set()).add(right[0])
            stack.append((left[0], right[1], transitions, left[3] | right[3]))
            continue

        if token.value == "|":
            right = stack.pop()
            left = stack.pop()
            start = factory.new()
            end = factory.new()
            transitions = clone_transitions(left[2])
            for state, edges in right[2].items():
                transitions.setdefault(state, {})
                for symbol, targets in edges.items():
                    transitions[state].setdefault(symbol, set()).update(targets)
            transitions.setdefault(start, {}).setdefault(EPSILON, set()).update({left[0], right[0]})
            transitions.setdefault(left[1], {}).setdefault(EPSILON, set()).add(end)
            transitions.setdefault(right[1], {}).setdefault(EPSILON, set()).add(end)
            transitions.setdefault(end, {})
            stack.append((start, end, transitions, left[3] | right[3]))
            continue

        if token.value == "*":
            fragment = stack.pop()
            start = factory.new()
            end = factory.new()
            transitions = clone_transitions(fragment[2])
            transitions.setdefault(start, {}).setdefault(EPSILON, set()).update({fragment[0], end})
            transitions.setdefault(fragment[1], {}).setdefault(EPSILON, set()).update({fragment[0], end})
            transitions.setdefault(end, {})
            stack.append((start, end, transitions, set(fragment[3])))
            continue

        if token.value == "+":
            fragment = stack.pop()
            start = factory.new()
            end = factory.new()
            transitions = clone_transitions(fragment[2])
            transitions.setdefault(start, {}).setdefault(EPSILON, set()).add(fragment[0])
            transitions.setdefault(fragment[1], {}).setdefault(EPSILON, set()).update({fragment[0], end})
            transitions.setdefault(end, {})
            stack.append((start, end, transitions, set(fragment[3])))
            continue

        if token.value == "?":
            fragment = stack.pop()
            start = factory.new()
            end = factory.new()
            transitions = clone_transitions(fragment[2])
            transitions.setdefault(start, {}).setdefault(EPSILON, set()).update({fragment[0], end})
            transitions.setdefault(fragment[1], {}).setdefault(EPSILON, set()).add(end)
            transitions.setdefault(end, {})
            stack.append((start, end, transitions, set(fragment[3])))
            continue

        raise ValueError(f"Operador de regex nao suportado: {token.value}")

    if len(stack) != 1:
        raise ValueError("Regex invalida: pilha final inconsistente.")

    start_state, end_state, transitions, alphabet = stack.pop()
    return NFA(start_state=start_state, transitions=transitions, accepting={end_state: None}, alphabet=alphabet)


def build_combined_nfa(specs: list[TokenSpec]) -> NFA:
    factory = _StateFactory()
    start_state = factory.new()
    combined = NFA(start_state=start_state)

    for spec in specs:
        fragment = _apply_postfix(to_postfix(spec.pattern), factory)
        combined.transitions.setdefault(start_state, {}).setdefault(EPSILON, set()).add(fragment.start_state)
        for state, edges in fragment.transitions.items():
            combined.transitions.setdefault(state, {})
            for symbol, targets in edges.items():
                combined.transitions[state].setdefault(symbol, set()).update(targets)
        accepting_state = next(iter(fragment.accepting))
        combined.accepting[accepting_state] = spec
        combined.alphabet.update(fragment.alphabet)

    combined.transitions.setdefault(start_state, {})
    return combined


def determinize(nfa: NFA, specs: list[TokenSpec]) -> DFA:
    priority = {spec.label: index for index, spec in enumerate(specs)}
    alphabet = sorted(nfa.alphabet)
    start_closure = nfa.epsilon_closure({nfa.start_state})
    state_names = {start_closure: "D0"}
    states: dict[str, DFAState] = {}
    queue = deque([start_closure])

    while queue:
        current_subset = queue.popleft()
        current_name = state_names[current_subset]
        accepting_specs = [nfa.accepting[state] for state in current_subset if state in nfa.accepting]
        token_spec = min(accepting_specs, key=lambda spec: priority[spec.label]) if accepting_specs else None

        dfa_state = DFAState(name=current_name, nfa_states=current_subset, token_spec=token_spec)
        for symbol in alphabet:
            target = nfa.epsilon_closure(nfa.transition(current_subset, symbol))
            if not target:
                continue
            if target not in state_names:
                state_names[target] = f"D{len(state_names)}"
                queue.append(target)
            dfa_state.transitions[symbol] = state_names[target]
        states[current_name] = dfa_state

    error_state = "X"
    states[error_state] = DFAState(name=error_state, nfa_states=frozenset())
    for state_name, state in list(states.items()):
        for symbol in alphabet:
            state.transitions.setdefault(symbol, error_state)
    states[error_state].transitions = {symbol: error_state for symbol in alphabet}

    return DFA(start_state="D0", states=states, alphabet=alphabet, error_state=error_state)


def format_nfa_table(nfa: NFA) -> str:
    alphabet = sorted(nfa.alphabet)
    header = ["Estado", "eps"] + [_display_char(symbol) for symbol in alphabet]
    lines = [" | ".join(header), "-+-".join("-" * len(part) for part in header)]

    for state in sorted(nfa.transitions):
        marker = "->" if state == nfa.start_state else "  "
        if state in nfa.accepting:
            marker += "*"
        else:
            marker += " "
        row = [f"{marker}q{state}"]
        eps_targets = ",".join(f"q{target}" for target in sorted(nfa.transitions[state].get(EPSILON, set()))) or "-"
        row.append(eps_targets)
        for symbol in alphabet:
            row.append(",".join(f"q{target}" for target in sorted(nfa.transitions[state].get(symbol, set()))) or "-")
        lines.append(" | ".join(row))
    return "\n".join(lines)


def format_dfa_table(dfa: DFA) -> str:
    header = ["Estado"] + [_display_char(symbol) for symbol in dfa.alphabet] + ["Token"]
    lines = [" | ".join(header), "-+-".join("-" * len(part) for part in header)]

    ordered_states = sorted(
        dfa.states.values(),
        key=lambda state: (state.name == dfa.error_state, int(state.name[1:]) if state.name.startswith("D") else 10**9),
    )
    for state in ordered_states:
        marker = "->" if state.name == dfa.start_state else "  "
        marker += "*" if state.token_spec else " "
        row = [marker + state.name]
        for symbol in dfa.alphabet:
            row.append(state.transitions[symbol])
        row.append(state.token_spec.label if state.token_spec else "-")
        lines.append(" | ".join(row))
    return "\n".join(lines)


def _display_char(symbol: str) -> str:
    display = {
        "\n": r"\n",
        "\t": r"\t",
        "\r": r"\r",
        " ": "<esp>",
    }
    return display.get(symbol, symbol)
