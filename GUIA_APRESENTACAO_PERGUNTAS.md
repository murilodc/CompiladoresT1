# Guia rápido: perguntas que o professor pode fazer

Este guia é uma "cola" para apresentação do projeto de analisador léxico.

## 1) Como o projeto decide que um estado do AFD é final?
- No `DFAState`, um estado é final quando `token_spec` **não** é `None`.
- No método `accepting_state`, o código retorna esse `token_spec` do estado atual.
- Regra prática para explicar: `token_spec != None` significa estado de aceitação.

## 2) Onde isso aparece na saída?
- Na impressão da tabela do AFD:
  - `->` marca estado inicial.
  - `*` marca estado final.
  - coluna `Token` mostra o rótulo do token em estados finais.

## 3) Como o lexer escolhe o token quando há vários caminhos?
- Ele caminha caractere a caractere no AFD.
- Guarda o último estado de aceitação visitado (`last_accept`).
- Se parar, emite o token salvo no último estado final (regra de maior prefixo reconhecido).

## 4) E quando não reconhece nada?
- Se não alcança estado final, emite token de erro (`X`) para o lexema inválido.

## 5) O que acontece com espaços e comentários?
- Se o token reconhecido estiver marcado com `skip=True`, ele não entra na saída final.
- Isso costuma ser usado para ignorar `WS` (whitespace) e comentário.

## 6) Como explicar AFND -> AFD em 20 segundos?
- O AFND representa as regex com transições epsilon.
- A determinização cria estados do AFD como subconjuntos de estados do AFND.
- Se o subconjunto contém estado de aceitação, o estado correspondente do AFD vira final.

## 7) Frase pronta para abrir a apresentação
> "O coração do projeto está no AFD: cada estado final tem `token_spec` definido. Durante a leitura, o lexer mantém o último estado final alcançado e, quando não consegue avançar, produz o token desse último aceite."

## 8) Comando de demonstração
```bash
python3 main.py examples/entrada.txt --mostrar-automatos
```

## 9) Plano de estudo em 15 minutos
1. Ler só três trechos: `lexico/automata.py`, `lexico/lexer.py` e `main.py`.
2. Rodar o comando de demonstração acima.
3. Treinar respostas das perguntas 1, 3 e 4 (são as mais comuns em arguição).

## 10) Tem como fazer isso sem regex?
- Sim. Dá para montar o analisador léxico só com **AFD manual** (tabela de transições feita na mão).
- Nesse caso, você define estados e transições por caractere/classe de caractere (`letra`, `digito`, `espaco`, etc.) e marca estados finais com o token correspondente.
- Vantagem: mais fácil de explicar na apresentação inicial.
- Desvantagem: fica menos escalável quando crescer a linguagem (mais manutenção).

### Exemplo curto (sem regex)
- Estado `q0` (inicial):
  - se ler letra -> `q_id`
  - se ler dígito -> `q_num`
  - se ler `*` -> estado final `ASTERISCO`
- Estado `q_id`:
  - letra/dígito -> `q_id`
  - outro símbolo -> aceita `IDENTIFICADOR` e faz retrocesso de 1 caractere
- Estado `q_num`:
  - dígito -> `q_num`
  - outro símbolo -> aceita `NUMERO` e faz retrocesso de 1 caractere

Para este trabalho, o projeto atual usa regex para gerar AFND e depois AFD, mas o princípio de estado final continua igual: **estado final = estado que tem token associado**.

