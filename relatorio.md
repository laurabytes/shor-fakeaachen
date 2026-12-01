# relatório · shor no fakeaachen

**aluna:** Laura Fagundes  
**disciplina:** Computação Quântica Aplicada à Defesa Cibernética  
**professor:** Anderson Fernandes Pereira dos Santos  
**backend:** `FakeAachen` (snapshot FakeProvider de 156 qubits; associação histórica com `ibm_aachen`, sem metadado de revisão exposto pela classe fake)  
**instância:** N = 77 · a = 30 · seed = 42

## resumo

este trabalho compara estratégias de transpilação para o circuito lógico de busca de ordem do algoritmo de Shor, mantendo a mesma implementação lógica e a mesma instância matemática. foram avaliadas oito configurações no total: E0 é a referência e E1, E2, E3, E4, E6, E7 e E8 são sete experimentos adicionais concluídos. E5 foi pulado antes de produzir métricas.

E3, com `optimization_level=3` e layout automático, apresentou o melhor resultado estrutural entre as execuções concluídas: menor profundidade, menor número de operações totais, menor número de operações 2Q e melhor proxy logarítmica. o tempo de transpilação foi maior que o da referência E0.

## 1. objetivo e circuito

o objetivo foi avaliar como níveis de otimização, métodos de layout e estratégias de roteamento afetam a implementação do circuito no snapshot FakeAachen.

a instância foi mantida fixa em todos os experimentos:

| parâmetro | valor |
|---|---:|
| módulo | N = 77 |
| base | a = 30 |
| registrador de contagem | 14 qubits |
| registrador de alvo | 7 qubits |
| total lógico | 21 qubits |
| seed do transpiler | 42 |

a referência E0 utiliza obrigatoriamente `optimization_level=1` e não define `initial_layout` manual. a implementação lógica não é alterada entre os experimentos.

## 2. metodologia

foram comparadas as seguintes configurações:

| id | configuração | status |
|---|---|---|
| E0 | nível 1, layout automático, sem layout manual | concluído · referência |
| E1 | nível 0, layout automático | concluído |
| E2 | nível 2, layout automático | concluído |
| E3 | nível 3, layout automático | concluído |
| E4 | layout SABRE e roteamento SABRE | concluído |
| E5 | layout DENSE e roteamento BASIC | pulado · sem métricas |
| E6 | layout manual em subgrafo conectado de menor custo de calibração | concluído |
| E7 | mesmo subconjunto de E6 com associação lógica-física invertida | concluído |
| E8 | layout manual em subgrafo central BFS | concluído |

E5 foi mantido no arquivo de resultados, mas foi pulado após a execução anterior ter sido encerrada pelo sistema operacional antes de produzir métricas. não foram estimados valores para E5.

### hipóteses e justificativa dos experimentos

A investigação foi organizada para separar três fatores que podem influenciar a compilação:

- **H1 — nível de otimização:** elevar o nível de otimização pode reduzir profundidade e operações, mas pode aumentar o tempo de compilação e não necessariamente escolher qubits/arestas de menor erro. E1, E2 e E3 comparam os níveis 0, 2 e 3 com a referência E0 no nível 1.
- **H2 — estratégia de layout/roteamento:** trocar o método automático padrão por SABRE pode alterar a região física escolhida mesmo quando as métricas estruturais permanecem iguais. E4 testa explicitamente layout SABRE e roteamento SABRE.
- **H3 — escolha e associação de qubits:** uma região conectada com custo de calibração estimado baixo pode melhorar a proxy, mas a ordem de associação dos qubits lógicos também importa. E6 testa o layout manual de menor custo estimado; E7 inverte a associação no mesmo conjunto; E8 testa uma região BFS central como controle espacial.
- **E5 — DENSE/BASIC:** foi planejado para comparar métodos alternativos, mas não produziu métricas porque a execução anterior foi encerrada antes de concluir. É reportado como pulado, não como resultado negativo.

As hipóteses são investigadas mantendo N=77, a=30, o circuito lógico, a seed 42 e o snapshot do backend. A comparação não isola perfeitamente um fator em todos os pares: E4 altera layout e roteamento ao mesmo tempo; por isso, seus resultados não permitem atribuir causalidade separada a cada método.

as métricas consideradas foram profundidade, operações totais, operações de dois qubits, qubits físicos ativos, tempo de transpilação e proxy independente de erros. o snapshot e as versões utilizadas estão registrados em `resultados/`.

## 3. caracterização do backend

