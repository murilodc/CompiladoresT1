# Projeto 1: Reconhecedor Léxico SQL (nível básico)

Implementação em Python 3 de um analisador léxico simples para SQL, no estilo AFND -> AFD:

- definição manual dos tokens
- construção manual do AFND (sem parser de regex)
- determinização para AFD
- adição de estado de erro
- reconhecimento léxico com geração de FITA
- geração de tabela de símbolos

## Tokens reconhecidos

| Código | Rótulo | Exemplo |
|---|---|---|
| E1 | SELECT | `select` |
| E2 | FROM | `from` |
| E3 | WHERE | `where` |
| E4 | ASTERISCO | `*` |
| E5 | VIRGULA | `,` |
| E6 | PONTO_E_VIRGULA | `;` |
| E7 | IGUAL | `=` |
| E8 | NUMERO | `18` |
| E9 | IDENTIFICADOR | `idade` |

Espaços em branco são reconhecidos e ignorados na saída final.

## Estrutura

- `lfa.py`: regras dos tokens, construção AFND, determinização e formatação das tabelas
- `main.py`: leitura do arquivo, execução da análise e impressão da saída

## Como executar

```bash
python3 main.py examples/entrada.txt
```

Para mostrar AFND e AFD:

```bash
python3 main.py examples/entrada.txt --mostrar-automatos
```

## Exemplo de saída

```text
FITA: E1 E9 E5 E9 E2 E9 E3 E9 E7 E8 E6 X $
```

`X` representa erro léxico (caractere/lexema não reconhecido).
