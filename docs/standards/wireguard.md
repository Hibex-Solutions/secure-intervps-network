# Malha WireGuard (`WG`)

Todos os nós e todas as estações formam uma **malha completa**, sem hub: cada nó é peer de todos
os outros nós e de todas as estações. Nenhum nó encaminha tráfego de outro, e o endereço de cada
peer serve como autenticação de origem ([ADR-0008](../adrs/0008-wireguard-full-mesh.md)).

## Regras

### SIVN-WG-001

A interface WireGuard da rede **DEVE** se chamar `sivn0`.

- **Tipo:** contrato · **Aplica-se a:** todos os nós, estação · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

### SIVN-WG-002

Todo nó **DEVE** receber o WireGuard na porta UDP declarada no arquivo de definição (padrão
51820).

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

> Nota: a porta fica aberta à internet em todos os nós porque as estações têm IP dinâmico; o
> WireGuard não responde a pacotes não autenticados.

### SIVN-WG-003

Todo nó **DEVE** ter como peer cada um dos outros nós.

- **Tipo:** contrato · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

### SIVN-WG-004

Cada estação declarada e cada nó **DEVEM** ser peers um do outro.

- **Tipo:** contrato · **Aplica-se a:** todos os nós, estação · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

### SIVN-WG-005

Um nó **NÃO DEVE** ter peers que não estejam declarados no arquivo de definição.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

> Nota: ao remover um nó ou uma estação do arquivo, o peer correspondente sai de todos os nós.

### SIVN-WG-006

Um nó **NÃO DEVE** aceitar, de um peer, pacotes com endereço de origem diferente do endereço
desse peer.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

> Nota: é o que faz do endereço uma autenticação de origem: um nó comprometido não consegue se
> passar por outro nó nem por uma estação. No WireGuard, isso resulta de cada peer ter só o
> próprio endereço `/32` em `AllowedIPs`.

### SIVN-WG-007

Um nó **NÃO DEVE** encaminhar o tráfego recebido pela `sivn0` para outros peers nem para fora do
nó.

- **Tipo:** resultado · **Aplica-se a:** todos os nós · **Verificação:** automática
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md), [ADR-0022](../adrs/0022-forwarding-with-docker.md) · **Desde:** 0.1.0

> Nota: nenhum nó é roteador da malha. O tráfego que chega pela `sivn0` para um contêiner do
> próprio nó, como uma porta de banco publicada, não é encaminhamento para fora do nó.

### SIVN-WG-008

A chave privada do WireGuard de um nó ou de uma estação **DEVE** ser gerada na própria máquina e
**NÃO DEVE** sair dela.

- **Tipo:** resultado · **Aplica-se a:** todos os nós, estação · **Verificação:** manual
- **Origem:** [ADR-0008](../adrs/0008-wireguard-full-mesh.md), [ADR-0014](../adrs/0014-python-and-toml.md) · **Desde:** 0.1.0

### SIVN-WG-009

O arquivo de definição **NÃO DEVE** conter chaves privadas.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** manual
- **Origem:** [ADR-0014](../adrs/0014-python-and-toml.md), [ADR-0008](../adrs/0008-wireguard-full-mesh.md) · **Desde:** 0.1.0

> Nota: chaves públicas não são segredo e ficam no arquivo.