o snapshot local do `FakeAachen` registra 156 qubits, 176 conexões não direcionadas e os parâmetros operacionais abaixo. A documentação oficial do Qiskit identifica `FakeAachen` como um backend fake de 156 qubits, mas não declara família/revisão do processador na descrição da classe. A IBM informou que o QPU real `ibm_aachen` foi atualizado para Heron r3 em março de 2026. Portanto, neste trabalho, Heron r3 é apresentado apenas como contexto do equipamento real associado ao nome Aachen, não como metadado comprovado do objeto `FakeAachen` utilizado.

| característica | valor |
|---|---:|
| qubits físicos | 156 |
| conexões não direcionadas | 176 |
| erro mediano de porta 1Q | 0,000159 |
| erro mediano de porta 2Q | 0,001535 |
| erro mediano de leitura | 0,007385 |
| T1 mediano | 232,35 µs |
| T2 mediano | 255,43 µs |

as portas principais do target são `rz`, `sx`, `x`, `cz` e `id`. o target também registra medição, reset, delay e controle condicional.

os valores são provenientes de um snapshot do FakeProvider. não representam calibração ao vivo nem execução em uma QPU física. a figura de topologia está em `resultados/topologia_fakeaachen.png`.

## 4. resultados

| experimento | profundidade | operações totais | operações 2Q | qubits físicos ativos | tempo (s) | log10(proxy) |
|---|---:|---:|---:|---:|---:|---:|
| E0 | 1.765.950 | 2.519.962 | 602.131 | 21 | 4,22 | -444,635 |
| E1 | 2.992.515 | 5.280.381 | 1.271.527 | 36 | 3,28 | -1724,125 |
| E2 | 1.437.404 | 2.171.877 | 544.979 | 21 | 8,31 | -488,067 |
| E3 | 1.412.349 | 2.117.589 | 531.587 | 24 | 11,19 | -426,295 |
| E4 | 1.765.950 | 2.519.962 | 602.131 | 21 | 3,97 | -5296,343 |
| E5 | — | — | — | — | — | — |
| E6 | 1.866.105 | 2.667.170 | 649.873 | 24 | 3,99 | -631,359 |
| E7 | 1.866.198 | 2.758.427 | 682.258 | 24 | 4,77 | -828,172 |
| E8 | 1.876.816 | 2.644.351 | 638.926 | 26 | 4,41 | -1701,664 |

E3 reduziu, em relação a E0:

- profundidade: **20,02%**;
- operações totais: **15,97%**;
- operações 2Q: **11,72%**.

a diferença de log10(proxy), E3 menos E0, foi de **+18,340**, favorecendo E3 dentro dessa aproximação. em contrapartida, o tempo de transpilação aumentou de 4,22 s para 11,19 s e o número de qubits físicos ativos passou de 21 para 24.

a proxy é calculada pelo produto dos termos de erro disponíveis no target, assumindo independência entre erros. como o produto direto pode sofrer underflow, a comparação utiliza `log10_fidelity_proxy_independent_errors`. a proxy não é uma probabilidade exata de sucesso.

### observações sobre roteamento

o CSV registra zero SWAPs explícitos após a tradução para portas nativas. isso não significa custo de roteamento nulo: operações SWAP podem ser decompostas em portas nativas antes da contagem final. por isso, o total de operações 2Q também é utilizado como indicador do custo estrutural.

## 5. análise crítica

### 5.1. como a topologia influenciou a implementação?

a conectividade física condiciona quais pares de qubits podem executar diretamente portas de dois qubits. E3 utilizou 24 qubits físicos para acomodar os 21 qubits lógicos. a topologia e a distribuição de erros precisam ser avaliadas em conjunto; a proximidade numérica dos índices físicos, sozinha, não indica qualidade.

### 5.2. o layout manual superou o automático?

não neste conjunto. E6, E7 e E8 apresentaram profundidade e quantidade de portas 2Q maiores que E0. a inversão da associação em E7 também piorou a contagem de portas 2Q em relação a E6. escolher uma região de menor erro individual não compensou o efeito do mapeamento sobre o circuito.

### 5.3. menor profundidade também significou melhor proxy de fidelidade?

