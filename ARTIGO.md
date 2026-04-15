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

O projeto foi implementado em Python 3 e organizado em módulos. O arquivo `lexico/spec.py` define o conjunto de tokens da linguagem, associando a cada token um código (`E1`, `E2`, etc.), um rótulo descritivo e um padrão léxico. Para manter o escopo simples, foi adotado um subconjunto pequeno de SQL, com as palavras reservadas `select`, `from` e `where`, além de identificadores, números inteiros e alguns símbolos básicos como `*`, `,`, `;` e `=`. Separadores em branco são reconhecidos pelo autômato, mas são ignorados na fita e na tabela de símbolos.

O módulo `lexico/regex_parser.py` faz o tratamento das expressões regulares utilizadas nos tokens. Em seguida, `lexico/automata.py` gera o AFND correspondente aos padrões definidos. Os autômatos dos tokens são reunidos em um AFND global com um único estado inicial. Depois disso, é aplicada a determinização, produzindo um AFD equivalente. Também foi incluído o estado de erro `X`, conforme solicitado no enunciado.

O reconhecimento léxico foi implementado em `lexico/lexer.py`. O algoritmo percorre a entrada caractere por caractere no AFD, guarda o último estado final encontrado e, quando não consegue mais avançar, registra o token reconhecido. Se nenhum estado final tiver sido alcançado, o caractere é tratado como erro léxico e o símbolo `X` é adicionado à fita. Ao mesmo tempo, o programa atualiza a tabela de símbolos com a linha, o lexema e o rótulo correspondente.

Como interface de execução, o arquivo `main.py` recebe um arquivo de entrada e imprime a fita gerada, a tabela de símbolos e, opcionalmente, as tabelas do AFND e do AFD. A implementação foi validada com entradas de exemplo. Em uma execução com a entrada `select nome,idade from alunos where idade = 18;`, a saída produzida na fita foi `FITA: E1 E9 E5 E9 E2 E9 E3 E9 E7 E8 E6 $`, demonstrando o reconhecimento das palavras reservadas, dos identificadores, do símbolo de igualdade e do número.

Os resultados mostram que a abordagem por autômatos atendeu ao objetivo do projeto. O analisador consegue reconhecer os lexemas definidos para a linguagem escolhida, ignorar separadores, registrar ocorrências na tabela de símbolos e sinalizar erros de forma explícita. A organização em módulos também facilita pequenas extensões futuras.

## Conclusões e referências

O projeto permitiu aplicar, de forma prática, conceitos fundamentais de linguagens formais e compiladores, especialmente expressões regulares, AFND, determinização e reconhecimento léxico. Foi construída uma solução funcional em Python 3 capaz de gerar a fita de saída e a tabela de símbolos, além de tratar erros léxicos por meio de um estado de erro no AFD.

Uma das principais dificuldades esteve na construção dos autômatos a partir dos padrões dos tokens e na etapa de determinização, pois foi necessário tratar transições por epsilon e o reconhecimento correto das cadeias da entrada. Apesar disso, os resultados obtidos foram consistentes com o comportamento esperado para um analisador léxico introdutório.

Como continuidade, a implementação pode ser integrada a um analisador sintático e pode também ser adaptada para fins didáticos, permitindo visualizar as tabelas do AFND e do AFD durante a execução. Isso torna o projeto útil não apenas como solução prática, mas também como apoio ao ensino de compiladores.

### Referências

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. Compilers: Principles, Techniques, and Tools.
- Material da disciplina de Construção de Compiladores.
