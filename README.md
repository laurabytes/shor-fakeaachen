# shor no fakeaachen

Projeto da disciplina **Computação Quântica Aplicada à Defesa Cibernética**.

O projeto compara estratégias de transpilação do circuito lógico de busca de ordem de Shor no snapshot FakeProvider `FakeAachen` (156 qubits). Esse backend é um snapshot de referência: não é uma QPU física nem mostra calibrações em tempo real.

## experimento

- Instância fixa: N = 77; a = 30
- Circuito lógico: 21 qubits (14 de contagem + 7 de alvo)
- Seed do transpiler: 42
- Referência E0: `optimization_level=1`, sem `initial_layout` manual
- E0 é a referência; E1–E4 e E6–E8 são sete experimentos adicionais concluídos
- E5 (DENSE/BASIC) foi pulado antes de produzir métricas; permanece explicitamente registrado como skipped

## backend

O Qiskit descreve `FakeAachen` como um backend fake de 156 qubits. Em março de 2026, a IBM informou que o QPU real `ibm_aachen` foi atualizado para Heron r3 em março de 2026. A classe fake não informa a revisão do processador. Por isso, Heron r3 aparece no relatório apenas como contexto do equipamento real `ibm_aachen`, e não como uma característica confirmada do snapshot usado.

## instalação

É necessário ter Python 3.12 instalado. As versões efetivamente registradas no ambiente experimental estão em `resultados/versions.json`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## como executar

```bash
# O shor_original.py contém o módulo quântico original do professor (biblioteca).
# Para reproduzir a execução experimental, use o executor do projeto:
python shor.py 77 --mode local --quantum --base 30

# Reaproveita resultados salvos; E5 permanece pulado
python shor_otimizado.py --resume --skip-experiment E5_dense_basic

# Validação lógica e testes automatizados
python validar.py --shots 1024 --seed 42
python -m unittest discover -s tests

# Execução MPS ideal curta e exploratória (não reproduz a amostra de 1.024 shots)
python validar_aer.py --config E3 --mode ideal --shots 8
```

A matriz MPS do GitHub Actions foi concluída para E0 e E3, nos modos ideal e ruidoso, com 8 shots por configuração. Os quatro artefatos JSON/CSV estão disponíveis no workflow `validacao MPS dos circuitos transpilados`; nenhum dos quatro produziu fatores. Em E3 ruidoso, o pós-processamento sinalizou r=60 como válido, mas não recuperou fatores. A amostra MPS de 1.024 shots continua sendo outro experimento exploratório, sem JSON pareado. E5 permanece pulado, sem métricas. Consulte `resultados/VALIDACAO_EVIDENCIAS.md` e a seção de limitações do relatório.

## arquivos do projeto

- `relatorio.pdf`: relatório técnico-científico para entrega.
- `relatorio.md`: versão textual integral e atualizada do relatório.
- `resultados.csv`: métricas de todos os experimentos, incluindo E5 como skipped.
- `resultados/`: snapshot, calibrações, configurações, gráficos, circuitos e evidências.
- `fontes_professor/`: quatro módulos recebidos como material-base, preservados separadamente dos módulos adaptados da raiz.

## auditoria e empacotamento

Antes de entregar, confira a proveniência das validações em `resultados/VALIDACAO_EVIDENCIAS.md`. Em particular, não trate o CSV ruidoso de 8 linhas como execução concluída: o JSON correspondente registra interrupção manual, então esse CSV está preservado apenas como artefato sem proveniência confirmada. A amostra MPS ideal de 1.024 shots também não tem JSON pareado.

Para gerar o ZIP com os arquivos obrigatórios e os materiais de reprodução:

```bash
python empacotar_entrega.py
```

O script verifica a presença dos arquivos obrigatórios e gera `entrega_shor_fakeaachen.zip`. Ele não cria nem substitui o PDF; confira se `relatorio.pdf` corresponde à versão atual de `relatorio.md` antes de enviar.

## entrega

O enunciado exige um arquivo ZIP com, no mínimo, `relatorio.pdf`, `shor_original.py`, `shor_otimizado.py`, `resultados.csv`, `requirements.txt` e `README.md`. Inclua também `relatorio.md` e `resultados/` para que os resultados possam ser auditados.

**Código-base:** `shor_original.py` é uma cópia literal de `fontes_professor/shor_quantum.py`. Os quatro arquivos enviados pelo professor estão preservados em `fontes_professor/`. Os módulos da raiz `quantum.py`, `classical.py`, `backends.py` e `resources.py` são versões adaptadas usadas pelo executor experimental; em particular, o pós-processamento clássico e o runner Aer não são cópias literais dos módulos originais. Essa distinção é documentada para que o avaliador consiga identificar o código-base e as adaptações.
