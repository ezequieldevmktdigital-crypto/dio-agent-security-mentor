# DIO Agent — Security Mentor

Projeto educacional que especializa o DIO Agent como mentor de AppSec e análise de vulnerabilidades usando arquivos de instruções e conhecimento (Markdown), sem fine-tuning ou treinamento de modelo.


## Objetivo

Conduzir análises estruturadas: coletar contexto, identificar e documentar evidências, explicar causa raiz, estimar impacto e probabilidade, justificar severidade, recomendar mitigação e orientar validação.

## O que foi criado

- `skills/vulnerability-analysis/SKILL.md`: roteiro que o agente segue durante análises.
- `skills/vulnerability-analysis/README.md`: explicação da skill e como evoluí-la.
- `agent/knowledge/security-basics.md`: fundamentos de vulnerabilidade, ameaça, risco, CIA e práticas de segurança.
- `agent/persona.md`: comportamento e tom do mentor de AppSec.
- `AGENTS.md`: catálogo e acionamento da skill.
- `examples/sql-injection-lab/app.py`: demonstração local e deliberadamente vulnerável de SQL Injection.
- `examples/sql-injection-lab/app-secure.py`: exemplo mitigado com consulta parametrizada.
- `evidence/README.md`: instruções para inserir evidências reais (screenshots).

## Estrutura

```text
dio-agent-security/
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── examples/
│   └── sql-injection-lab/
│       ├── app.py
│       └── app-secure.py
└── evidence/
    └── README.md
```

## Pré-requisitos e execução

Os exemplos requerem Python 3 e usam somente a biblioteca padrão (`sqlite3`). Execute apenas em ambiente local de laboratório.


### Versão vulnerável (demonstrativa)

Na raiz do repositório:

```bash
python3 examples/sql-injection-lab/app.py
```

Credenciais de demonstração: `admin` / `LabPass123`.

O programa imprime a consulta gerada para ajudar a visualizar o erro de concatenação. Use apenas entradas de teste no programa local.

### Versão mitigada

```bash
python3 examples/sql-injection-lab/app-secure.py
```

A versão segura usa placeholders e parâmetros separados. Para sistemas reais, nunca armazene senhas em texto puro; use hashing de senha apropriado (Argon2id, bcrypt ou scrypt), controles de autenticação e tratamento seguro de erros.

## Usar no DIO Agent / Hermes

1. Obtenha o repositório oficial DIO Agent seguindo o README e as instruções atuais de instalação do Hermes.
2. Integre os arquivos de especialização deste projeto ao layout do repositório base, conferindo os caminhos existentes antes de sobrescrever qualquer arquivo.
3. Abra o terminal do VS Code na pasta raiz do projeto (a pasta que contém `AGENTS.md`) e execute o comando do Hermes indicado pela documentação instalada.
4. Peça uma análise do `examples/sql-injection-lab/app.py` e instrua o agente a não editar nada inicialmente.
5. Depois, peça que revise o `app-secure.py` e proponha testes locais para validar a mitigação.

> Os comandos de instalação e inicialização do Hermes podem mudar. Consulte a documentação oficial do DIO Agent/Hermes e não copie comandos desatualizados às cegas.


## Metodologia de análise

1. Contexto e escopo/autorização.
2. Identificação e evidências.
3. Causa raiz e condições de ocorrência.
4. Impacto (confidencialidade, integridade, disponibilidade).
5. Probabilidade e justificativa.
6. Severidade e confiança.
7. Referência MITRE ATT&CK quando pertinente e verificada.
8. Mitigação da causa raiz e controles complementares.
9. Validação, testes funcionais/regressão e risco residual.

## Melhoria adicional

A saída da análise foi padronizada com status e confiança da evidência, além de impacto, probabilidade e severidade, para facilitar comparação e revisão. Os valores são estimativas qualitativas e devem ser justificados; não equivalem automaticamente a um score CVSS.

## Evidências

Adicione capturas de tela reais do agente e do terminal em `evidence/`. Veja `evidence/README.md` para nomes sugeridos. Não são incluídas capturas fictícias neste ZIP.


## Segurança e limites

Este laboratório foi criado para fins didáticos e locais. Não execute testes contra sistemas de terceiros sem autorização explícita. O código vulnerável é intencionalmente inseguro e não deve ser reutilizado em aplicações reais.


## Licença

Adicione a licença que você escolher antes de publicar. Verifique também a licença do repositório base DIO Agent caso copie ou adapte código dele.
