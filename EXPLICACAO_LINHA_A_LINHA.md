# Explicacao Linha por Linha do Projeto

Este arquivo explica, linha por linha, o que cada parte principal do projeto faz. A ideia e servir como roteiro de estudo e tambem como apoio para explicar o trabalho ao professor.

## 1. `main.py`

```python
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
```

- Linha 1: ativa um comportamento do Python que melhora o uso de anotacoes de tipo.
- Linha 2: linha em branco para separar blocos.
- Linha 3: importa o modulo `argparse`, usado para ler argumentos da linha de comando.
- Linha 4: importa `Path`, usado para abrir o arquivo de entrada.
- Linha 5: linha em branco.
- Linha 6: importa a funcao que monta o analisador lexico padrao do projeto.
- Linha 7: linha em branco.
- Linha 8: linha em branco.
- Linha 9: define a funcao `parse_args`, responsavel por ler os parametros passados ao programa.
- Linha 10: cria um objeto `ArgumentParser`.
- Linha 11: define a descricao mostrada no `--help`.
- Linha 12: fecha a chamada do construtor do parser.
- Linha 13: adiciona o argumento obrigatorio `arquivo`.
- Linha 14: comeca a definicao do argumento opcional.
- Linha 15: nome do argumento opcional.
- Linha 16: diz que esse argumento vira `True` quando for usado.
- Linha 17: texto de ajuda do argumento opcional.
- Linha 18: fecha a definicao do argumento opcional.
- Linha 19: devolve os argumentos lidos.
- Linha 20: linha em branco.
- Linha 21: linha em branco.
- Linha 22: define a funcao que imprime o cabecalho da tabela de simbolos.
- Linha 23: imprime o titulo da tabela.
- Linha 24: imprime os nomes das colunas alinhados.
- Linha 25: imprime uma linha separadora.
- Linha 26: linha em branco.
- Linha 27: linha em branco.
- Linha 28: define a funcao principal do programa.
- Linha 29: chama `parse_args` e guarda os argumentos.
- Linha 30: cria o analisador lexico padrao.
- Linha 31: linha em branco.
- Linha 32: le todo o conteudo do arquivo informado pelo usuario.
- Linha 33: envia o texto lido para o analisador lexico.
- Linha 34: linha em branco.
- Linha 35: imprime a fita no formato `FITA: ... $`.
- Linha 36: imprime o cabecalho da tabela de simbolos.
- Linha 37: percorre todas as entradas da tabela de simbolos.
- Linha 38: imprime cada entrada com linha, codigo, identificador e rotulo.
- Linha 39: linha em branco.
- Linha 40: verifica se houve algum erro lexico.
- Linha 41: imprime o titulo da secao de erros.
- Linha 42: percorre a lista de erros.
- Linha 43: imprime a linha, o lexema e a mensagem do erro.
- Linha 44: linha em branco.
- Linha 45: verifica se o usuario pediu para mostrar os automatos.
- Linha 46: imprime o titulo da tabela do AFND.
- Linha 47: imprime a tabela formatada do AFND.
- Linha 48: imprime o titulo da tabela do AFD.
- Linha 49: imprime a tabela formatada do AFD.
- Linha 50: linha em branco.
- Linha 51: linha em branco.
- Linha 52: verifica se o arquivo esta sendo executado diretamente.
- Linha 53: chama a funcao principal.

## 2. `lexico/__init__.py`

```python
"""Pacote do reconhecedor léxico."""

from .lexer import LexicalAnalyzer, build_default_analyzer

__all__ = ["LexicalAnalyzer", "build_default_analyzer"]
```

- Linha 1: docstring simples que descreve o pacote.
- Linha 2: linha em branco.
- Linha 3: reexporta `LexicalAnalyzer` e `build_default_analyzer` para facilitar o import.
- Linha 4: linha em branco.
- Linha 5: define quais nomes sao publicos quando alguem importa o pacote.

## 3. `lexico/spec.py`

```python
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
```

