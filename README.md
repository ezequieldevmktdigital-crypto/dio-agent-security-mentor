# dio-agent-security-mentor
Proposta conduzir uma análise estruturada de segurança, com foco em identificar, compreender, avaliar, mitigar e validar vulnerabilidades. A principio será feito +2 persona: Como o agente se comporta - Knowledge,Skill e AGENTS: estruturado pela OpenAI Generative-Pre-trained-Transformer e pelo Pre-trained do propio Hermes-agent!
# DIO Agent — Security Mentor

Projeto de especialização do DIO Agent para análise de vulnerabilidades, avaliação de riscos e orientação de mitigação.

## Objetivo

Transformar o DIO Agent em um mentor de cibersegurança capaz de conduzir análises estruturadas de vulnerabilidades, explicar causas raiz, avaliar riscos e recomendar correções seguras.

## Especialização

A especialização utiliza arquivos Markdown para definir:

- Skill de análise de vulnerabilidades.
- Base de conhecimento em segurança.
- Persona especializada em AppSec.
- Regras de acionamento da skill.

Não foi realizado treinamento ou fine-tuning de modelo. O comportamento é orientado pelos arquivos de instruções e conhecimento.

## Tecnologias

- Python
- SQLite
- Git e GitHub
- VS Code
- Hermes
- DIO Agent
- OWASP
- MITRE ATT&CK

## Estrutura

```text
agent/
  persona.md
  knowledge/
    security-basics.md

skills/
  vulnerability-analysis/
    SKILL.md
    README.md

examples/
  sql-injection-lab/
    app.py
    app-secure.py

evidence/
```

## Vulnerabilidade estudada

SQL Injection em consulta de autenticação, causada pela concatenação de entradas do usuário na instrução SQL.

## Mitigação

Utilização de consultas parametrizadas para separar os valores de entrada da estrutura SQL.

## Metodologia

1. Contextualização
2. Identificação
3. Análise técnica
4. Avaliação de impacto
5. Avaliação de probabilidade
6. Classificação de severidade
7. Mitigação
8. Validação
9. Registro de evidências

## Como executar

Os exemplos são destinados a um ambiente local de laboratório.

```bash
python3 examples/sql-injection-lab/app.py
```

Versão corrigida:

```bash
python3 examples/sql-injection-lab/app-secure.py
```

Para executar o DIO Agent, siga as instruções oficiais do repositório base e execute o Hermes a partir do diretório raiz do projeto, respeitando as configurações exigidas pelo harness.

## Melhoria implementada

Padronização das análises com classificação de impacto, probabilidade, severidade, evidência, confiança e status da vulnerabilidade.

## Segurança

Este projeto possui finalidade educacional. Os testes devem ser executados em sistemas próprios, ambientes isolados ou sistemas com autorização explícita.

## Autor

Projeto desenvolvido para fins de estudo e portfólio em cibersegurança e AppSec.
