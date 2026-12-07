# ADR-0022 — Encaminhamento de pacotes nos nós com Docker

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** D1 (seção 8.2 de [`docs/product/vision.md`](../product/vision.md))
- **Substitui:** o item 2 da [ADR-0008](0008-wireguard-full-mesh.md)

## Contexto

A [ADR-0008](0008-wireguard-full-mesh.md) decidiu que nenhum nó encaminha tráfego de outro e
expressou isso como "`ip_forward` **DEVE** ficar desligado". A intenção era impedir que um nó
virasse roteador da malha, o que desfaria a autenticação de origem e abriria caminho de um peer
para outro.

O mecanismo escolhido é incompatível com o Docker ([ADR-0012](0012-docker-and-kamal.md)). O
Docker liga o encaminhamento de pacotes do kernel, porque é assim que o tráfego chega aos
contêineres e sai deles. Uma porta de banco publicada num nó db só recebe uma conexão vinda pela
`sivn0` se o kernel puder encaminhá-la para a rede do contêiner. Com o `ip_forward` desligado,
nem os bancos nem o proxy do Kamal funcionam.

## Decisão

1. O item 2 da ADR-0008 é substituído por este: **um nó NÃO DEVE encaminhar o tráfego recebido
   pela `sivn0` para outros peers nem para fora do nó** (internet ou rede do provedor).
2. O tráfego que chega pela `sivn0` com destino a um contêiner do próprio nó, como uma porta de
   banco publicada, não é encaminhamento para fora do nó e é permitido pelas regras de firewall.
3. O `ip_forward` do kernel **PODE** ficar ligado, como o Docker exige. A regra vale pelo efeito,
   na forma da [SIVN-WG-007](../standards/wireguard.md#sivn-wg-007)
   ([ADR-0021](0021-standard-format.md)).
4. Os demais itens da ADR-0008 continuam valendo.

## Alternativas consideradas

- **Manter o `ip_forward` desligado e não usar Docker nos nós db**: contraria a
  [ADR-0012](0012-docker-and-kamal.md) e impede bancos como acessórios do Kamal.
- **Manter o `ip_forward` desligado só nos nós backup**: possível, porque o nó backup não roda
  contêineres de aplicação, mas criaria uma regra de mecanismo por papel. O efeito exigido é o
  mesmo em todos os nós, e a regra de resultado já o cobre.

## Consequências

- O ferramental precisa garantir o efeito com regras de firewall que impeçam o encaminhamento da
  `sivn0` para outros peers e para fora do nó, em vez de depender do `ip_forward`. Isso entra no
  spike do backend de firewall do Docker no Ubuntu 26.04 (visão, seção 20).
- O `diagnose` verifica o efeito, não o valor de `net.ipv4.ip_forward`.

## Referências

- [ADR-0008](0008-wireguard-full-mesh.md): malha completa, item 2 substituído por esta ADR
- [ADR-0012](0012-docker-and-kamal.md): Docker e Kamal
- [SIVN-WG-007](../standards/wireguard.md#sivn-wg-007)
