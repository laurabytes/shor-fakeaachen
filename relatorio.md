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

os layouts manuais avaliados não superaram a referência. a simulação lógica ideal recuperou o período e os fatores, mas a validação dos circuitos transpilados permanece exploratória devido à amostra MPS de apenas 8 shots por cenário. A tentativa Aer full-width de E0 não produziu contagens; isso é distinto das execuções MPS compactadas de E0/E3, que foram concluídas, mas não recuperaram fatores.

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

A validação dos circuitos transpilados foi atualizada com os artefatos da matriz GitHub Actions executada em 01/12/2026 (workflow “validacao MPS dos circuitos transpilados”, run 46567642425, commit `cddf891`). Os quatro jobs terminaram com sucesso e seus JSON/CSV foram baixados e inspecionados. Esses artefatos são a fonte de verdade para a matriz abaixo.

| etapa | arquivo/evidência | resultado disponível | interpretação |
|---|---|---|---|
| Circuito lógico ideal NumPy | `resultados/validacao_reduzida.json` | 1.024 shots; 141 resultados distintos; r=30; fatores 7 e 11 | Valida o fluxo lógico ideal implementado em NumPy; não é execução Aer do circuito transpilado |
| E0 ideal MPS | artefato `validacao-E0-ideal` | 8 shots; 8 resultados distintos; 62,679 s; sem período/fatores | Execução concluída, amostra exploratória |
| E0 ruidoso MPS | artefato `validacao-E0-noisy` | 8 shots; 8 resultados distintos; 412,601 s; sem período/fatores | Execução concluída com modelo de ruído simplificado |
| E3 ideal MPS | artefato `validacao-E3-ideal` | 8 shots; 8 resultados distintos; 51,589 s; sem período/fatores | Execução concluída, amostra exploratória |
| E3 ruidoso MPS | artefato `validacao-E3-noisy` | 8 shots; 8 resultados distintos; 655,761 s; r=60 sinalizado como válido; sem fatores | Execução concluída; não houve fatoração |

A matriz utilizou Aer com método `matrix_product_state`, bond dimension máximo 16 e truncamento (10^{-8}). Os circuitos foram compactados removendo barreiras e fios físicos sem instruções; as operações do circuito transpilado foram preservadas. E0 utilizou 21 qubits compactados e E3, 24.

**Reconciliação de proveniência:** o arquivo versionado anteriormente como `E3_noisy_mps_bond16_shots8.json` registrava uma tentativa local interrompida manualmente. Esse arquivo é anterior à matriz do GitHub Actions e não representa a execução concluída do workflow. Para evitar mistura de execuções, os valores de E3 ruidoso apresentados neste relatório vêm exclusivamente do artefato `validacao-E3-noisy` do run 46567642425. O CSV antigo associado à tentativa interrompida não é usado como evidência da matriz.

A amostra MPS ideal de E3 com 1.024 shots continua sendo um experimento separado: o CSV tem 975 resultados distintos, soma 1.024 contagens e frequência máxima 3, mas não possui JSON pareado no repositório. Por isso, não são atribuídos a essa amostra parâmetros completos, período recuperado ou fatores.

A tentativa Aer full-width registrada em `resultados/validacao_counts.json` também é separada: apresentou o erro `Invalid option max_qubits` e não produziu contagens para E0/E3. Ela não invalida os quatro jobs MPS compactados, que são execuções distintas.

## 9.1. interpretação dos resultados de validação

A evidência permite afirmar que a simulação lógica ideal NumPy recuperou r=30 e os fatores 7 e 11. Nas quatro simulações MPS compactadas de 8 shots, nenhuma configuração recuperou fatores. Em E3 ruidoso, r=60 satisfaz a condição modular registrada pelo pós-processamento, mas (a^{r/2} \bmod N=1); assim, a extração usual não produz fatores próprios. Um período matematicamente válido, isoladamente, não garante fatoração.

Oito shots por configuração são insuficientes para estimar probabilidades de sucesso ou sustentar equivalência estatística entre distribuições. Os quatro resultados MPS devem ser tratados como evidência exploratória de execução e comportamento observado, não como validação estatística conclusiva do circuito.

O modelo ruidoso foi construído a partir de taxas `gate_error` e `readout_error` do snapshot, com canal depolarizante para portas nativas e erro de leitura simétrico remapeado aos qubits compactados. Não inclui relaxação T1/T2, crosstalk, drift, leakage ou os custom noise passes de `NoiseModel.from_backend`. A aproximação MPS também é limitada pelo bond dimension e pelo truncamento.

Em consequência, o relatório distingue: (i) recuperação de fatores na simulação lógica ideal; (ii) execução dos circuitos transpilados por MPS; (iii) comportamento sob o modelo de ruído simplificado; e (iv) probabilidade de sucesso da fatoração. Os dados disponíveis não autorizam afirmar execução em QPU física nem estimar uma taxa confiável de sucesso.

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

