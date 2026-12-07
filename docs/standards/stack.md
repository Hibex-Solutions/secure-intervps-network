# Pilha imposta (`STACK`)

As ferramentas que toda rede SIVN usa. São regras de **contrato**: o ferramental, os guias e os
runbooks contam com estas escolhas, e trocar uma delas é uma mudança da norma, com versão nova.
Os motivos de cada escolha estão nas ADRs citadas em cada regra.

## Regras

### SIVN-STACK-001

Todo nó **DEVE** rodar o Ubuntu Server 26.04 LTS.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0007](../adrs/0007-ubuntu-server-26-04.md) · **Desde:** 0.1.0

> Nota: a troca para a próxima versão LTS será uma versão nova da norma, com runbook de
> migração.

### SIVN-STACK-002

A rede privada entre os nós, e entre as estações e os nós, **DEVE** ser feita com o WireGuard.

- **Tipo:** contrato · **Aplica-se a:** rede · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

> Nota: as regras da malha estão na área [`WG`](wireguard.md).

### SIVN-STACK-003

O firewall de todo nó **DEVE** ser o UFW, ativo.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

> Nota: o que o firewall aceita e recusa está na área [`FW`](firewall.md).

### SIVN-STACK-004

Nos nós web e db, as aplicações e os bancos de dados **DEVEM** rodar em contêineres Docker.

- **Tipo:** contrato · **Aplica-se a:** web, db · **Verificação:** automática
- **Origem:** [ADR-0012](../adrs/0012-docker-and-kamal.md) · **Desde:** 0.1.0

### SIVN-STACK-005

O deploy das aplicações **DEVE** ser feito com o Kamal.

- **Tipo:** contrato · **Aplica-se a:** rede · **Verificação:** manual
- **Origem:** [ADR-0012](../adrs/0012-docker-and-kamal.md) · **Desde:** 0.1.0

> Nota: o SIVN prepara os nós para o Kamal; a configuração do Kamal de cada aplicação continua
> no repositório da aplicação.

### SIVN-STACK-006

A cópia externa dos backups **DEVE** ser feita com o restic.

- **Tipo:** contrato · **Aplica-se a:** backup · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: a exigência da cópia externa está em [SIVN-BKP-010](backup.md#sivn-bkp-010).

### SIVN-STACK-007

A rede **DEVE** ser descrita por um único arquivo de definição, o `sivn-network.toml`. Os peers,
as contas de operadores e as regras de firewall dos nós **DEVEM** corresponder ao que ele
declara.

- **Tipo:** contrato · **Aplica-se a:** rede · **Verificação:** automática
- **Origem:** [ADR-0014](../adrs/0014-python-and-toml.md) · **Desde:** 0.1.0

> Nota: é o princípio "o arquivo é a verdade" da [visão](../product/vision.md#6-princípios): o
> que não está no arquivo não deveria existir nos nós.
