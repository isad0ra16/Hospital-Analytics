# Hospital Analytics | SIH/SUS – Rio de Janeiro

Análise de dados hospitalares do SUS, com pipeline reproduzível em Python e SQL e dashboard em Power BI.

## Problema de negócio

Como os registros de internação do SUS no Rio de Janeiro se distribuem por perfil demográfico, leito, procedimento, diagnóstico, desfecho e valor aprovado? A análise usa o arquivo RD do SIH/SUS, competência de processamento janeiro de 2024.

## Principais indicadores

| Indicador | Resultado |
| --- | ---: |
| Registros de AIH | 73.046 |
| Números de AIH distintos | 72.990 |
| Valor aprovado | R$ 125.440.636,13 |
| Valor médio por registro | R$ 1.717,28 |
| Permanência média | 6,12 dias |
| Mortalidade bruta | 6,39% |
| Idade média corrigida | 43,85 anos |

**Destaques:** 69,3% dos registros são de urgência; a alta complexidade representa 8,1% dos registros e 29,1% do valor aprovado; os 10% de maior valor concentram 57,74% do total.

A unidade de análise é o **registro de AIH**, não o paciente. A competência é de processamento, não uma série histórica. As taxas são brutas, sem ajuste de risco, e o valor aprovado não mede o custo real do atendimento.

## Dashboard

O modelo Power BI reúne 15 tabelas, 11 relacionamentos e 31 medidas DAX em seis páginas:

- Visão geral
- Perfil e origem
- Internações e permanência
- Mortalidade hospitalar
- Análise financeira
- Qualidade e metodologia

[Abrir o projeto PBIP](hospital_analytics/powerbi/HospitalAnalytics.pbip) · [Documentação do dashboard](hospital_analytics/docs/07_dashboard.md)

O repositório contém o projeto base, sem dados importados. A versão personalizada no Power BI Desktop e suas capturas reais ainda serão incorporadas.

## Pipeline

```mermaid
flowchart LR
    A[DATASUS RD] --> B[Ingestão e validação]
    B --> C[Tratamento em Parquet]
    C --> D[Auditoria e análise SQL]
    C --> E[Modelo estrela]
    R[SIGTAP · CNES · IBGE · TabWin] --> E
    E --> F[Power BI]
```

- Preservação dos 113 campos originais e registro de integridade SHA-256.
- Regras de qualidade explícitas, sem eliminar registros com AIH repetida.
- Reconciliação de indicadores via Pandas e DuckDB.
- Enriquecimento com fontes oficiais e validação do modelo dimensional.

## Organização

| Caminho | Conteúdo |
| --- | --- |
| [assets/](assets/) | Identidade visual e capturas do relatório |
| [hospital_analytics/](hospital_analytics/) | Projeto completo: pipeline, modelo Power BI, testes e configurações |
| [Documentação técnica](hospital_analytics/README.md) | Metodologia, fontes, validações e instruções de execução |
| [Resultados e evidências](hospital_analytics/reports/) | Relatórios agregados e indicadores de referência |

## Como executar

Instale o [uv](https://docs.astral.sh/uv/), clone este repositório e, dentro dele, execute:

```bash
cd hospital_analytics
uv sync --locked
uv run pytest
```

Para reproduzir os resultados reais, obtenha os arquivos oficiais conforme as [instruções de recuperação](hospital_analytics/docs/01_fontes_de_dados.md#recuperação-dos-dados) e siga o [passo a passo do pipeline](hospital_analytics/README.md#como-reproduzir). Os microdados e os arquivos intermediários não são versionados.

**Autoria:** Isadora Veiga.