1. E5 (DENSE/BASIC) não concluiu e não possui métricas; permanece identificado como pulado.
2. A amostra E3 MPS ideal de 1.024 shots não possui JSON pareado; por isso, não permite reconstruir todos os parâmetros nem atribuir período/fatores.
3. As quatro execuções MPS da matriz E0/E3 concluíram com 8 shots cada, mas não produziram fatoração bem-sucedida; a amostra é exploratória e pequena.
4. O modelo ruidoso utilizado na matriz MPS é simplificado e não incorpora T1/T2, crosstalk, drift, leakage ou os custom noise passes de NoiseModel.from_backend.
5. O CSV mede SWAPs depois da tradução; por isso, não informa necessariamente SWAPs intermediários nem seu custo pré-decomposição.
6. As prévias textuais de 80 instruções são recortes ilustrativos, não circuitos completos. O PDF revisado apresenta diagramas esquemáticos do fluxo lógico e de um trecho representativo após transpilação, identificando explicitamente o recorte e as portas nativas; as métricas integrais permanecem nas tabelas e no CSV.
7. Os quatro módulos recebidos como material-base permanecem preservados em `fontes_professor/`. Para atender ao nome de arquivo exigido no pacote, `shor_original.py` na raiz foi substituído por uma cópia literal de `fontes_professor/shor_quantum.py`, que contém a implementação do circuito quântico de busca de ordem. Os módulos clássicos, de backend e de recursos originais acompanham a cópia em `fontes_professor/`. As versões adaptadas utilizadas no fluxo experimental permanecem separadas na raiz (`quantum.py`, `classical.py`, `backends.py` e `resources.py`).

Essas limitações são declaradas para não atribuir aos experimentos evidências que não existem. O relatório não afirma validação estatística completa de E0/E3 nem execução em hardware físico.

## 17. validação MPS reproduzível no GitHub Actions (01/12/2026)

A matriz do GitHub Actions (run 46567642425, commit `cddf891`) concluiu com sucesso para E0 e E3, em modo ideal e ruidoso. Os quatro artefatos JSON/CSV foram baixados e inspecionados diretamente; eles são a fonte de verdade para a tabela abaixo. A execução utiliza `matrix_product_state`, bond dimension máximo 16, truncamento 1e-8 e 8 shots por configuração. Para compactar os circuitos, são removidas barreiras e linhas físicas sem instruções; as operações do circuito transpilado são preservadas.

| configuração | modo | qubits compactados | tempo total (s) | resultados distintos | período sinalizado | fatores | fatoração |
|---|---|---:|---:|---:|---:|---|---|
| E0 | ideal | 21 | 62,679 | 8 | — | — | não |
| E0 | ruidoso | 21 | 412,601 | 8 | — | — | não |
| E3 | ideal | 24 | 51,589 | 8 | — | — | não |
| E3 | ruidoso | 24 | 655,761 | 8 | 60* | — | não |

*em E3 ruidoso, o pós-processamento sinalizou r=60 como período válido, mas não encontrou fatores próprios de 77. Portanto, não houve fatoração bem-sucedida.

As quatro execuções concluíram tecnicamente, mas 8 shots por configuração constituem uma amostra muito pequena. Cada execução produziu 8 resultados distintos. Esses resultados são exploratórios, não uma validação estatística robusta.

O modo ruidoso usa um modelo simplificado derivado de `BackendProperties` do snapshot: canal depolarizante para portas nativas e erro simétrico de leitura remapeado aos qubits compactados. O JSON registra que o modelo não inclui relaxação T1/T2, crosstalk, drift, leakage ou os custom noise passes de `NoiseModel.from_backend`. A simulação MPS também é aproximada pelo limite de bond dimension e truncamento.

Os artefatos estão anexados ao workflow **“validacao MPS dos circuitos transpilados”**, [execução 46567642425](https://github.com/laurabytes/shor-fakeaachen/actions/runs/46567642425), commit `cddf891`. O JSON versionado anteriormente para E3 ruidoso corresponde a uma tentativa local interrompida e foi superado pelo artefato concluído do workflow; não deve ser usado para contradizer a matriz. A matriz não substitui a validação lógica ideal de 1.024 shots (que recuperou r=30 e fatores 7 e 11); são etapas distintas. E5 continua sem métricas.


## 18. ferramentas auxiliares e apoio computacional

O desenvolvimento foi realizado em Python e Qiskit, com uso das bibliotecas listadas na seção de ambiente. O NumPy foi utilizado na simulação lógica ideal e em operações numéricas; o Qiskit e o Qiskit Aer foram utilizados para construir, transpilar e simular os circuitos; o NetworkX apoiou a análise da topologia; e o Matplotlib foi utilizado na geração de gráficos. O GitHub Actions foi utilizado para automatizar a matriz de simulações MPS e armazenar os artefatos de execução.

Ferramentas de IA generativa foram utilizadas como apoio auxiliar à revisão textual, organização da documentação, esclarecimento de conceitos e identificação de inconsistências durante a revisão. Essas ferramentas não substituíram a execução do código, não produziram os dados experimentais e não foram tratadas como fonte de resultados. As métricas, contagens, tempos e evidências apresentados foram obtidos dos scripts, arquivos CSV/JSON e artefatos de execução identificados neste relatório. A seleção, conferência e interpretação final dos resultados permanecem sob responsabilidade da autora.

