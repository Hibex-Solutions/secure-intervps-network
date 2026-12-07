# Usuários (`USR`)

As contas que existem nos nós e para que serve cada uma
([ADR-0013](../adrs/0013-users-and-access.md)):

| Conta | Onde | Função |
|---|---|---|
| `admin-user` | todos os nós | Emergência e bootstrap |
| `admin-<nome>` | todos os nós | Uma por pessoa operadora |
| `deploy-user` | nós web e db | Deploy com o Kamal |
| `backup-user` | nós db | Leitura dos backups pelo nó backup |

O que o serviço SSH aceita está na área [`BASE`](base.md), e de onde cada conta pode se conectar,
em [SIVN-FW-004](firewall.md#sivn-fw-004).

> **Pertencer ao grupo `docker` equivale a ter root.** Separar o `deploy-user` dos
> administradores é uma separação de responsabilidade, não uma barreira de segurança.

## Regras

### SIVN-USR-001

Todo nó **DEVE** ter a conta `admin-user`, com sudo.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: é a conta de emergência e de bootstrap, para quando as contas pessoais não funcionarem.

### SIVN-USR-002

A chave SSH do `admin-user` **DEVERIA** ficar no cofre da equipe e **NÃO DEVERIA** ser usada no
dia a dia.

- **Tipo:** resultado · **Aplica-se a:** rede · **Verificação:** manual
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

### SIVN-USR-003

Cada pessoa operadora **DEVE** ter, em todos os nós, a sua própria conta `admin-<nome>`, com
sudo. Uma conta de administração **NÃO DEVE** ser compartilhada entre pessoas.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: contas individuais permitem saber quem fez o quê e remover o acesso de uma pessoa sem
> afetar as demais.

### SIVN-USR-004

Quando uma pessoa operadora deixa de constar no arquivo de definição, a conta dela **DEVE** ser
removida de todos os nós.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: o peer da estação dela sai junto, por [SIVN-WG-005](wireguard.md#sivn-wg-005).

### SIVN-USR-005

Os nós web e db **DEVEM** ter a conta `deploy-user`, membro do grupo `docker` e sem sudo. Os nós
backup **NÃO DEVEM** ter essa conta.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md), [ADR-0012](../adrs/0012-docker-and-kamal.md) · **Desde:** 0.1.0

### SIVN-USR-006

O grupo `docker` **NÃO DEVE** ter outros membros além do `deploy-user`.

- **Tipo:** resultado · **Aplica-se a:** web, db · **Verificação:** automática
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: as pessoas operadoras já têm sudo e não precisam do grupo; cada membro a mais é mais uma
> conta com acesso equivalente a root.

### SIVN-USR-007

Os nós db **DEVEM** ter a conta `backup-user`, sem shell interativo e com acesso somente de
leitura a `/backups`.

- **Tipo:** contrato · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md), [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: de onde o `backup-user` pode se conectar está em [SIVN-FW-004](firewall.md#sivn-fw-004).

### SIVN-USR-008

A chave privada SSH de uma pessoa operadora **NÃO DEVE** sair da estação dela.

- **Tipo:** resultado · **Aplica-se a:** estação · **Verificação:** manual
- **Origem:** [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0
