# Linha de base do nó (`BASE`)

Cuidados básicos de todo nó exposto à internet: o que o serviço SSH aceita, atualizações de
segurança, relógio, fuso e nome da máquina. Decididos na
[ADR-0020](../adrs/0020-node-baseline.md).

As regras de SSH desta área tratam do que o **serviço** aceita. Quem pode alcançar a porta está
em [SIVN-FW-004](firewall.md#sivn-fw-004), e quais contas existem, na área [`USR`](users.md).

## Regras

### SIVN-BASE-001

O serviço SSH **NÃO DEVE** aceitar autenticação por senha nem autenticação interativa por
teclado.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md), [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: imagens de provedores e o `cloud-init` podem reabilitar a senha por arquivos de
> configuração adicionais; a regra vale para o comportamento efetivo do serviço.

### SIVN-BASE-002

O serviço SSH **NÃO DEVE** aceitar login da conta `root`.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md), [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

### SIVN-BASE-003

O serviço SSH **NÃO DEVE** aceitar login de contas que não estejam previstas na área
[`USR`](users.md), incluindo o usuário padrão do provedor (`ubuntu` e similares).

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md), [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: durante o bootstrap, o usuário padrão do provedor é usado para criar as contas da norma;
> a regra vale a partir do fim do bootstrap.

### SIVN-BASE-004

As atualizações de segurança dos pacotes do Ubuntu **DEVEM** ser instaladas automaticamente.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md) · **Desde:** 0.1.0

> Nota: pacotes de outras origens, como o Docker, ficam de fora: a atualização deles reinicia os
> contêineres e é feita por decisão do operador.

### SIVN-BASE-005

Quando o sistema indicar que um reinício é necessário, o nó **DEVERIA** ser reiniciado em até 7
dias.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md) · **Desde:** 0.1.0

> Nota: não há reinício automático. Reiniciar sozinho um nó db com bancos no ar é pior que o
> risco de alguns dias de espera.

### SIVN-BASE-006

O relógio do nó **DEVE** estar sincronizado por NTP.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md) · **Desde:** 0.1.0

> Nota: os nomes dos backups usam data e hora UTC ([SIVN-BKP-002](backup.md#sivn-bkp-002)), e o
> WireGuard recusa handshakes quando o relógio está muito errado.

### SIVN-BASE-007

O fuso horário do nó **DEVERIA** ser UTC.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md) · **Desde:** 0.1.0

> Nota: com o mesmo fuso em todos os nós, os logs de máquinas diferentes podem ser comparados
> diretamente.

### SIVN-BASE-008

O hostname do nó **DEVE** ser igual ao nome do nó no arquivo de definição.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0020](../adrs/0020-node-baseline.md) · **Desde:** 0.1.0
