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
- Hermes Agent
- DIO Agent
- Ollama
- OWASP
- MITRE ATT&CK

---

# Instalação e execução do Hermes Agent

Este tutorial apresenta a instalação do Hermes Agent no Kali Linux ou Ubuntu, sua configuração inicial e integração com o projeto DIO Agent — Security Mentor.

## 1. Preparar o ambiente

Atualize os pacotes do sistema:

```bash
sudo apt update
sudo apt upgrade -y
```

Instale as dependências necessárias:

```bash
sudo apt install -y git curl python3 python3-pip python3-venv
```

Verifique as instalações:

```bash
git --version
python3 --version
curl --version
```

## 2. Instalar o Hermes Agent

O Hermes Agent será utilizado como ambiente de execução do agente inteligente.

Execute o instalador oficial:

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

Após a instalação, atualize o terminal:

```bash
source ~/.bashrc
```

Se utilizar Zsh:

```bash
source ~/.zshrc
```

Verifique se o comando está disponível:

```bash
hermes --version
```

Caso o terminal não encontre o comando, abra uma nova sessão e confira se o diretório de instalação está no PATH.

Documentação oficial:

https://hermes-agent.nousresearch.com/docs/getting-started/quickstart

## 3. Inicializar o Hermes Agent

Execute:

```bash
hermes setup
```

O assistente de configuração apresentará opções para escolher como o Hermes utilizará um modelo de inteligência artificial.

Entre as possibilidades estão:

- Provedor Nous Portal.
- Provedores com API própria.
- Modelos locais.
- Endpoints personalizados compatíveis com a API OpenAI.

Para configurar o provedor e o modelo:

```bash
hermes model
```

Siga as instruções apresentadas na tela.

**Importante:** a instalação do Hermes não significa que você já possui acesso a um modelo de IA. É necessário configurar um provedor funcional.

## 4. Configurar um modelo de inteligência artificial local com Ollama

Para executar modelos localmente e evitar cobranças por chamadas de API, podemos utilizar o Ollama.

Instale:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verifique a instalação:

```bash
ollama --version
```

Verifique o serviço:

```bash
sudo systemctl status ollama
```

Se necessário, inicie:

```bash
sudo systemctl start ollama
```

Configure o modelo que será utilizado:

```bash
ollama pull NOME_DO_MODELO
```

Substitua `NOME_DO_MODELO` por um modelo compatível com seu hardware e com a janela de contexto exigida pelo Hermes.

Consulte os modelos disponíveis:

https://ollama.com/library

Confira os modelos instalados:

```bash
ollama list
```

Teste o modelo:

```bash
ollama run NOME_DO_MODELO
```

Digite uma pergunta para verificar se o modelo está respondendo.

Para sair:

```text
/bye
```

### 4.1. Configurar o contexto do Ollama

O Hermes Agent exige uma janela de contexto de pelo menos 64.000 tokens para o funcionamento completo de seus fluxos com ferramentas.

Uma configuração possível do servidor Ollama é:

```bash
OLLAMA_CONTEXT_LENGTH=65536 ollama serve
```

Se o serviço estiver sendo administrado pelo systemd, configure a variável no serviço em vez de iniciar uma segunda instância:

```bash
sudo systemctl edit ollama.service
```

Adicione:

```ini
[Service]
Environment="OLLAMA_CONTEXT_LENGTH=65536"
```

Salve e execute:

```bash
sudo systemctl daemon-reload
sudo systemctl restart ollama
```

Verifique a configuração:

```bash
ollama ps
```

Observe a coluna de contexto.

**Atenção:** 64K de contexto pode consumir bastante RAM ou VRAM. O computador precisa ter recursos suficientes para carregar o modelo e manter esse contexto. A configuração da variável, isoladamente, não garante que o hardware suporte a operação.

## 5. Conectar o Hermes ao Ollama

Com o Ollama funcionando, abra outra janela do terminal e execute:

```bash
hermes model
```

Selecione a opção:

```text
Custom endpoint (self-hosted / VLLM / etc.)
```

Configure os seguintes parâmetros:

| Parâmetro | Valor |
|---|---|
| Endpoint | http://localhost:11434/v1 |
| API Key | Deixar vazio |
| Model | Nome exato do modelo instalado no Ollama |
| Provider | Custom |

O endpoint local do Ollama utiliza uma API compatível com OpenAI.

Depois de salvar a configuração, inicie o Hermes:

```bash
hermes
```

Faça um teste:

```text
Olá! Estou executando um modelo local através do Ollama.
Confirme se você consegue responder normalmente.
```

Se houver resposta, a conexão básica está funcionando.

## 6. Baixar o DIO Agent

Crie uma pasta para os projetos:

```bash
mkdir -p ~/projetos
cd ~/projetos
```

Clone o repositório oficial:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

Entre no diretório:

```bash
cd dio-agent
```

Consulte a estrutura:

```bash
ls -la
```

Leia as instruções do repositório original antes de realizar alterações.

Repositório:

https://github.com/digitalinnovationone/dio-agent

## 7. Preparar o projeto Security Mentor

A especialização deve ficar dentro da estrutura do DIO Agent, preservando seus arquivos originais e acrescentando os arquivos de segurança.

Se estiver trabalhando em uma cópia própria do repositório, crie ou adapte a estrutura:

```text
dio-agent/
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
└── examples/
    └── sql-injection-lab/
        ├── app.py
        └── app-secure.py
```

Copie os arquivos desenvolvidos neste projeto para os respectivos diretórios.

Não substitua arquivos originais do DIO Agent sem antes verificar seu conteúdo e preservar as configurações existentes.

