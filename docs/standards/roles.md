# Papéis (`ROLE`)

Todo nó tem um papel, e o papel decide o que ele roda e o que ele expõe:

| Papel | O que faz |
|---|---|
| `web` | Roda as aplicações, via Kamal, e é o único que atende o público, em 80/443 |
| `db` | Roda os bancos de dados e gera os backups locais de cada banco |
| `backup` | Busca os backups dos nós db, aplica a retenção e faz a cópia externa |

Separar a aplicação exposta, os dados e os backups em máquinas diferentes é o argumento central
de segurança do padrão ([ADR-0010](../adrs/0010-one-role-per-node.md)).

## Regras

### SIVN-ROLE-001

Cada nó **DEVE** ter exatamente um papel: `web`, `db` ou `backup`.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0010](../adrs/0010-one-role-per-node.md) · **Desde:** 0.1.0

### SIVN-ROLE-002

A rede **DEVE** ter pelo menos um nó de cada papel. **PODE** haver mais de um nó do mesmo papel.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0010](../adrs/0010-one-role-per-node.md) · **Desde:** 0.1.0

> Nota: por isso, a menor rede conforme tem 3 VPS.

### SIVN-ROLE-003

Os bancos de dados das aplicações **DEVEM** rodar em nós `db`. Um nó `web` **NÃO DEVE** rodar
bancos de dados.

- **Tipo:** resultado · **Aplica-se a:** web · **Verificação:** automática
- **Origem:** [ADR-0010](../adrs/0010-one-role-per-node.md) · **Desde:** 0.1.0

> Nota: isso inclui bancos usados como cache ou fila, como o Redis: um nó web comprometido não
> pode ter dados ao alcance na mesma máquina.

### SIVN-ROLE-004

Um nó `backup` **NÃO DEVE** rodar aplicações nem bancos de dados.

- **Tipo:** resultado · **Aplica-se a:** backup · **Verificação:** automática
- **Origem:** [ADR-0010](../adrs/0010-one-role-per-node.md), [ADR-0017](../adrs/0017-backup.md) · **Desde:** 0.1.0
