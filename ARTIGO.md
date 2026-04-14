# Projeto 1: Construção de um Analisador Léxico com AFND e AFD

Autor(es): `Murilo De Carli, Jeferson Pompermeier e André Giachini`

Instituição: Universidade Federal da Fronteira Sul - Ciência da Computação - Campus Chapecó

## Introdução

O analisador léxico é a primeira etapa clássica de um compilador. Sua função é percorrer o texto-fonte de entrada e agrupá-lo em unidades léxicas chamadas tokens, que serão utilizadas pelas etapas seguintes da compilação, como análise sintática e análise semântica. Além de identificar palavras reservadas, identificadores, constantes e símbolos especiais, o reconhecedor léxico também precisa tratar separadores, detectar erros e registrar informações úteis para a continuação do processamento da linguagem.

Neste projeto foi desenvolvida uma implementação em Python 3 de um reconhecedor léxico baseado em autômatos finitos. A solução contempla a definição do conjunto de tokens, a construção de um autômato finito não determinístico (AFND), sua determinização para um autômato finito determinístico (AFD), a inclusão de estado de erro e a execução do algoritmo de reconhecimento. Como saída, o programa produz a fita de tokens no formato `FITA: E1 E2 E3 ... $` e uma tabela de símbolos contendo, no mínimo, linha, identificador e rótulo de cada cadeia reconhecida.

O artigo apresenta os conceitos teóricos utilizados, as decisões de projeto adotadas na implementação e os principais resultados observados durante a validação do analisador.

## Referencial teórico

Reconhecedores léxicos são frequentemente modelados por autômatos finitos, pois o conjunto de padrões léxicos de uma linguagem costuma ser descrito por expressões regulares ou gramáticas regulares. Um AFND permite representar de forma natural a composição de padrões por união, concatenação e fecho. Posteriormente, a determinização converte o AFND em um AFD equivalente, que é mais adequado para uso durante o reconhecimento, já que para cada símbolo lido existe no máximo uma transição possível a partir do estado atual.

No contexto de compiladores, cada estado final do autômato representa o reconhecimento de um token. Quando vários padrões compartilham prefixos, o autômato combinado evita a necessidade de testar cada token isoladamente. A estratégia de reconhecimento costuma utilizar o maior prefixo válido: o analisador avança caractere por caractere no AFD, guarda o último estado final visitado e, ao encontrar impossibilidade de transição, emite o token correspondente ao maior lexema reconhecido. Caso nenhum estado final tenha sido alcançado, o lexema é classificado como erro léxico.

Outro conceito importante é a tabela de símbolos. Mesmo em uma versão simplificada do projeto, a tabela registra informações relevantes sobre os lexemas reconhecidos, como a linha em que ocorrem, o identificador lido e o rótulo do token. Essa estrutura é fundamental para as fases seguintes de um compilador, pois concentra metadados sobre os elementos da entrada.

## Implementação e resultados

O projeto foi implementado em Python 3 e organizado em módulos. O arquivo `lexico/spec.py` define o conjunto de tokens da linguagem, associando a cada token um código (`E1`, `E2`, etc.), um rótulo descritivo e um padrão léxico. Para manter aderência ao exemplo do enunciado, foi adotado o seguinte conjunto: palavras reservadas `se`, `sai` e `foi`, além de um token para rótulo de variável. Esse rótulo foi derivado da gramática regular apresentada no PDF, `S ::= fA | aA | eA | iA` e `A ::= fA | aA | eA | iA | e`, cuja forma equivalente em expressão regular pode ser representada por `[faei][faei]*e`. Separadores em branco são reconhecidos pelo autômato, mas são ignorados na fita e na tabela de símbolos.

O módulo `lexico/regex_parser.py` implementa o tratamento das expressões regulares, incluindo classes de caracteres, concatenação implícita, união e operadores de repetição. Em seguida, `lexico/automata.py` utiliza uma construção por fragmentos para gerar o AFND correspondente aos padrões dos tokens. Os autômatos individuais são combinados em um AFND global com um estado inicial comum. Depois disso, é aplicada a determinização por conjuntos de estados, gerando um AFD equivalente. Também foi incluído explicitamente o estado de erro `X`, conforme solicitado no enunciado.

O reconhecimento léxico foi implementado em `lexico/lexer.py`. O algoritmo percorre a entrada mantendo o estado atual do AFD e o último estado final alcançado. Quando não há transição válida para o próximo caractere, o analisador emite o token mais longo já reconhecido. Se nenhum estado final foi alcançado, o caractere é classificado como erro léxico e o estado `X` é adicionado à fita. Esse processo também atualiza a tabela de símbolos com a linha, o lexema e o rótulo correspondente.

Como interface de execução, o arquivo `main.py` recebe um arquivo de entrada e imprime a fita gerada, a tabela de símbolos e, opcionalmente, as tabelas do AFND e do AFD. A implementação foi validada com testes automatizados e com entradas de exemplo. Em uma execução de teste aderente ao enunciado, a saída produzida foi `FITA: E1 E3 E2 E4 E4 E4 X $`, demonstrando o reconhecimento das três palavras reservadas, de cadeias válidas para rótulo de variável e de um erro léxico associado ao caractere `@`.

Os resultados mostram que a abordagem por autômatos atendeu ao objetivo do projeto. O analisador consegue reconhecer as cadeias descritas no exemplo do PDF, ignorar separadores, registrar ocorrências na tabela de símbolos e sinalizar erros de forma explícita. Além disso, a implementação separada em módulos facilita futuras extensões, como inclusão de novos tokens ou adaptação da linguagem reconhecida.

## Conclusões e referências

O projeto permitiu aplicar, de forma prática, conceitos fundamentais de linguagens formais e compiladores, especialmente expressões regulares, AFND, determinização e reconhecimento léxico. Foi construída uma solução funcional em Python 3 capaz de gerar a fita de saída e a tabela de símbolos, além de tratar erros léxicos por meio de um estado de erro no AFD.

Uma das principais dificuldades esteve na construção genérica dos autômatos a partir dos padrões dos tokens, pois foi necessário lidar com prioridades entre tokens, transições por epsilon e reconhecimento do maior prefixo válido. Apesar disso, os resultados obtidos foram consistentes com o comportamento esperado para um analisador léxico introdutório.

Como continuidade, a implementação pode ser integrada a um analisador sintático e pode também ser adaptada para fins didáticos, permitindo visualizar as tabelas do AFND e do AFD durante a execução. Isso torna o projeto útil não apenas como solução prática, mas também como apoio ao ensino de compiladores.

### Referências

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. Compilers: Principles, Techniques, and Tools.
- Material da disciplina de Construção de Compiladores.