## 8. Executar o Hermes dentro do projeto

Este passo é especialmente importante.

O Hermes deve ser executado com o terminal posicionado na pasta do projeto, para que possa trabalhar com os arquivos e instruções disponíveis no repositório.

Exemplo:

```bash
cd ~/projetos/dio-agent
```

Confira o diretório:

```bash
pwd
```

Confira os arquivos:

```bash
ls -la
```

Inicie o Hermes:

```bash
hermes
```

Ou utilize a interface TUI:

```bash
hermes --tui
```

O terminal deverá apresentar a interface de conversação do agente.

## 9. Testar a especialização em segurança

Com o Hermes aberto dentro da pasta do projeto, envie:

```text
Atue como um mentor de cibersegurança especializado em AppSec.

Analise a estrutura atual do projeto e identifique os arquivos relacionados à sua especialização.

Utilize a skill vulnerability-analysis quando apropriado.

Explique como você conduz uma análise de vulnerabilidades.

Antes de sugerir comandos ou alterações, pergunte sobre o contexto do ambiente, os ativos envolvidos e a autorização para os testes.
```

Verifique se o agente:

- Reconhece a especialização.
- Consulta as instruções da persona.
- Utiliza a skill de análise de vulnerabilidades.
- Considera os fundamentos de segurança.
- Faz perguntas antes de sugerir ações.
- Avalia impacto, probabilidade e severidade.

A leitura dos arquivos e a ativação das skills dependem das convenções e configurações do DIO Agent e do Hermes. Verifique o comportamento real, sem presumir que todos os arquivos serão carregados automaticamente.

## 10. Testar a análise de SQL Injection

Execute o laboratório vulnerável:

```bash
python3 examples/sql-injection-lab/app.py
```

Solicite ao agente:

```text
Analise o arquivo examples/sql-injection-lab/app.py.

Identifique possíveis vulnerabilidades de SQL Injection.

Explique a causa raiz, as evidências, o impacto, a probabilidade e a severidade.

Recomende uma correção segura.

Não altere o arquivo antes de apresentar a análise.
```

Depois, execute a versão corrigida:

```bash
python3 examples/sql-injection-lab/app-secure.py
```

Solicite uma nova análise:

```text
Agora analise o arquivo app-secure.py.

Verifique se a consulta parametrizada foi implementada corretamente.

Compare as duas versões e explique se a causa raiz da vulnerabilidade foi mitigada.

Indique quais testes adicionais seriam necessários para validar a correção.
```

## 11. Comandos úteis do Hermes Agent

| Comando | Finalidade |
|---|---|
| `hermes` | Iniciar o agente |
| `hermes --tui` | Abrir a interface TUI |
| `hermes setup` | Configurar o agente |
| `hermes model` | Configurar ou trocar o provedor e modelo |
| `hermes --continue` | Retomar a sessão anterior |
| `/model` | Trocar de modelo durante uma sessão, entre os já configurados |
| `/quit` | Encerrar a sessão |

Observação: comandos iniciados por `/` são utilizados dentro da sessão do Hermes. Os demais são executados no terminal Linux.

## 12. Solução de problemas

### Erro: command not found

Verifique:

```bash
command -v hermes
```

Atualize o ambiente:

```bash
source ~/.bashrc
```

### Erro HTTP 404 ou modelo indisponível

Execute:

```bash
hermes model
```

Verifique se o provedor e o nome do modelo estão corretos.

### Erro de créditos insuficientes

Se o provedor configurado for Nous Portal, confira a situação da conta.

Para evitar depender desse provedor, configure um endpoint local do Ollama.

### Erro de conexão com Ollama

Verifique:

```bash
sudo systemctl status ollama
```

Teste a API local:

```bash
curl http://localhost:11434/api/tags
```

Se o serviço estiver parado:

```bash
sudo systemctl start ollama
```

### Modelo local sem memória suficiente

Verifique:

```bash
free -h
```

Confira também:

```bash
ollama ps
```

Utilize um modelo compatível com a memória disponível e não reduza o contexto abaixo do mínimo exigido pelo Hermes.

---

# Especialização em Cibersegurança

## Vulnerabilidade estudada

SQL Injection em consulta de autenticação, causada pela concatenação de entradas do usuário na instrução SQL.

## Mitigação

Utilização de consultas parametrizadas para separar os valores de entrada da estrutura SQL.

## Metodologia

1. Contextualização.
2. Identificação.
3. Análise técnica.
4. Avaliação de impacto.
5. Avaliação de probabilidade.
6. Classificação de severidade.
7. Mitigação.
8. Validação.
9. Registro de evidências.

## Melhoria implementada

Padronização das análises com classificação de impacto, probabilidade, severidade, evidência, confiança e status da vulnerabilidade.

## Estrutura do projeto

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
    ├── vulnerability-analysis.png
    ├── remediation.png
    └── context-questions.png
```

## Como executar os exemplos

Os exemplos são destinados a um ambiente local de laboratório.

Versão vulnerável:

```bash
python3 examples/sql-injection-lab/app.py
```

Versão corrigida:

```bash
python3 examples/sql-injection-lab/app-secure.py
```

## Evidências

Adicione capturas reais demonstrando:

- Análise de vulnerabilidade pelo Hermes.
- Identificação da SQL Injection.
- Comparação entre código vulnerável e corrigido.
- Perguntas de contextualização realizadas pelo agente.
- Validação da mitigação.

## Segurança

Este projeto possui finalidade educacional. Os testes devem ser executados em sistemas próprios, ambientes isolados ou sistemas com autorização explícita.

## Autor

Projeto desenvolvido para fins de estudo e portfólio em cibersegurança e AppSec.
