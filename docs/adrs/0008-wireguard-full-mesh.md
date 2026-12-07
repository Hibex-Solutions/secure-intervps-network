# ADR-0008 — WireGuard em malha completa, sem hub

- **Situação:** aceita; item 2 substituído pela [ADR-0022](0022-forwarding-with-docker.md)
- **Data:** 2026-12-06
- **Decisões da visão:** D1 e parte de D21 (seção 8.2 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Os nós precisam de uma rede privada cifrada entre si e com as estações dos operadores, sem
depender da rede privada de nenhum provedor.

O rascunho interno anterior (HBX-INF-001) usava uma topologia com **hub**: os operadores
entravam por uma máquina central, que também guardava os backups, e web e db tinham um túnel
direto. Isso concentrava risco: a queda do hub cortava o acesso dos operadores, e a máquina com
todos os backups era também a porta de entrada.

Também se considerou deixar o operador entrar por **um nó qualquer** e ser roteado para os
demais. No WireGuard isso não funciona bem: uma faixa de `AllowedIPs` só pode pertencer a um
peer por interface. A estação só conseguiria apontar a rede inteira para um nó de entrada, e
cada nó só saberia devolver o tráfego dos operadores por um único peer, sem failover. Todo nó
ainda precisaria de `ip_forward`.

## Decisão

1. **Malha completa**: cada nó **DEVE** ser peer de todos os outros nós, e cada estação de
   operador **DEVE** ser peer de todos os nós.
2. ~~Nenhum nó encaminha tráfego de outro: `ip_forward` **DEVE** ficar desligado.~~
   Substituído pela [ADR-0022](0022-forwarding-with-docker.md): o efeito continua exigido,
   mas o `ip_forward` precisa ficar ligado nos nós com Docker.
3. O `AllowedIPs` de cada peer **DEVE** conter apenas o endereço `/32` dele. Com isso, o
   `AllowedIPs` funciona como **autenticação de origem**: um nó comprometido não consegue se
   passar por outro nó nem por um operador.
4. A interface se chama **`sivn0`**; a porta padrão é **51820/udp**, configurável no
   `sivn-network.toml`.
5. A porta do WireGuard fica aberta à internet em todos os nós, porque as estações dos
   operadores têm IP dinâmico.
6. As configurações do WireGuard são geradas pelo ferramental a partir do arquivo de definição,
   nunca editadas à mão.

## Alternativas consideradas

- **Hub central (rascunho HBX-INF-001)**: ponto único de falha e de ataque.
- **Entrada por um nó qualquer, com roteamento**: inviável com a semântica do `AllowedIPs` e
  transformaria todo nó em roteador.
- **Rede privada do provedor**: prende ao provedor e não cobre as estações dos operadores.
- **Malhas gerenciadas (Tailscale, Netmaker, Nebula)**: resolvem a distribuição de chaves, mas
  acrescentam um serviço de coordenação de terceiros, ou um a mais para operar.

## Consequências

- Se um nó cair, os demais continuam alcançáveis pelos operadores e entre si.
- Regras como "SSH só a partir de operadores" valem de fato, e o movimento lateral fica
  restrito aos fluxos que a norma permite entre papéis
  ([ADR-0011](0011-firewall-and-exposure.md)).
- Acrescentar um nó ou um operador exige `apply` em todos os nós; é barato porque tudo sai do
  arquivo de definição.
- O WireGuard não responde a pacotes não autenticados, então a porta aberta não revela o
  serviço a um scan.
- Usar `sivn0` evita choque com uma `wg0` que a equipe já use.

## Referências

- <https://www.wireguard.com/#cryptokey-routing>
- [ADR-0009](0009-addressing.md) — endereçamento
