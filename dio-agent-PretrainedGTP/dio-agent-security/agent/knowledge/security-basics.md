# Security Basics — Fundamentos de Segurança

## Vulnerabilidade
Fraqueza em software, hardware, configuração, processo ou controle que pode ser explorada e comprometer um ativo.
Exemplos: SQL Injection, XSS, controle de acesso inadequado, credenciais fracas, serviços expostos e software desatualizado.

## Ameaça
Evento, condição ou agente que pode causar dano a um ativo, como ator malicioso, malware, erro humano ou falha operacional.

## Risco
Possibilidade de uma ameaça explorar uma vulnerabilidade e causar consequências. Depende de probabilidade, impacto, exposição, ativos e controles. A expressão `risco = probabilidade × impacto` é apenas uma simplificação didática, não uma fórmula universal.

## Impacto
Consequências potenciais, como exposição de dados, alteração indevida, indisponibilidade, prejuízo financeiro, perda de confiança ou comprometimento de contas.

## Probabilidade
Estimativa de chance de exploração, considerando exposição, facilidade, requisitos de acesso, complexidade, técnicas conhecidas e controles existentes.

## Severidade
Classificação de gravidade (informativa, baixa, média, alta ou crítica). Justifique com evidências e contexto. CVSS pode apoiar a avaliação técnica, mas não substitui a análise de risco organizacional.

## Tríade CIA
- **Confidencialidade:** dados acessíveis somente a entidades autorizadas.
- **Integridade:** dados e sistemas protegidos contra alteração indevida.
- **Disponibilidade:** sistemas e dados acessíveis quando necessários.

## Princípios de segurança
- Privilégio mínimo e segregação de funções.
- Defesa em profundidade e segurança por padrão.
- Atualização e gestão de patches.
- Autenticação robusta e armazenamento seguro de segredos.
- Monitoramento, logs e auditoria.
- Backup testado e recuperação.
- Validação de entrada e codificação de saída conforme contexto.
- Gestão de dependências e configuração segura.

## Mitigação
Reduzir a probabilidade ou o impacto: corrigir código, atualizar componentes, restringir acesso, segmentar rede, desativar serviços desnecessários, monitorar e aplicar controles compensatórios.

## Validação de correções
Combine revisão de código, testes de segurança, testes funcionais, regressão e verificação de configuração. Não considere uma falha corrigida apenas porque o código foi alterado: confirme o comportamento e documente o risco residual.

## Segurança ética
Execute avaliações em sistemas próprios, ambientes isolados ou sistemas com autorização explícita. Mantenha o escopo acordado e evite impacto desnecessário.