A configuração E3 apresentou simultaneamente a menor profundidade (1.412.349) e o melhor log10(proxy) (-426,295) entre os experimentos concluídos. Entretanto, isso não significa que reduzir profundidade sempre melhore a proxy. O contraexemplo E2 teve profundidade de 1.437.404, menor que E0 (1.765.950), mas sua proxy foi pior: -488,067 contra -444,635. Portanto, a resposta depende da combinação de portas e dos qubits/arestas utilizados, não apenas da profundidade. E4 reforça essa conclusão: manteve exatamente as contagens estruturais de E0, mas sua proxy caiu para -5296,343. A proxy supõe erros independentes e não representa a probabilidade real de fatoração correta.

### 5.4. qual foi o impacto das operações 2Q e do roteamento?

E3 reduziu as operações 2Q em 11,72% frente a E0. embora o CSV registre zero SWAPs explícitos após a tradução, SWAPs podem ser decompostos em portas nativas. portanto, a contagem final de operações 2Q é mais informativa do que considerar apenas o número explícito de SWAPs.

### 5.5. qual estratégia é recomendada para o FakeAachen?

para a instância N=77, a=30 e o snapshot analisado, E3 é a estratégia recomendada quando a prioridade é reduzir profundidade e contagem de operações. a recomendação deve registrar o compromisso: maior tempo de compilação e uso de mais qubits físicos ativos.

### 5.6. quais características do equipamento foram determinantes? as conclusões generalizam?

foram relevantes a topologia com 176 conexões, o conjunto de portas nativas e a heterogeneidade dos erros de porta e leitura. as conclusões se limitam ao snapshot FakeAachen, às versões registradas e ao circuito desta instância. não devem ser generalizadas para outras QPUs ou para fatoração de chaves criptográficas reais.

## 6. validação

### circuito lógico de referência

a simulação lógica ideal NumPy, com 1.024 shots e seed 42, recuperou o período r = 30 e os fatores 7 e 11. essa evidência valida o fluxo lógico de referência; não corresponde à execução Aer dos circuitos transpilados.

### circuitos transpilados E0 e E3 — validação MPS

a matriz do GitHub Actions concluiu quatro execuções Aer/MPS, com bond dimension máximo 16, truncamento 1e-8 e 8 shots por configuração:

| configuração | modo | qubits compactados | tempo (s) | resultados distintos | período sinalizado | fatores |
|---|---|---:|---:|---:|---:|---|
| E0 | ideal | 21 | 62,679 | 8 | — | — |
| E0 | ruidoso | 21 | 412,601 | 8 | — | — |
| E3 | ideal | 24 | 51,589 | 8 | — | — |
| E3 | ruidoso | 24 | 655,761 | 8 | 60* | — |

*em E3 ruidoso, o pós-processamento sinalizou r=60 como período válido, mas não encontrou fatores próprios de 77. portanto, não houve fatoração bem-sucedida.

as quatro execuções concluíram tecnicamente, mas 8 shots por configuração constituem uma amostra muito pequena. cada execução produziu 8 resultados distintos. esses resultados são exploratórios e não permitem uma conclusão estatística robusta sobre equivalência ou probabilidade de sucesso da fatoração.

o modo ruidoso utiliza um modelo simplificado derivado das propriedades de calibração do snapshot: canal depolarizante para portas nativas e erro simétrico de leitura remapeado aos qubits compactados. o modelo não inclui relaxação T1/T2, crosstalk, drift, leakage ou os custom noise passes de NoiseModel.from_backend. a simulação MPS também é aproximada pelo limite de bond dimension e truncamento.

### amostra MPS ideal de 1.024 shots

há uma execução exploratória separada de E3 ideal com 1.024 shots, 975 resultados distintos e frequência máxima 3. apenas 6/1.024 medições ficaram a até uma unidade de contagem dos picos ideais esperados para r=30. como não há JSON pareado, não é possível reproduzir integralmente essa execução nem atribuir a ela um período recuperado ou fatores. o resultado permanece inconclusivo e não deve ser confundido com a matriz de 8 shots.

### interpretação e limites

a validação lógica ideal e a validação MPS dos circuitos transpilados são etapas distintas. a primeira recuperou r=30 e os fatores 7 e 11; as quatro simulações MPS de E0/E3 não recuperaram fatores. nenhuma dessas simulações foi executada em hardware quântico físico real.

## 7. conclusão

E3 foi a melhor configuração estrutural entre as execuções concluídas. em relação à referência E0, reduziu profundidade, operações totais e operações 2Q, além de obter o melhor valor da proxy logarítmica. o ganho veio acompanhado de maior tempo de transpilação e maior uso de qubits físicos.

