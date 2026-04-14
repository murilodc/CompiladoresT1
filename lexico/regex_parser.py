from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RegexToken:
    kind: str
    value: object | None = None


OPERATORS = {"|", "*", "+", "?"}


def _decode_escape(char: str) -> str:
    escapes = {
        "n": "\n",
        "r": "\r",
        "t": "\t",
        "\\": "\\",
        "(": "(",
        ")": ")",
        "[": "[",
        "]": "]",
        "|": "|",
        "*": "*",
        "+": "+",
        "?": "?",
        "-": "-",
    }
    return escapes.get(char, char)


def _parse_char_class(pattern: str, start: int) -> tuple[set[str], int]:
    chars: set[str] = set()
    i = start + 1
    while i < len(pattern):
        if pattern[i] == "]":
            if not chars:
                raise ValueError("Classe de caracteres vazia nao e permitida.")
            return chars, i + 1

        if pattern[i] == "\\":
            i += 1
            if i >= len(pattern):
                raise ValueError("Escape invalido em classe de caracteres.")
            first = _decode_escape(pattern[i])
        else:
            first = pattern[i]

        if i + 1 < len(pattern) and pattern[i + 1] == "-" and i + 2 < len(pattern) and pattern[i + 2] != "]":
            i += 2
            if pattern[i] == "\\":
                i += 1
                if i >= len(pattern):
                    raise ValueError("Escape invalido em intervalo.")
                last = _decode_escape(pattern[i])
            else:
                last = pattern[i]
            if ord(first) > ord(last):
                raise ValueError("Intervalo invalido em classe de caracteres.")
            for code in range(ord(first), ord(last) + 1):
                chars.add(chr(code))
        else:
            chars.add(first)
        i += 1

    raise ValueError("Classe de caracteres sem fechamento.")


def tokenize_regex(pattern: str) -> list[RegexToken]:
    tokens: list[RegexToken] = []
    i = 0
    while i < len(pattern):
        char = pattern[i]
        if char == "\\":
            i += 1
            if i >= len(pattern):
                raise ValueError("Escape invalido ao final da regex.")
            tokens.append(RegexToken("CHAR", _decode_escape(pattern[i])))
        elif char == "[":
            char_set, i = _parse_char_class(pattern, i)
            tokens.append(RegexToken("SET", frozenset(char_set)))
            continue
        elif char == "(":
            tokens.append(RegexToken("LPAREN"))
        elif char == ")":
            tokens.append(RegexToken("RPAREN"))
        elif char in OPERATORS:
            tokens.append(RegexToken("OP", char))
        else:
            tokens.append(RegexToken("CHAR", char))
        i += 1
    return tokens


def _needs_concat(left: RegexToken, right: RegexToken) -> bool:
    left_concat = left.kind in {"CHAR", "SET", "RPAREN"} or (left.kind == "OP" and left.value in {"*", "+", "?"})
    right_concat = right.kind in {"CHAR", "SET", "LPAREN"}
    return left_concat and right_concat


def insert_concat(tokens: list[RegexToken]) -> list[RegexToken]:
    if not tokens:
        return []
    output = [tokens[0]]
    for token in tokens[1:]:
        if _needs_concat(output[-1], token):
            output.append(RegexToken("OP", "."))
        output.append(token)
    return output


def to_postfix(pattern: str) -> list[RegexToken]:
    tokens = insert_concat(tokenize_regex(pattern))
    output: list[RegexToken] = []
    stack: list[RegexToken] = []
    precedence = {"|": 1, ".": 2, "*": 3, "+": 3, "?": 3}

    for token in tokens:
        if token.kind in {"CHAR", "SET"}:
            output.append(token)
            continue

        if token.kind == "LPAREN":
            stack.append(token)
            continue

        if token.kind == "RPAREN":
            while stack and stack[-1].kind != "LPAREN":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Parenteses desbalanceados na regex.")
            stack.pop()
            continue

        while (
            stack
            and stack[-1].kind == "OP"
            and precedence[stack[-1].value] >= precedence[token.value]
        ):
            output.append(stack.pop())
        stack.append(token)

    while stack:
        token = stack.pop()
        if token.kind == "LPAREN":
            raise ValueError("Parenteses desbalanceados na regex.")
        output.append(token)
    return output