- Linha 1: ativa o comportamento moderno de anotacoes de tipo.
- Linha 2: linha em branco.
- Linha 3: importa `dataclass`, usado para criar uma classe simples de dados.
- Linha 4: linha em branco.
- Linha 5: linha em branco.
- Linha 6: transforma a classe `TokenSpec` em dataclass imutavel.
- Linha 7: define o campo `code`, que representa o codigo do token na fita.
- Linha 8: define o campo `label`, que representa o nome do token.
- Linha 9: define o campo `pattern`, que guarda a expressao regular do token.
- Linha 10: define o campo `skip`, usado para ignorar tokens como espacos.
- Linha 11: linha em branco.
- Linha 12: linha em branco.
- Linha 13: comeca a lista com os tokens padrao da linguagem.
- Linha 14: define o token de espacos em branco e marca `skip=True`, entao ele nao vai para a fita nem para a tabela.
- Linha 15: define a palavra reservada `SELECT`, aceitando letras maiusculas e minusculas.
- Linha 16: define a palavra reservada `FROM`, tambem aceitando maiusculas e minusculas.
- Linha 17: define a palavra reservada `WHERE`, tambem aceitando maiusculas e minusculas.
- Linha 18: define o token do simbolo `*`.
- Linha 19: define o token da virgula.
- Linha 20: define o token do ponto e virgula.
- Linha 21: define o token do simbolo `=`.
- Linha 22: define o token de numero inteiro.
- Linha 23: define o token de identificador, aceitando nomes como `carlos`, `CARLOS` e `Tabela1`.
- Linha 24: fecha a lista de tokens.

## 4. `lexico/regex_parser.py`

```python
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
```

