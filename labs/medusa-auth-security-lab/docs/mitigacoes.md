# Mitigações

## Ransomware
- **Backups regulares** em mídia offline ou cloud com versionamento; teste a restauração.
- **Controle de privilégios**: usuários com pouca necessidade de escrita não podem alterar arquivos críticos.
- **Software de detecção**: antivírus com heurística para detectar chamadas de `cryptography.Fernet` e escrita em massa.
- **Aplicar patches** ao SO e aplicativos para reduzir vulnerabilidades que permitem execução.
- **Network segmentation**: limitar a propagação lateral.

## Keylogger
- **Antivírus/EDR** com monitoramento de API de `pynput` e de captura de teclado.
- **Política de senhas** e **autenticação multifator** para reduzir ganho de credenciais.
- **Desativar gravação de teclas** em ambientes controlados ou uso de teclados virtuais seguros.
- **Monitoramento de processos**: alertas quando processos inesperados criam arquivos ocultos.
- **Educação do usuário**: nunca instalar softwares de fontes não confiáveis.

## Medidas gerais
- **Firewall** bloqueando tráfego de saída não autorizado (ex.: SMTP para destinos desconhecidos).
- **Sandboxing** de arquivos executáveis antes da execução.
- **Logging centralizado** e monitoramento de integridade de arquivos (ex.: Tripwire).
- **Dispositivos de segurança** (ex.: HIPS) que impedem alterações massivas de arquivos.
