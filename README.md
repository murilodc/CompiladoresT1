# Projeto 1: Reconhecedor Lexico

Implementacao em Python 3 de um analisador lexico com:

- definicao de tokens da linguagem
- construcao de AFND por regex
- determinizacao para AFD
- adicao de estado de erro
- reconhecimento lexico com geracao de FITA
- geracao da Tabela de Simbolos

## Tokens da linguagem

O projeto foi ajustado para ficar aderente ao exemplo do PDF. A linguagem reconhecida e composta por:

- palavras reservadas `se`, `sai` e `foi`
- rotulos de variavel definidos pela GR:
  - `S ::= fA | aA | eA | iA`
  - `A ::= fA | aA | eA | iA | e`

A expressao regular equivalente utilizada para o rotulo de variavel e `[faei][faei]*e`.

| Codigo | Rotulo | Regex |
|---|---|---|
| E1 | SE | `se` |
| E2 | SAI | `sai` |
| E3 | FOI | `foi` |
| E4 | ROTULO_VARIAVEL | `[faei][faei]*e` |

Separadores em branco sao reconhecidos pelo automato, mas ignorados na FITA e na tabela.

## Estrutura

- `lexico/regex_parser.py`: parser de regex com concatenacao implicita, uniao, `*`, `+`, `?` e classes de caracteres
- `lexico/automata.py`: construcao do AFND, determinizacao e impressao das tabelas
- `lexico/lexer.py`: algoritmo de reconhecimento, FITA e Tabela de Simbolos
- `main.py`: interface de linha de comando

## Como executar

```bash
python3 main.py examples/entrada.txt
```

Para mostrar as tabelas do AFND e do AFD:

```bash
python3 main.py examples/entrada.txt --mostrar-automatos
```

Para rodar os testes:

```bash
python3 -m unittest discover -s tests
```

## Exemplo de saida

```text
FITA: E1 E3 E2 E4 E4 E4 X $
```

O simbolo `X` representa o estado de erro do AFD para lexemas nao reconhecidos.