- Linha 1: ativa o uso moderno de anotacoes.
- Linha 2: linha em branco.
- Linha 3: importa `dataclass`.
- Linha 4: linha em branco.
- Linha 5: linha em branco.
- Linha 6: define `RegexToken` como dataclass imutavel.
- Linha 7: campo `kind`, que indica o tipo do token da regex.
- Linha 8: campo `value`, que guarda o valor do token quando necessario.
- Linha 9: linha em branco.
- Linha 10: linha em branco.
- Linha 11: cria o conjunto dos operadores de regex reconhecidos.
- Linha 12: linha em branco.
- Linha 13: linha em branco.
- Linha 14: define a funcao que interpreta caracteres escapados.
- Linha 15: comeca o dicionario de escapes.
- Linha 16: `n` vira quebra de linha.
- Linha 17: `r` vira retorno de carro.
- Linha 18: `t` vira tabulacao.
- Linha 19: `\\` vira barra invertida literal.
- Linha 20: `(` vira parenteses de abertura literal.
- Linha 21: `)` vira parenteses de fechamento literal.
- Linha 22: `[` vira colchete de abertura literal.
- Linha 23: `]` vira colchete de fechamento literal.
- Linha 24: `|` vira barra vertical literal.
- Linha 25: `*` vira asterisco literal.
- Linha 26: `+` vira sinal de mais literal.
- Linha 27: `?` vira interrogacao literal.
- Linha 28: `-` vira hifen literal.
- Linha 29: fecha o dicionario.
- Linha 30: devolve o caractere traduzido ou o proprio caractere se nao houver traducao.
- Linha 31: linha em branco.
- Linha 32: linha em branco.
- Linha 33: define a funcao que interpreta uma classe de caracteres como `[A-Z]`.
- Linha 34: cria um conjunto vazio para guardar os caracteres da classe.
- Linha 35: coloca o cursor logo depois do `[` inicial.
- Linha 36: enquanto ainda houver caracteres na regex, continua lendo.
- Linha 37: verifica se chegou ao `]` de fechamento.
- Linha 38: se chegou ao fim e a classe estiver vazia, gera erro.
- Linha 39: levanta erro para classe vazia.
- Linha 40: devolve o conjunto de caracteres lidos e a nova posicao.
- Linha 41: linha em branco.
- Linha 42: verifica se o caractere atual comeca com barra invertida.
- Linha 43: avanca para o proximo caractere.
- Linha 44: se acabou a regex logo depois da barra, gera erro.
- Linha 45: levanta erro de escape invalido dentro da classe.
- Linha 46: converte o escape para o caractere real.
- Linha 47: senao, se nao houve escape, usa o caractere atual.
- Linha 48: guarda o caractere lido em `first`.
- Linha 49: linha em branco.
- Linha 50: verifica se ha um intervalo como `A-Z`.
- Linha 51: avanca por cima do `-`.
- Linha 52: se o segundo lado do intervalo estiver escapado, trata o escape.
- Linha 53: avanca para o caractere apos a barra invertida.
- Linha 54: se acabar a regex, gera erro.
- Linha 55: levanta erro de escape invalido no intervalo.
- Linha 56: converte o escape do ultimo caractere.
- Linha 57: senao, usa o caractere atual como ultimo do intervalo.
- Linha 58: guarda esse caractere em `last`.
- Linha 59: verifica se o intervalo esta invertido.
- Linha 60: levanta erro se o inicio for maior que o fim.
- Linha 61: percorre todos os codigos do intervalo.
- Linha 62: adiciona cada caractere do intervalo ao conjunto.
- Linha 63: senao, se nao for intervalo, adiciona apenas o caractere isolado.
- Linha 64: adiciona esse caractere ao conjunto.
- Linha 65: avanca o cursor.
- Linha 66: linha em branco.
- Linha 67: se o laco terminar sem achar `]`, gera erro.
- Linha 68: linha em branco.
- Linha 69: linha em branco.
- Linha 70: define a funcao que tokeniza a regex.
- Linha 71: cria a lista de tokens da regex.
- Linha 72: inicializa o cursor.
- Linha 73: percorre a regex caractere por caractere.
- Linha 74: guarda o caractere atual.
- Linha 75: se houver barra invertida, trata escape.
- Linha 76: avanca uma posicao.
- Linha 77: se o escape terminar no fim da regex, gera erro.
- Linha 78: levanta erro de escape invalido no final.
- Linha 79: adiciona um token de caractere literal com o escape convertido.
- Linha 80: se encontrar `[`, chama a funcao de classe de caracteres.
- Linha 81: recebe o conjunto de caracteres e a nova posicao.
- Linha 82: adiciona um token do tipo `SET`.
- Linha 83: usa `continue` porque a posicao ja foi atualizada dentro da outra funcao.
- Linha 84: se encontrar `(`, adiciona token de parenteses esquerdo.
- Linha 85: cria token `LPAREN`.
- Linha 86: se encontrar `)`, adiciona token de parenteses direito.
- Linha 87: cria token `RPAREN`.
- Linha 88: se encontrar um operador de regex, cria token de operador.
- Linha 89: adiciona token `OP`.
- Linha 90: senao, trata o caractere como literal normal.
- Linha 91: adiciona token `CHAR`.
- Linha 92: avanca para o proximo caractere.
- Linha 93: devolve a lista de tokens.
- Linha 94: linha em branco.
- Linha 95: linha em branco.
- Linha 96: define a funcao que descobre se falta inserir concatenacao explicita.
- Linha 97: verifica se o token da esquerda pode ficar antes de concatenacao.
- Linha 98: verifica se o token da direita pode ficar depois de concatenacao.
- Linha 99: devolve `True` quando os dois lados indicam concatenacao implicita.
- Linha 100: linha em branco.
- Linha 101: linha em branco.
- Linha 102: define a funcao que insere o operador `.` de concatenacao.
- Linha 103: se a lista estiver vazia, devolve lista vazia.
- Linha 104: retorno para o caso vazio.
- Linha 105: inicia a saida com o primeiro token.
- Linha 106: percorre os outros tokens.
- Linha 107: se precisar concatenar, insere um token `.`.
- Linha 108: adiciona o operador de concatenacao.
- Linha 109: adiciona o token atual.
- Linha 110: devolve a nova lista de tokens.
- Linha 111: linha em branco.
- Linha 112: linha em branco.
- Linha 113: define a funcao que transforma a regex para notacao postfix.
- Linha 114: primeiro tokeniza a regex e insere concatenacoes implicitas.
- Linha 115: cria a lista de saida.
- Linha 116: cria a pilha de operadores.
- Linha 117: define a precedencia dos operadores.
- Linha 118: linha em branco.
- Linha 119: percorre os tokens da regex.
- Linha 120: se o token for caractere ou conjunto, vai direto para a saida.
- Linha 121: adiciona o token na saida.
- Linha 122: passa para o proximo token.
- Linha 123: linha em branco.
- Linha 124: se o token for parenteses de abertura, empilha.
- Linha 125: empilha `LPAREN`.
- Linha 126: passa para o proximo token.
- Linha 127: linha em branco.
- Linha 128: se o token for parenteses de fechamento, desempilha ate achar o de abertura.
- Linha 129: enquanto o topo nao for `LPAREN`, manda operadores para a saida.
- Linha 130: move o operador do topo para a saida.
- Linha 131: se nao achar parenteses de abertura, ha erro.
- Linha 132: levanta erro de parenteses desbalanceados.
- Linha 133: remove o `LPAREN` correspondente.
- Linha 134: passa para o proximo token.
- Linha 135: linha em branco.
- Linha 136: para operadores normais, compara precedencia com a pilha.
- Linha 137: continua enquanto houver operador na pilha.
- Linha 138: garante que o topo e um operador.
- Linha 139: compara a precedencia do topo com a do token atual.
- Linha 140: fecha a condicao do `while`.
- Linha 141: desempilha o operador de maior ou igual precedencia.
- Linha 142: empilha o operador atual.
- Linha 143: linha em branco.
- Linha 144: depois do laco principal, desempilha o que sobrou.
- Linha 145: remove o topo da pilha.
- Linha 146: se sobrou `LPAREN`, a regex esta errada.
- Linha 147: levanta erro de parenteses desbalanceados.
- Linha 148: manda o token final para a saida.
- Linha 149: devolve a regex em postfix.

