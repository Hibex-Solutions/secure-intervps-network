# Backup e restauração (`BKP`)

Cada aplicação gera os backups dos seus bancos no nó db. O nó backup busca esses arquivos,
aplica a retenção e faz a cópia externa. A rotina de backup é da aplicação; o formato, o
caminho, a retenção e a verificação são da norma ([ADR-0017](../adrs/0017-backup.md)).

```
 [nó db]      /backups/{app}/{banco}/{daily,weekly,monthly,yearly}/
              a aplicação escreve .partial -> renomeia -> .sha256
                 ^
                 | pull pela VPN, somente leitura (backup-user)
                 |
 [nó backup]  verifica integridade e atraso, aplica a retenção
                 |
                 v
 [cópia externa]  restic, fora das VPS, de preferência só-acréscimo
```

> **Backup só conta depois de restaurado.** Um backup que nunca foi restaurado em teste não é
> considerado backup pela norma ([SIVN-BKP-014](#sivn-bkp-014)).

## Regras

### SIVN-BKP-001

Os backups **DEVEM** ficar em `/backups/{app}/{banco}/{nível}/`, em que `{nível}` é `daily`,
`weekly`, `monthly` ou `yearly`.

- **Tipo:** contrato · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

### SIVN-BKP-002

O nome de cada arquivo de backup **DEVE** começar pelo nome do banco, seguido de hífen e da data
e hora UTC em que o backup começou, no formato `AAAAMMDDTHHMMSSZ`. A extensão é livre.

- **Tipo:** contrato · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: exemplo: `orders-20261207T031500Z.dump.gz`.

### SIVN-BKP-003

Um arquivo de backup **DEVE** ser escrito com o sufixo `.partial` e renomeado para o nome final
só depois de completo. Depois de renomeado, **NÃO DEVE** ser alterado.

- **Tipo:** contrato · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: assim o nó backup nunca busca um arquivo pela metade.

### SIVN-BKP-004

Cada arquivo de backup **DEVE** ter ao lado um arquivo com o mesmo nome acrescido de `.sha256`,
contendo o hash SHA-256 dele.

- **Tipo:** contrato · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

### SIVN-BKP-005

O `backup-user` **DEVE** conseguir ler os arquivos de backup e **NÃO DEVE** conseguir alterá-los
nem apagá-los.

- **Tipo:** resultado · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md), [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

### SIVN-BKP-006

Cada banco **DEVE** seguir um de dois perfis: **A**, snapshot completo e autossuficiente; ou
**B**, cadeia incremental com logs contínuos.

- **Tipo:** contrato · **Aplica-se a:** db · **Verificação:** manual
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: o perfil A é mais simples e aceita perder até um dia de dados; o perfil B serve a bancos
> grandes ou a quem só aceita perder minutos. Os guias trazem exemplos por tecnologia.

### SIVN-BKP-007

Os backups **DEVEM** ser levados ao nó backup por iniciativa dele (pull). Os nós db **NÃO
DEVEM** conseguir escrever no nó backup.

- **Tipo:** resultado · **Aplica-se a:** db, backup · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: um nó db comprometido não consegue apagar nem corromper as cópias centralizadas.

### SIVN-BKP-008

A retenção de cada nível **DEVE** ser a declarada no arquivo de definição. Quando não declarada,
**DEVE** ser de 7 diários, 5 semanais, 12 mensais e 5 anuais.

- **Tipo:** contrato · **Aplica-se a:** db, backup · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

### SIVN-BKP-009

Em cada nível, o nó backup **DEVE** reter pelo menos tantos backups quanto os nós db.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: se o nó backup retivesse menos, o pull traria de volta os arquivos que a retenção dele
> apagou.

### SIVN-BKP-010

**DEVE** existir uma cópia externa dos backups, fora das VPS da rede.

- **Tipo:** resultado · **Aplica-se a:** rede · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: com os arquivos no nó db e no nó backup, são três cópias, uma delas fora das VPS (regra
> 3-2-1). O destino é escolha de quem adota.

### SIVN-BKP-011

O destino da cópia externa **DEVERIA** aceitar só acréscimos, sem permitir que o nó backup
apague ou altere o que já foi enviado.

- **Tipo:** resultado · **Aplica-se a:** rede · **Verificação:** manual
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: exemplos: rest-server com `--append-only` ou bucket com object lock. Assim, um nó backup
> comprometido não consegue apagar a cópia externa.

### SIVN-BKP-012

O nó backup **DEVE** verificar, para cada banco, a integridade dos arquivos pelo `.sha256` e o
atraso do backup mais recente, e registrar o resultado em log.

- **Tipo:** resultado · **Aplica-se a:** backup · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: alertas ativos de falha ficam fora da v1; a verificação registra em log.

### SIVN-BKP-013

A integridade da cópia externa **DEVE** ser verificada pelo menos uma vez por semana.

- **Tipo:** resultado · **Aplica-se a:** backup · **Verificação:** automática
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: com o restic, a verificação é o `restic check`.

### SIVN-BKP-014

A restauração de cada banco **DEVE** ser testada pelo menos a cada 3 meses, numa instância
descartável, com registro de data, duração e responsável.

- **Tipo:** resultado · **Aplica-se a:** rede · **Verificação:** manual
- **Origem:** [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0

> Nota: o procedimento está no runbook de restauração.
