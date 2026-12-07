# Exposição e firewall (`FW`)

O que cada nó aceita, da internet e pela VPN. Fora o que esta área permite, tudo é recusado
([ADR-0011](../adrs/0011-firewall-and-exposure.md)).

| Papel | Aberto à internet | Aberto só pela VPN |
|---|---|---|
| web | 80/tcp, 443/tcp, porta do WireGuard | SSH a partir das estações |
| db | porta do WireGuard | SSH a partir das estações; SSH do `backup-user` a partir dos nós backup; portas de banco a partir dos papéis declarados |
| backup | porta do WireGuard | SSH a partir das estações |

As regras descrevem o efeito, não o mecanismo. Por exemplo, o Docker publica portas de
contêineres por fora das regras de entrada do UFW. Por isso a norma exige o efeito
([SIVN-FW-005](#sivn-fw-005)), e não apenas uma configuração do UFW.

## Regras

### SIVN-FW-001

Todo nó **DEVE** recusar por padrão o tráfego de entrada e o tráfego roteado que não seja
permitido por uma regra desta área. O tráfego de saída é permitido.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

### SIVN-FW-002

Da internet, um nó web **DEVE** aceitar somente 80/tcp, 443/tcp e a porta do WireGuard.

- **Tipo:** resultado · **Aplica-se a:** web · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

### SIVN-FW-003

Da internet, os nós db e backup **DEVEM** aceitar somente a porta do WireGuard.

- **Tipo:** resultado · **Aplica-se a:** db, backup · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

### SIVN-FW-004

O SSH de um nó **DEVE** aceitar conexões somente pela `sivn0` e somente a partir de endereços de
estações. Exceção: num nó db, o `backup-user` **DEVE** aceitar conexões somente a partir dos nós
backup.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md), [ADR-0013](../adrs/0013-users-and-access.md) · **Desde:** 0.1.0

> Nota: o SSH público é fechado no fim do bootstrap, depois de o acesso pela VPN ser testado.

### SIVN-FW-005

Uma porta publicada por contêiner num nó web **NÃO DEVE** ser alcançável a partir da internet,
exceto 80/tcp e 443/tcp.

- **Tipo:** resultado · **Aplica-se a:** web · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

> Nota: o Docker publica portas por fora das regras de entrada do UFW; uma regra só do UFW não
> cumpre esta exigência.

### SIVN-FW-006

Cada porta de banco **DEVE** ser declarada por serviço no arquivo de definição, com nome, porta,
protocolo e papéis de origem.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

### SIVN-FW-007

Uma porta de banco **DEVE** aceitar conexões somente pela `sivn0` e somente de nós dos papéis
declarados para ela.

- **Tipo:** resultado · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md), [ADR-0012](../adrs/0012-docker-and-kamal.md) · **Desde:** 0.1.0

> Nota: vale também para portas publicadas por contêineres, que o Docker expõe por fora das
> regras de entrada do UFW.

### SIVN-FW-008

Uma estação **NÃO DEVE** alcançar uma porta de banco diretamente, a menos que o serviço declare
essa abertura de forma explícita.

- **Tipo:** resultado · **Aplica-se a:** db · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

> Nota: o caminho padrão para uma pessoa acessar um banco é um túnel SSH (`ssh -L`).

### SIVN-FW-009

Pela `sivn0`, um nó **NÃO DEVE** aceitar conexões além das permitidas por
[SIVN-FW-004](#sivn-fw-004), [SIVN-FW-007](#sivn-fw-007) e [SIVN-FW-008](#sivn-fw-008).

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

> Nota: dentro da VPN só passam os fluxos que a norma prevê entre papéis; isso limita o
> movimento lateral a partir de um nó comprometido.

### SIVN-FW-010

As regras desta área **DEVEM** continuar valendo depois de reiniciar o nó ou o Docker.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

### SIVN-FW-011

Quando o provedor oferecer firewall próprio, ele **DEVERIA** espelhar
[SIVN-FW-002](#sivn-fw-002) e [SIVN-FW-003](#sivn-fw-003).

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** manual
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

> Nota: o firewall do provedor é uma camada extra; a norma não depende dele.
