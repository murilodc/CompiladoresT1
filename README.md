# Projeto 1: Reconhecedor Léxico SQL (enxuto)

Versão enxuta no estilo `app.py + lfa.py`, com:

- AFND manual para tokens SQL básicos
- determinização para AFD
- estado de erro
- análise léxica com FITA e tabela de símbolos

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

Espaços em branco são ignorados na saída final.

## Estrutura

- `app.py`: CLI e impressão da saída
- `lfa.py`: construção AFND, determinização AFD, análise léxica e formatação de tabelas
- `examples/entrada.txt`: entrada de exemplo

## Execução

```bash
python3 app.py examples/entrada.txt
```

Com tabelas AFND/AFD:

```bash
python3 app.py examples/entrada.txt --mostrar-automatos
```
