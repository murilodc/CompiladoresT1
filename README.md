# Projeto 1: Reconhecedor Lexico

Implementacao em Python 3 de um analisador lexico com:

- definicao de tokens da linguagem
- construcao de AFND por regex
- determinizacao para AFD
- adicao de estado de erro
- reconhecimento lexico com geracao de FITA
- geracao da Tabela de Simbolos

## Tokens da linguagem

O projeto usa um subconjunto pequeno de SQL para atender aos requisitos do trabalho. Foram escolhidos poucos tokens, suficientes para demonstrar a construção do AFND, a determinização para AFD e o reconhecimento léxico.

- palavras reservadas `select`, `from` e `where`
- identificadores
- numeros inteiros
- simbolos `*`, `,`, `;` e `=`

| Codigo | Rotulo | Regex |
|---|---|---|
| E1 | SELECT | `select` |
| E2 | FROM | `from` |
| E3 | WHERE | `where` |
| E4 | ASTERISCO | `\*` |
| E5 | VIRGULA | `,` |
| E6 | PONTO_E_VIRGULA | `;` |
| E7 | IGUAL | `=` |
| E8 | NUMERO | `[0-9]+` |
| E9 | IDENTIFICADOR | `[a-z][a-z0-9]*` |

Separadores em branco sao reconhecidos pelo automato, mas ignorados na FITA e na tabela.

## Estrutura

- `lexico/regex_parser.py`: parser simples para as expressoes regulares dos tokens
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

## Exemplo de saida

```text
FITA: E1 E9 E5 E9 E2 E9 E3 E9 E7 E8 E6 X $
```

O simbolo `X` representa o estado de erro do AFD para lexemas nao reconhecidos.