## 5. `lexico/automata.py`

```python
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
```

- Linha 1: ativa anotacoes modernas de tipo.
- Linha 2: linha em branco.
- Linha 3: importa `deque`, usado na determinizacao.
- Linha 4: importa `dataclass` e `field`.
- Linha 5: importa `Iterable` para anotacao de tipos.
- Linha 6: linha em branco.
- Linha 7: importa o tipo `RegexToken` e a funcao `to_postfix`.
- Linha 8: importa `TokenSpec`.
- Linha 9: linha em branco.
- Linha 10: linha em branco.
- Linha 11: define `EPSILON` como `None`, representando transicao vazia.
- Linha 12: linha em branco.
- Linha 13: linha em branco.
- Linha 14: define a estrutura `NFA`.
- Linha 15: guarda o estado inicial do AFND.
- Linha 16: guarda as transicoes do AFND.
- Linha 17: guarda quais estados sao finais e qual token eles representam.
- Linha 18: guarda o alfabeto do automato.
- Linha 19: linha em branco.
- Linha 20: define o metodo para adicionar uma transicao ao AFND.
- Linha 21: insere a transicao `origin --symbol--> target`.
- Linha 22: garante que o estado destino exista na tabela.
- Linha 23: se o simbolo nao for epsilon, adiciona-o ao alfabeto.
- Linha 24: adiciona o simbolo ao conjunto do alfabeto.
- Linha 25: linha em branco.
- Linha 26: define o metodo que calcula o destino por um simbolo a partir de varios estados.
- Linha 27: cria o conjunto resultado.
- Linha 28: percorre cada estado de origem.
- Linha 29: adiciona ao resultado os destinos encontrados para aquele simbolo.
- Linha 30: devolve o conjunto de destinos.
- Linha 31: linha em branco.
- Linha 32: define o epsilon-fecho.
- Linha 33: comeca o fecho com os proprios estados recebidos.
- Linha 34: cria uma pilha para busca.
- Linha 35: enquanto houver estados na pilha, continua.
- Linha 36: retira um estado da pilha.
- Linha 37: percorre todos os destinos por epsilon.
- Linha 38: se o destino ainda nao entrou no fecho, adiciona.
- Linha 39: adiciona o novo estado ao fecho.
- Linha 40: empilha o novo estado para continuar expandindo.
- Linha 41: devolve o fecho como conjunto imutavel.
- Linha 42: linha em branco.
- Linha 43: linha em branco.
- Linha 44: define a estrutura de um estado do AFD.
- Linha 45: guarda o nome do estado, como `D0`.
- Linha 46: guarda o conjunto de estados do AFND representado por esse estado.
- Linha 47: guarda as transicoes do AFD.
- Linha 48: guarda o token associado ao estado final, quando existir.
- Linha 49: linha em branco.
- Linha 50: linha em branco.
- Linha 51: define a estrutura principal do AFD.
- Linha 52: guarda o estado inicial do AFD.
- Linha 53: guarda todos os estados do AFD.
- Linha 54: guarda o alfabeto ordenado.
- Linha 55: guarda o nome do estado de erro.
- Linha 56: linha em branco.
- Linha 57: define o metodo que consulta a proxima transicao do AFD.
- Linha 58: se o simbolo nao pertencer ao alfabeto, vai para erro.
- Linha 59: devolve o estado de erro.
- Linha 60: caso normal, devolve a transicao existente ou o erro.
- Linha 61: linha em branco.
- Linha 62: define o metodo que informa se um estado do AFD e final.
- Linha 63: devolve o `token_spec` associado ao estado.
- Linha 64: linha em branco.
- Linha 65: linha em branco.
- Linha 66: define a classe auxiliar para gerar ids de estados.
- Linha 67: define o construtor da fabrica.
- Linha 68: inicializa o contador em zero.
- Linha 69: linha em branco.
- Linha 70: define o metodo que cria um novo estado.
- Linha 71: guarda o valor atual.
- Linha 72: incrementa o contador.
- Linha 73: devolve o id criado.
- Linha 74: linha em branco.
- Linha 75: linha em branco.
- Linha 76: define a funcao que monta um AFND a partir da regex em postfix.
- Linha 77: cria a pilha de fragmentos de automato.
- Linha 78: linha em branco.
- Linha 79: define uma funcao auxiliar para copiar transicoes.
- Linha 80: recebe o dicionario de transicoes original.
- Linha 81: assinatura de retorno da funcao auxiliar.
- Linha 82: cria o dicionario clonado.
- Linha 83: percorre cada estado e suas arestas.
- Linha 84: copia cada conjunto de destinos para evitar aliasing.
- Linha 85: devolve a copia das transicoes.
- Linha 86: linha em branco.
- Linha 87: percorre cada token da regex em postfix.
- Linha 88: se o token for caractere ou conjunto, cria um fragmento basico.
- Linha 89: cria estado inicial do fragmento.
- Linha 90: cria estado final do fragmento.
- Linha 91: inicializa a tabela de transicoes desse fragmento.
- Linha 92: inicia o alfabeto local.
- Linha 93: decide se o token representa um caractere unico ou um conjunto.
- Linha 94: percorre os simbolos do token.
- Linha 95: adiciona a transicao do inicio para o fim.
- Linha 96: adiciona o simbolo ao alfabeto local.
- Linha 97: empilha o fragmento criado.
- Linha 98: passa para o proximo token.
- Linha 99: linha em branco.
- Linha 100: se nao for operador aqui, a postfix esta invalida.
- Linha 101: levanta erro.
- Linha 102: linha em branco.
- Linha 103: trata o operador de concatenacao.
- Linha 104: desempilha o fragmento da direita.
- Linha 105: desempilha o fragmento da esquerda.
- Linha 106: copia as transicoes da esquerda.
- Linha 107: percorre os estados da direita.
- Linha 108: garante que o estado exista na tabela nova.
- Linha 109: percorre cada simbolo e seus destinos.
- Linha 110: une as transicoes da direita na estrutura nova.
- Linha 111: conecta o fim da esquerda ao inicio da direita com epsilon.
- Linha 112: empilha o fragmento concatenado.
- Linha 113: passa para o proximo token.
- Linha 114: linha em branco.
- Linha 115: trata o operador de uniao `|`.
- Linha 116: desempilha o lado direito.
- Linha 117: desempilha o lado esquerdo.
- Linha 118: cria novo estado inicial.
- Linha 119: cria novo estado final.
- Linha 120: copia as transicoes da esquerda.
- Linha 121: percorre os estados da direita.
- Linha 122: garante os estados na tabela.
- Linha 123: percorre as arestas da direita.
- Linha 124: une as arestas no novo automato.
- Linha 125: cria epsilon do novo inicio para os dois ramos.
- Linha 126: cria epsilon do fim esquerdo para o novo fim.
- Linha 127: cria epsilon do fim direito para o novo fim.
- Linha 128: garante que o novo estado final exista.
- Linha 129: empilha o fragmento resultante da uniao.
- Linha 130: passa para o proximo token.
- Linha 131: linha em branco.
- Linha 132: trata o operador `*`.
- Linha 133: desempilha o fragmento.
- Linha 134: cria novo estado inicial.
- Linha 135: cria novo estado final.
- Linha 136: copia as transicoes do fragmento.
- Linha 137: cria epsilon do novo inicio para o fragmento e para o fim.
- Linha 138: cria epsilon do fim antigo para repetir ou encerrar.
- Linha 139: garante a existencia do novo estado final.
- Linha 140: empilha o fragmento resultante.
- Linha 141: passa para o proximo token.
- Linha 142: linha em branco.
- Linha 143: trata o operador `+`.
- Linha 144: desempilha o fragmento.
- Linha 145: cria novo estado inicial.
- Linha 146: cria novo estado final.
- Linha 147: copia as transicoes do fragmento.
- Linha 148: liga o novo inicio ao inicio antigo.
- Linha 149: liga o fim antigo de volta ao inicio ou ao novo fim.
- Linha 150: garante a existencia do novo estado final.
- Linha 151: empilha o fragmento resultante.
- Linha 152: passa para o proximo token.
- Linha 153: linha em branco.
- Linha 154: trata o operador `?`.
- Linha 155: desempilha o fragmento.
- Linha 156: cria novo estado inicial.
- Linha 157: cria novo estado final.
- Linha 158: copia as transicoes do fragmento.
- Linha 159: permite ir direto para o fim ou usar o fragmento.
- Linha 160: liga o fim antigo ao novo fim.
- Linha 161: garante a existencia do novo estado final.
- Linha 162: empilha o fragmento resultante.
- Linha 163: passa para o proximo token.
- Linha 164: linha em branco.
- Linha 165: se aparecer operador desconhecido, gera erro.
- Linha 166: levanta a excecao.
- Linha 167: linha em branco.
- Linha 168: no final, a pilha deve ter exatamente um automato.
- Linha 169: se nao tiver, a regex esta inconsistente.
- Linha 170: levanta erro.
- Linha 171: linha em branco.
- Linha 172: desempilha o automato final.
- Linha 173: devolve o AFND criado para aquela regex.
- Linha 174: linha em branco.
- Linha 175: linha em branco.
- Linha 176: define a funcao que junta os AFNDs de todos os tokens.
- Linha 177: cria a fabrica de estados.
- Linha 178: cria o estado inicial global.
- Linha 179: cria o AFND combinado.
- Linha 180: linha em branco.
- Linha 181: percorre cada token definido em `spec.py`.
- Linha 182: transforma a regex desse token em AFND.
- Linha 183: liga o inicio global ao inicio do fragmento por epsilon.
- Linha 184: percorre os estados do fragmento criado.
- Linha 185: garante que o estado exista no combinado.
- Linha 186: percorre as arestas do estado.
- Linha 187: une as transicoes ao AFND global.
- Linha 188: recupera o estado final do fragmento.
- Linha 189: marca esse estado final com o token correspondente.
- Linha 190: une o alfabeto local ao alfabeto global.
- Linha 191: linha em branco.
- Linha 192: garante que o estado inicial global exista na tabela.
- Linha 193: devolve o AFND combinado.
- Linha 194: linha em branco.
- Linha 195: linha em branco.
- Linha 196: define a funcao que transforma o AFND em AFD.
- Linha 197: cria a prioridade dos tokens com base na ordem em `spec.py`.
- Linha 198: ordena o alfabeto.
- Linha 199: calcula o epsilon-fecho do estado inicial.
- Linha 200: nomeia o primeiro estado do AFD como `D0`.
- Linha 201: cria o dicionario de estados do AFD.
- Linha 202: cria a fila de processamento.
- Linha 203: linha em branco.
- Linha 204: enquanto houver subconjuntos nao processados, continua.
- Linha 205: retira um subconjunto da fila.
- Linha 206: pega o nome desse subconjunto no AFD.
- Linha 207: coleta todos os tokens finais presentes no subconjunto.
- Linha 208: escolhe o token final com maior prioridade.
- Linha 209: linha em branco.
- Linha 210: cria o estado do AFD correspondente ao subconjunto.
- Linha 211: percorre cada simbolo do alfabeto.
- Linha 212: calcula o destino por esse simbolo e depois faz epsilon-fecho.
- Linha 213: se nao houver destino, ignora esse simbolo por enquanto.
- Linha 214: continua para o proximo simbolo.
- Linha 215: se esse subconjunto destino ainda nao recebeu nome, cria um.
- Linha 216: cria o nome `D1`, `D2` e assim por diante.
- Linha 217: coloca o novo subconjunto na fila.
- Linha 218: registra a transicao do estado atual para o destino.
- Linha 219: salva o estado montado na tabela de estados.
- Linha 220: linha em branco.
- Linha 221: define o nome do estado de erro.
- Linha 222: cria o estado de erro.
- Linha 223: percorre todos os estados ja criados.
- Linha 224: para cada simbolo, preenche transicoes faltantes com o erro.
- Linha 225: cria a transicao faltante apontando para `X`.
- Linha 226: cria o comportamento do proprio estado de erro, que sempre volta para ele mesmo.
- Linha 227: linha em branco.
- Linha 228: devolve o AFD pronto.
- Linha 229: linha em branco.
- Linha 230: linha em branco.
- Linha 231: define a funcao que formata a tabela do AFND para impressao.
- Linha 232: ordena o alfabeto.
- Linha 233: monta o cabecalho da tabela.
- Linha 234: cria as primeiras linhas da impressao.
- Linha 235: linha em branco.
- Linha 236: percorre os estados do AFND em ordem.
- Linha 237: marca o estado inicial com `->`.
- Linha 238: se o estado for final, adiciona `*`.
- Linha 239: acrescenta o asterisco.
- Linha 240: senao, coloca apenas um espaco.
- Linha 241: completa o marcador.
- Linha 242: cria a primeira coluna da linha com o nome do estado.
- Linha 243: monta a coluna de transicoes epsilon.
- Linha 244: adiciona essa coluna na linha.
- Linha 245: percorre cada simbolo do alfabeto.
- Linha 246: adiciona a coluna de destinos por esse simbolo.
- Linha 247: adiciona a linha pronta na lista final.
- Linha 248: devolve a tabela como texto.
- Linha 249: linha em branco.
- Linha 250: linha em branco.
- Linha 251: define a funcao que formata a tabela do AFD.
- Linha 252: monta o cabecalho com simbolos e token final.
- Linha 253: cria as primeiras linhas da tabela.
- Linha 254: linha em branco.
- Linha 255: ordena os estados para impressao.
- Linha 256: usa os valores dos estados no processo de ordenacao.
- Linha 257: coloca o estado de erro por ultimo e os `D0`, `D1` etc. em ordem.
- Linha 258: fecha a chamada do `sorted`.
- Linha 259: percorre os estados ordenados.
- Linha 260: marca o estado inicial com `->`.
- Linha 261: marca estados finais com `*`.
- Linha 262: cria a primeira coluna com o nome do estado.
- Linha 263: percorre cada simbolo do alfabeto.
- Linha 264: adiciona o destino correspondente na linha.
- Linha 265: adiciona o nome do token final ou `-`.
- Linha 266: salva a linha pronta.
- Linha 267: devolve a tabela completa como texto.
- Linha 268: linha em branco.
- Linha 269: linha em branco.
- Linha 270: define funcao auxiliar para mostrar caracteres especiais de forma legivel.
- Linha 271: cria um dicionario de exibicao.
- Linha 272: representa quebra de linha como `\n`.
- Linha 273: representa tab como `\t`.
- Linha 274: representa retorno de carro como `\r`.
- Linha 275: representa espaco como `<esp>`.
- Linha 276: fecha o dicionario.
- Linha 277: devolve a representacao especial, ou o proprio simbolo se nao houver traducao.

