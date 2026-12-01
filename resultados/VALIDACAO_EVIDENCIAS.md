# validação: arquivos e resultados

## arquivos disponíveis

| Etapa | Arquivo | O que aparece no arquivo | O que dá para concluir |
|---|---|---|---|
| Lógica ideal | `resultados/validacao_counts.json` | 1.024 shots; r=30; fatores 7 e 11 | Valida o fluxo lógico ideal, não o circuito transpilado |
| E3 MPS ideal, 1.024 shots | `E3_ideal_mps_bond16_shots1024_counts.csv` | 975 bitstrings; soma=1.024; máximo=3 | CSV disponível, mas sem o JSON da execução |
| E3 MPS ideal, 8 shots | `E3_ideal_mps_bond16_shots8.json` | concluído; 8 resultados distintos; sem período/fatores | Execução curta separada, exploratória |
| E3 MPS ruidoso, 8 shots | artefato `validacao-E3-noisy` do workflow 46567642425 | concluído; 8 resultados distintos; r=60 válido no pós-processamento; sem fatores | Execução concluída, mas sem fatoração; o JSON local antigo é de uma tentativa anterior interrompida |
| Aer E0/E3 | `resultados/validacao_counts.json` | erro `Invalid option max_qubits` em ambos | Não houve comparação Aer dos circuitos transpilados |

## Auditoria estrutural do CSV MPS 1.024

- Linhas de resultados distintas: 975.
- Soma das frequências: 1.024.
- Frequência máxima: 3.
- JSON de execução pareado: não localizado no repositório.
- Consequência: não atribuir ao CSV, isoladamente, metadados de execução, tempo, versão, parâmetros MPS ou pós-processamento que não estejam nele.

O JSON/CSV local `E3_noisy_mps_bond16_shots8.*` pertence a uma tentativa anterior, interrompida manualmente. Ele não corresponde ao job posterior do GitHub Actions. Para a matriz comparativa, a fonte de verdade é o artefato `validacao-E3-noisy` do run 46567642425, baixado e inspecionado: status `completed`, 8 shots, 8 resultados distintos, período 60 válido no pós-processamento e nenhum fator recuperado. Não misturar arquivos de execuções diferentes.

Um registro anterior atribuía período 30 e fatores 7 e 11 ao pós-processamento da amostra MPS de 1.024 shots. Como o JSON correspondente não está versionado, essa atribuição não é reproduzível e foi retirada das conclusões. Os fatores 7 e 11 são afirmados somente para a simulação lógica ideal NumPy, cuja evidência está preservada em `resultados/validacao_counts.json`.

## Separação obrigatória das conclusões

1. **Equivalência/validação lógica:** a simulação ideal lógica recupera r=30 e (7,11).
2. **Circuito transpilado E3 ideal:** há CSV de 1.024 shots, porém sem metadados pareados; a amostra é dispersa e a validação permanece limitada.
3. **Circuitos transpilados E0/E3 sob ruído:** as duas execuções MPS compactadas foram concluídas com 8 shots cada, mas não recuperaram fatores; a amostra é exploratória e usa modelo simplificado.
4. **Comparação E0 versus E3 por Aer:** não realizada com sucesso; o JSON registra erro de opção.

Não dá para afirmar que houve fatoração com ruído, equivalência estatística entre E0 e E3 ou execução em uma QPU física.

## backend

- Qiskit documenta `FakeAachen` como backend fake de 156 qubits.
- A classe pública não declara diretamente a família/revisão do processador.
- A IBM informou em março de 2026 que o QPU real `ibm_aachen` foi atualizado para Heron r3.
- Formulação adotada: resultados medidos no snapshot `FakeAachen` de 156 qubits; Heron r3 é contexto do QPU real `ibm_aachen`, não uma propriedade diretamente verificada no objeto fake.

## experimentos

E0 é a referência. E1, E2, E3, E4, E6, E7 e E8 são sete experimentos adicionais concluídos, atendendo ao mínimo de seis. E5 permanece na tabela como pulado, sem métricas inventadas.


## Atualização: matriz MPS do GitHub Actions (01/12/2026)

Os quatro jobs da matriz terminaram com sucesso. Os artefatos JSON/CSV foram inspecionados diretamente:

| Configuração | Modo | Shots | Qubits compactados | Tempo (s) | Resultados distintos | Período | Fatores | Fatoração |
|---|---|---:|---:|---:|---:|---:|---:|---|
| E0 | ideal | 8 | 21 | 62,679 | 8 | — | — | não |
| E0 | ruidoso | 8 | 21 | 412,601 | 8 | — | — | não |
| E3 | ideal | 8 | 24 | 51,589 | 8 | — | — | não |
| E3 | ruidoso | 8 | 24 | 655,761 | 8 | 60 (válido no pós-processamento) | — | não |

As quatro execuções usaram Aer MPS, bond dimension máximo 16 e truncamento 1e-8. No E3 ruidoso, o pós-processamento marcou r=60 como válido, mas não recuperou fatores; portanto, não houve fatoração bem-sucedida. O resultado é exploratório: 8 shots são insuficientes para uma conclusão estatística.

O modelo de ruído é simplificado, derivado de `BackendProperties`: erro depolarizante para portas nativas e readout simétrico. Não inclui T1/T2, crosstalk, drift, leakage ou custom noise passes do `NoiseModel.from_backend`. A compactação remove barreiras e fios físicos sem instruções, preservando as operações do circuito transpilado.

E5 permanece pulado, sem métricas. A validação lógica NumPy de 1.024 shots (r=30, fatores 7 e 11) é uma etapa distinta e não deve ser confundida com as quatro simulações MPS de 8 shots.


## Matriz MPS do GitHub Actions — proveniência conferida

Workflow: [validacao MPS dos circuitos transpilados](https://github.com/laurabytes/shor-fakeaachen/actions/runs/46567642425), run 46567642425, commit `cddf891`. Os quatro jobs terminaram com sucesso. Os artefatos abaixo foram baixados e inspecionados:

| Artefato | Modo | Shots | Tempo (s) | Resultados distintos | Período/fatores |
|---|---|---:|---:|---:|---|
| `validacao-E0-ideal` | ideal | 8 | 62,679 | 8 | nenhum período/fator |
| `validacao-E0-noisy` | ruidoso | 8 | 412,601 | 8 | nenhum período/fator |
| `validacao-E3-ideal` | ideal | 8 | 51,589 | 8 | nenhum período/fator |
| `validacao-E3-noisy` | ruidoso | 8 | 655,761 | 8 | r=60 válido; nenhum fator |

Todos usaram Aer MPS, bond dimension máximo 16 e truncamento 1e-8. E0 foi compactado para 21 qubits e E3 para 24. Em E3 ruidoso, o pós-processamento encontrou r=60 e x=1; como x=1, a extração usual por MDC não produz fatores próprios de 77. Portanto, não houve fatoração bem-sucedida.

O modelo de ruído usa canal depolarizante com taxas `gate_error` e erro de leitura simétrico com taxas `readout_error` remapeadas do snapshot. Não inclui T1/T2, crosstalk, drift, leakage ou custom noise passes de `NoiseModel.from_backend`. O limite de 8 shots impede inferências estatísticas robustas.

Os resultados da matriz são independentes da simulação lógica NumPy ideal de 1.024 shots (r=30, fatores 7 e 11) e do CSV MPS ideal E3 de 1.024 shots sem JSON pareado. Não combinar essas etapas.
