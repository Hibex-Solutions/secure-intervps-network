# Norma

Esta pasta contém **a norma do SIVN**: o que cada nó de uma rede SIVN **DEVE** ser. É o
produto, para quem adota o padrão.

> **Ainda vazia.** A norma v0 é a próxima mudança planejada
> ([visão, seção 21](../product/vision.md#21-próximos-passos)).

## O que entra aqui

- Regras normativas, cada uma com um **ID estável** no formato `SIVN-<ÁREA>-<NNN>`
  (por exemplo, `SIVN-FW-004`), escritas com os termos **DEVE**, **NÃO DEVE**, **DEVERIA**,
  **NÃO DEVERIA** e **PODE** ([ADR-0004](../adrs/0004-standard-and-specs.md)).
- Um arquivo por área: papéis, endereçamento, malha WireGuard, usuários, exposição e firewall,
  backup e retenção.
- O glossário e a lista de áreas.

## O que não entra

- Como o ferramental implementa as regras: isso está nas especificações do OpenSpec
  (`openspec/specs/`), que citam os IDs daqui sem repetir o texto.
- Explicações longas e passo a passo: vão para [`../guides/`](../guides/README.md) e
  [`../runbooks/`](../runbooks/README.md).

## Referências

- [Visão do produto](../product/vision.md), seções 8 e 18