## 6. `lexico/lexer.py`

```python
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
```

- Linha 1: ativa anotacoes modernas de tipo.
- Linha 2: linha em branco.
- Linha 3: importa `dataclass`.
- Linha 4: linha em branco.
- Linha 5: importa as funcoes e estruturas de automatos.
- Linha 6: importa os tokens padrao e a classe `TokenSpec`.
- Linha 7: linha em branco.
- Linha 8: linha em branco.
- Linha 9: define a estrutura de uma entrada da tabela de simbolos.
- Linha 10: guarda a linha em que o lexema apareceu.
- Linha 11: guarda o lexema lido.
- Linha 12: guarda o rotulo do token.
- Linha 13: guarda o codigo do token.
- Linha 14: linha em branco.
- Linha 15: linha em branco.
- Linha 16: define a estrutura de um erro lexico.
- Linha 17: guarda a linha do erro.
- Linha 18: guarda o lexema que causou o erro.
- Linha 19: guarda a mensagem do erro.
- Linha 20: linha em branco.
- Linha 21: linha em branco.
- Linha 22: define a estrutura do resultado final da analise.
- Linha 23: guarda a fita.
- Linha 24: guarda a tabela de simbolos.
- Linha 25: guarda a lista de erros.
- Linha 26: linha em branco.
- Linha 27: define um metodo para transformar a fita em texto.
- Linha 28: monta a string no formato exigido pelo trabalho.
- Linha 29: linha em branco.
- Linha 30: linha em branco.
- Linha 31: define a classe principal do analisador lexico.
- Linha 32: define o construtor.
- Linha 33: guarda a lista de tokens.
- Linha 34: constroi o AFND combinado.
- Linha 35: determiniza o AFND e monta o AFD.
- Linha 36: linha em branco.
- Linha 37: define o metodo que analisa o texto de entrada.
- Linha 38: comeca no indice zero do texto.
- Linha 39: comeca contando as linhas a partir de 1.
- Linha 40: cria a lista da fita.
- Linha 41: cria a tabela de simbolos.
- Linha 42: cria a lista de erros.
- Linha 43: linha em branco.
- Linha 44: enquanto ainda houver texto para ler, continua.
- Linha 45: reinicia a leitura no estado inicial do AFD.
- Linha 46: limpa a informacao do ultimo estado final encontrado.
- Linha 47: coloca o cursor na posicao atual.
- Linha 48: linha em branco.
- Linha 49: tenta avancar o maximo possivel no AFD.
- Linha 50: calcula o proximo estado com base no caractere atual.
- Linha 51: se a transicao levar ao erro, para de avancar.
- Linha 52: interrompe o laco interno.
- Linha 53: atualiza o estado atual.
- Linha 54: avanca o cursor.
- Linha 55: consulta se o estado atual e final.
- Linha 56: se for final, guarda a melhor aceitacao ate agora.
- Linha 57: salva a posicao final do lexema e o token correspondente.
- Linha 58: linha em branco.
- Linha 59: se nenhum estado final foi encontrado, ha erro lexico.
- Linha 60: pega o caractere problematico.
- Linha 61: adiciona um erro na lista.
- Linha 62: adiciona `X` na fita.
- Linha 63: comeca a adicionar a entrada de erro na tabela de simbolos.
- Linha 64: cria a entrada com linha, lexema, rotulo de erro e codigo `X`.
- Linha 65: fecha a criacao da entrada.
- Linha 66: se o erro for uma quebra de linha, incrementa a linha atual.
- Linha 67: soma uma linha.
- Linha 68: avanca um caractere no texto.
- Linha 69: volta ao inicio do `while` principal.
- Linha 70: linha em branco.
- Linha 71: se houve aceitacao, recupera onde o lexema terminou e qual token ele representa.
- Linha 72: recorta o lexema reconhecido do texto.
- Linha 73: conta quantas quebras de linha existem dentro do lexema.
- Linha 74: linha em branco.
- Linha 75: se o token nao for para ignorar, registra na saida.
- Linha 76: adiciona o codigo do token na fita.
- Linha 77: comeca a adicionar a entrada da tabela de simbolos.
- Linha 78: cria a entrada com a linha atual.
- Linha 79: guarda o lexema lido.
- Linha 80: guarda o rotulo do token.
- Linha 81: guarda o codigo do token.
- Linha 82: fecha a criacao da entrada.
- Linha 83: fecha o append na tabela.
- Linha 84: linha em branco.
- Linha 85: atualiza o numero da linha atual.
- Linha 86: move o indice principal para o fim do lexema reconhecido.
- Linha 87: linha em branco.
- Linha 88: devolve o resultado completo da analise.
- Linha 89: linha em branco.
- Linha 90: define metodo que imprime a tabela do AFND.
- Linha 91: devolve a tabela formatada do AFND.
- Linha 92: linha em branco.
- Linha 93: define metodo que imprime a tabela do AFD.
- Linha 94: devolve a tabela formatada do AFD.
- Linha 95: linha em branco.
- Linha 96: linha em branco.
- Linha 97: define a funcao que cria o analisador padrao do projeto.
- Linha 98: devolve um `LexicalAnalyzer` usando os tokens de `DEFAULT_TOKEN_SPECS`.

## Observacao final

Os arquivos `README.md`, `ARTIGO.md` e os exemplos nao fazem parte da logica principal do programa. Eles servem para documentacao, demonstracao de uso e apoio na apresentacao do trabalho.
