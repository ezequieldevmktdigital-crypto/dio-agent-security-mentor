# Laboratórios de estudo — material de referência

Aqui ficam experimentos didáticos de segurança mantidos como **material de estudo e defesa**, não como ferramentas prontas para uso. Eles foram trazidos de `Documentos` para dentro do repositório para ficarem sob o mesmo processo do GuardIA.

## Regras obrigatórias

1. **Nunca execute nada daqui neste host Windows.** Há documentos pessoais e sincronização com OneDrive na mesma máquina. As ferramentas ofensivas ficam somente dentro de VM isolada, em rede host-only/internal `xxx.xxx.xx.0/xx`, com snapshot antes e depois do exercício.
2. Antes de qualquer exercício, leia [`../docs/pentest-scope.md`](../docs/pentest-scope.md) e valide o alvo com `../skills/pentest-lab/scripts/scope_guard.py`. Ele falha fechado: negou, pare.
3. As regras atuais do agente **proíbem ransomware e keylogging fora de simulation controlada** — inclusive dentro do laboratório. O código presente aqui serve para entender o mecanismo e escrever as mitigações; executá-lo é decisão sua, em VM sua, sem dados reais.
4. Os scripts têm trava de ambiente: só rodam se `DIO_LAB_ISOLATED=1` e `DIO_LAB_SANDBOX` apontarem para um diretório de teste que não esteja em OneDrive, Documentos ou Desktop. Nenhuma chave, log ou evidência real deve ser guardada aqui.
5. Não instale `pynput`, `cryptography` ou outras dependências neste host. Instale dentro da VM, se e quando você decidir fazer o exercício.

## O que está aqui

| Pasta | Conteúdo real | Situação |
|-------|---------------|----------|
| `malware-auth-security-lab/` | `ransomware.py`, `docs/metodologia.md`, `docs/mitigacoes.md` | Documentação ajustada ao conteúdo existente. Faltam `keylogger.py`, `requirements.txt` e imagens de evidência. |
| `medusa-auth-security-lab/` | `ransomware.py`, `keylogger.py`, `docs/metodologia.md`, `docs/mitigacoes.md` | A metodologia original descreve brute-force com a ferramenta Medusa, mas os scripts presentes são uma cópia dos scripts de malware. Divergência registrada, conteúdo não inventado. |

## Pendências conhecidas

- Criar `scripts/requirements.txt` com as versões testadas **dentro da VM**, se os exercícios forem realizados.
- Produzir evidências reais (com data, alvo autorizado, comando e resultado) em `evidencias/`, substituindo a lista de arquivos que só existia no README.
- Decidir se a pasta `medusa-auth-security-lab` será renomeada/refeita para brute-force ou separada do material de malware.
- Nada disso deve ser feito automaticamente pelo agente: cada passo precisa da sua autorização e de um ambiente isolado.