os layouts manuais avaliados não superaram a referência. a simulação lógica ideal recuperou o período e os fatores, mas a validação dos circuitos transpilados permanece inconclusiva devido à dispersão observada na simulação MPS, à amostra ruidosa de apenas 8 shots e à ausência de uma simulação Aer concluída para E0.

## 8. ambiente e reprodutibilidade

| componente | versão |
|---|---:|
| Python | 3.12.0 |
| Qiskit | 2.6.2 |
| Qiskit Aer | 0.18.4 |
| qiskit-ibm-runtime | 0.52.1 |
| NumPy | 2.5.5 |
| Matplotlib | 3.11.2 |
| NetworkX | 3.7 |

os comandos de instalação e reprodução estão no `README.md`. os artefatos de evidência incluem `resultados.csv`, `backend_snapshot.json`, `calibracao_qubits.csv`, `calibracao_arestas.csv`, `validacao_reduzida.md` e os arquivos de contagem compactada. o script `otimizar.py` também exporta prévias textuais do circuito de referência e de E3 após transpilação, limitadas às primeiras 80 instruções para manter os arquivos legíveis.


## 9. arquivos de validação e limites

A validação foi separada por tipo de execução, de acordo com os arquivos disponíveis:

| etapa | arquivo | resultado disponível | limite |
|---|---|---|---|
| Circuito lógico ideal | `resultados/validacao_counts.json` (seção `logical_original_ideal_evidence`) e `resultados/validacao_reduzida.md` | 1.024 shots; período 30; fatores 7 e 11 | Simulação lógica ideal, não é execução Aer do circuito transpilado |
| E3 ideal MPS, 1.024 shots | `resultados/validacao_compacta/E3_ideal_mps_bond16_shots1024_counts.csv` | CSV contém 975 resultados distintos, soma 1.024 contagens e frequência máxima 3 | Não foi localizado JSON pareado dessa execução; parâmetros e metadados não podem ser conferidos apenas pelo CSV |
| E3 ideal MPS, 8 shots | `resultados/validacao_compacta/E3_ideal_mps_bond16_shots8.json` | Execução concluída; 8 resultados distintos; nenhum período/fator recuperado | É uma execução separada de apenas 8 shots; não deve ser confundida com o CSV de 1.024 shots |
| E3 ruidoso MPS, 8 shots | `resultados/validacao_compacta/E3_noisy_mps_bond16_shots8.json` | JSON registra interrupção manual e nenhuma contagem produzida | Não há resultado ruidoso concluído |
| Tentativa Aer E0/E3 | `resultados/validacao_counts.json` | Registra erro `AerError: Invalid option max_qubits` para E0 e E3 | Não produziu contagens ideais ou ruidosas para os circuitos transpilados |

O CSV MPS de 1.024 shots foi conferido: 975 resultados distintos, soma de 1.024 contagens e frequência máxima igual a 3. Como não há JSON correspondente no repositório, não se atribuem a essa amostra período recuperado nem fatores. Os únicos resultados de fatoração afirmados neste relatório são os da simulação lógica ideal NumPy, documentada separadamente.

Com os arquivos disponíveis, é possível afirmar que a simulação lógica ideal recuperou a fatoração e que existe uma amostra MPS ideal de E3 com 1.024 contagens muito dispersas. Não permite afirmar equivalência estatística entre circuito lógico, E0 e E3, nem sucesso de E3 sob ruído. A execução ruidosa não foi concluída e não há uma comparação equivalente no Aer. Isso limita a validação, mas não significa que a fatoração tenha falhado.

## 10. identificação do backend

A documentação oficial do Qiskit descreve `FakeAachen` como um backend fake de 156 qubits. A documentação IBM sobre processadores identifica a família Heron e suas revisões; o changelog IBM registra que o equipamento real `ibm_aachen` foi atualizado para Heron r3 em março de 2026. Contudo, a classe `FakeAachen` documentada não expõe, na descrição pública da classe, um campo explícito `processor_type` ou `revision`. Por isso, não afirmo que o snapshot local tenha uma identificação Heron r3 verificável. Os dados experimentais são atribuídos ao snapshot `FakeAachen` (156 qubits), e a referência Heron r3 é contextualizada como informação sobre o QPU real `ibm_aachen`.

## 11. arquivos para entrega

O enunciado pede um arquivo ZIP com `relatorio.pdf`, `shor_original.py`, `shor_otimizado.py`, `resultados.csv`, `requirements.txt` e `README.md`. O repositório contém esses arquivos, além dos módulos-fonte do professor preservados em `fontes_professor/`, dados do snapshot, calibrações, gráficos, circuitos e evidências de validação. A entrega final deve ser compactada como ZIP; o link do GitHub, sozinho, não substitui o arquivo compactado solicitado.


