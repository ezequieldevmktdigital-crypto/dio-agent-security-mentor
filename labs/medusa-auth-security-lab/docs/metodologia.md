## Metodologia — plano original e situação atual

> Plano original, documentado como **intenção**, não implementado nesta pasta.

1. **Configuração da rede host‑only**
   - Criação da interface `vboxnet0` no VirtualBox.
   - Atribuição de IPs estáticos às VMs (Kali = 192.168.56.101, Metasploitable/DVWA = 192.168.56.102).
2. **Instalação do Medusa** na VM Kali via `apt install medusa`.
3. **Descoberta dos serviços** vulneráveis usando `nmap`.
4. **Execução dos ataques**:
   - FTP – brute‑force com módulo `ftp`.
   - DVWA – força‑bruta no formulário de login usando módulo `http` (POST).
   - SMB – password‑spraying com módulo `smb`.
5. **Coleta de evidências**:
   - Logs gerados por Medusa (`*_log.txt`).
   - Screenshots das telas de sucesso/erro (`topologia.png`, `nmap-ftp.png`, `nmap-smb.png`).
   - Relatório consolidado (`README.md`).
6. **Documentação**:
   - Organização dos artefatos em um repositório GitHub seguindo a estrutura proposta.

Nenhum exercício foi executado nesta pasta: o plano acima descreve a intenção original, não um histórico de atividade.

### Situação real encontrada

Os arquivos presentes em `scripts/` são `ransomware.py` e `keylogger.py`, idênticos em conteúdo aos do laboratório de malware. **Não existe** script de Medusa, `requirements.txt`, logs ou imagens em `evidencias/`. O plano acima não foi executado e não deve ser executado sem a criação prévia do material correspondente.

### Como seguir sem inventar histórico

- Mantenha o plano original como intenção documentada, explicitamente marcado como **não implementado**.
- Decida se esta pasta vira laboratório de brute-force (criando o material que falta) ou se é renomeada para refletir o conteúdo de malware.
- Em qualquer dos dois casos: VM isolada, snapshot, validação de escopo antes de cada comando, credenciais fictícias e relatório ligando cada achado à sua correção.
- Nenhum passo deve ser executado neste host Windows, que contém documentos pessoais e OneDrive.
