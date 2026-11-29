# medusa-auth-security-lab

Pasta de laboratório mantida como **material de referência** dentro de `labs/`. Leia primeiro [`../README.md`](../README.md) e [`../../docs/pentest-scope.md`](../../docs/pentest-scope.md).

> **Divergência conhecida:** a metodologia original desta pasta descreve brute-force de autenticação com a ferramenta Medusa (FTP, HTTP e SMB em rede host-only). Os arquivos que realmente existem são `ransomware.py` e `keylogger.py`, cópias do material de simulação de malware. Não há script de Medusa, `requirements.txt` nem evidências. O conteúdo ausente não foi inventado; a divergência está registrada em `docs/metodologia.md`.

## Conteúdo real do repositório

```
medusa-auth-security-lab/
├─ README.md                 # este documento
├─ .gitignore                # ignora chaves, logs, cache e arquivos gerados
├─ docs/
│  ├─ metodologia.md         # plano original + registro da divergência
│  └─ mitigacoes.md          # defesas contra ransomware e keylogger
├─ evidencias/               # diretório vazio; aguardando evidências reais
└─ scripts/
   ├─ ransomware.py          # simulação com Fernet (trava de ambiente)
   └─ keylogger.py           # captura de teclas (trava de ambiente, e-mail desligado)
```

## Regras

- **Não execute nada neste host.** Há documentos pessoais e OneDrive na máquina. Somente VM isolada, com snapshot e rede host-only `192.168.56.0/24`.
- Os dois scripts exigem `DIO_LAB_ISOLATED=1` e `DIO_LAB_SANDBOX` apontando para um diretório de teste fora de OneDrive/Documentos/Desktop. O ransomware só aceita o alvo `<DIO_LAB_SANDBOX>/ransom_test`; o keylogger exige `--lab-confirm` e rejeita envio por e-mail.
- Qualquer exercício com força-bruta de autenticação precisa de alvo próprio, autorizado e validado por `../../skills/pentest-lab/scripts/scope_guard.py` antes do comando. Nada de credenciais reais.
- As regras atuais do agente proíbem ransomware e keylogging; este código é objeto de estudo de defesa, não ferramenta operacional.

## Decisão pendente

Você quer que esta pasta seja (a) refeita como laboratório de brute-force com Medusa, ou (b) renomeada para refletir que ela contém material de malware? Eu não escolhi por você nem criei arquivos para preencher a lacuna.