## 12. distribuição das portas nativas

O target do snapshot lista `rz`, `sx`, `x`, `cz`, `id`, `measure`, `reset`, `delay` e `if_else`. Nos circuitos compilados desta instância, as contagens efetivamente presentes no CSV são:

| experimento | CZ (2Q) | RZ | SX | X | medida |
|---|---:|---:|---:|---:|---:|
| E0 | 602.131 | 738.354 | 1.179.409 | 54 | 14 |
| E1 | 1.271.527 | 1.313.453 | 2.650.816 | 44.571 | 14 |
| E2 | 544.979 | 522.755 | 1.093.772 | 10.357 | 14 |
| E3 | 531.587 | 511.829 | 1.063.965 | 10.194 | 14 |
| E4 | 602.131 | 738.354 | 1.179.409 | 54 | 14 |
| E6 | 649.873 | 741.394 | 1.275.853 | 36 | 14 |
| E7 | 682.258 | 739.609 | 1.336.522 | 24 | 14 |
| E8 | 638.926 | 749.601 | 1.255.761 | 49 | 14 |

As contagens acima são extraídas de `native_gate_counts_json`; a coluna CZ coincide com `two_qubit_ops`. E5 não possui circuito nem métricas porque foi pulado. A contagem de portas é uma característica do circuito compilado, não uma estimativa isolada de sucesso.

## 13. mapeamento lógico-físico e regiões usadas

O CSV preserva os mapeamentos inicial e final em JSON. Para facilitar a auditoria, o arquivo `resultados/mapeamentos_experimentos.md` apresenta, para cada experimento concluído, a lista de qubits físicos ativos e os pares lógico→físico inicial e final. O número de qubits ativos é maior que 21 em E3, E6, E7 e E8 porque o circuito compilado utiliza fios auxiliares/ancillas ou índices físicos adicionais; a métrica não deve ser confundida com o número de qubits lógicos do circuito original.

O E4 utiliza uma região que inclui a aresta física (109, 110), cujo erro CZ no snapshot é 0,1266617. O erro médio 2Q usado no E4 foi 0,0186105, contra 0,0013318 em E0. Isso explica de forma consistente a degradação acentuada da proxy, apesar de E4 e E0 terem a mesma profundidade, o mesmo total de operações e o mesmo total de operações 2Q. A comparação é compatível com a hipótese de que a região escolhida por SABRE ficou exposta a uma conexão muito ruim; não prova, por si só, qual decisão interna do transpiler causou essa escolha.

## 14. topologia e implicações operacionais

O grafo do snapshot tem 156 vértices e 176 arestas não direcionadas, portanto a conectividade é esparsa em relação a um grafo completo. A topologia impõe restrições de adjacência às portas CZ; quando os qubits lógicos interagem em pares sem conexão física direta, o transpiler precisa adaptar o mapeamento e/ou inserir operações de movimentação equivalentes. O diagrama global está em `resultados/topologia_fakeaachen.png`, com destaque para a região conectada de menor custo de calibração e a região BFS central.

As calibrações também são heterogêneas. No arquivo de arestas, as ligações (19,35) e (149,150) têm erro reportado igual a 1,0; a ligação (109,110) tem 0,1266617 e (29,30) tem 0,1992493. Esses valores tornam inadequado escolher uma região apenas pela proximidade dos índices físicos. Devem ser lidos como dados do snapshot e não como calibração em tempo real. A presença de arestas com erro 1,0 também requer cautela: a proxy ignora instruções cujo erro não está no intervalo [0,1), conforme a implementação de coleta, de modo que valores ausentes ou inválidos não equivalem a erro zero.

## 15. circuitos antes e depois da transpilação

O circuito lógico original é construído por `build_order_finding_circuit(N=77, a=30)` e sua representação textual completa está em `resultados/circuito_logico.txt`. O script também gera prévias textuais limitadas às primeiras 80 instruções para os circuitos transpilados. Essas prévias são recortes ilustrativos, não desenhos integrais do circuito: o circuito transpilado tem mais de dois milhões de operações e não é legível como uma única figura convencional. Para a versão de entrega, devem ser inseridas imagens vetoriais ou PNG de um trecho representativo do circuito lógico e do mesmo trecho após decomposição, com legenda deixando claro o recorte e a escala. Não se deve apresentar a prévia de 80 instruções como se fosse o circuito inteiro.

## 16. limitações que permanecem abertas

1. A validação Aer dos circuitos transpilados não foi concluída: E0/E3 registraram erro de configuração `Invalid option max_qubits`. Isso é falha da chamada ao simulador, não resultado físico.
2. A amostra E3 MPS ideal de 1.024 shots não tem JSON pareado; não permite reconstruir parâmetros completos nem atribuir período/fatores.
3. A execução ruidosa MPS foi interrompida e não produziu contagens verificáveis.
4. O CSV mede SWAPs depois da tradução; por isso não informa SWAPs intermediários nem seu custo pré-decomposição.
5. As prévias dos circuitos transpilados são recortes de 80 instruções; ainda é necessário gerar figuras legíveis do circuito lógico e de um trecho correspondente após transpilação.
6. O arquivo `shor_original.py` da raiz contém uma implementação adaptada e ampliada (inclui modos local/Aer/IBM e funções auxiliares); a árvore atual não contém, em caminho claramente identificado, uma cópia verificável do arquivo original fornecido pelo professor. Antes da entrega, deve-se conferir a origem com o material distribuído na disciplina e incluir a cópia original sem alterações, mantendo a implementação de pesquisa separada.

Essas limitações são declaradas para não atribuir aos experimentos evidências que não existem. O relatório não afirma validação estatística completa de E0/E3 nem execução em hardware físico.


## 14. validação MPS reproduzível no GitHub Actions (01/12/2026)

Após a revisão anterior, foi executada com sucesso a matriz de validação MPS no GitHub Actions para E0 e E3, em modo ideal e ruidoso. Os quatro jobs terminaram com status `completed`; os artefatos JSON e CSV foram baixados e inspecionados. A execução preserva o circuito transpilado, removendo apenas barreiras e fios físicos sem instruções para compactação. O método é `matrix_product_state`, com bond dimension máximo 16, truncamento 1e-8 e 8 shots por configuração.

| configuração | modo | qubits compactados | tempo total (s) | resultados distintos | período recuperado | fatores | sucesso de fatoração |
|---|---|---:|---:|---:|---:|---|---|
| E0 | ideal | 21 | 62,679 | 8 | — | — | não |
| E0 | ruidoso | 21 | 412,601 | 8 | — | — | não |
| E3 | ideal | 24 | 51,589 | 8 | — | — | não |
| E3 | ruidoso | 24 | 655,761 | 8 | 60 (marcado válido pelo pós-processamento) | — | não |

**Interpretação:** as quatro execuções concluíram, mas cada uma utilizou somente 8 shots e produziu 8 resultados distintos. Nenhuma recuperou fatores. No E3 ruidoso, o pós-processamento marcou `r=60` como período válido, mas não encontrou fatores; isso não equivale a sucesso de fatoração. O resultado deve ser tratado como evidência exploratória, com amostra muito pequena, não como validação estatística nem como demonstração de quebra/fatoração bem-sucedida.

O modo ruidoso usa um modelo simplificado derivado de `BackendProperties` do snapshot: canal depolarizante para portas nativas e erro simétrico de leitura remapeado aos qubits compactados. O próprio JSON registra que o modelo não inclui relaxação T1/T2, crosstalk, drift, leakage ou os custom noise passes de `NoiseModel.from_backend`. A simulação MPS também é aproximada pelo limite de bond dimension e truncamento.

Os artefatos completos estão anexados ao workflow **“validacao MPS dos circuitos transpilados”**, execução do commit `cddf891`. Eles contêm os quatro JSONs e respectivos CSVs de contagem. A matriz não substitui a validação lógica ideal de 1.024 shots (que recuperou r=30 e fatores 7 e 11); são etapas distintas. Também não altera o status de E5: DENSE/BASIC continua pulado, sem métricas, pois o workflow isolado falhou antes de gerar artefato.

### Limites atualizados da validação

- **Validação lógica ideal:** 1.024 shots; recuperou r=30 e fatores 7 e 11.
- **MPS ideal/ruidoso E0/E3:** quatro execuções concluídas com 8 shots cada; nenhuma fatoração bem-sucedida.
- **E3 ruidoso:** o período r=60 foi sinalizado como válido pelo pós-processamento, mas sem fatores recuperados.
- **E5:** não executado com sucesso; sem métricas.
- **Escopo:** simulação local Aer/MPS sobre snapshot FakeAachen, não execução em hardware quântico real.
