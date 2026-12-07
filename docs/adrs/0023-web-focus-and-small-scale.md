# ADR-0023 — Foco em software web, escala pequena e simplicidade deliberada

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** D28 (seções 1, 3 e 19 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

O SIVN nasceu como uma "rede segura entre VPS", e a apresentação do projeto fala disso de forma
genérica. As decisões tomadas desde então, porém, desenham um produto mais específico:

- a norma só aceita HTTP/HTTPS vindo da internet
  ([SIVN-FW-002](../standards/firewall.md#sivn-fw-002)), o deploy é com o Kamal
  ([ADR-0012](0012-docker-and-kamal.md)) e o papel `web` é obrigatório
  ([ADR-0010](0010-one-role-per-node.md));
- a visão define o público como equipes pequenas, com "de 3 a algumas dezenas" de VPS (seção 3);
- cada papel ocupa um único bloco `/24` de endereços, a rede é uma malha completa e cada mudança
  de nó ou de pessoa exige um `apply` em todos os nós
  ([`addressing.md`](../standards/addressing.md), [ADR-0008](0008-wireguard-full-mesh.md)).

Sem uma decisão explícita, cada proposta que estenda esses limites ("aceitar mais de 254 nós",
"abrir a porta 25", "suportar um hub de roteamento") teria que ser discutida do zero. E quem
lê só a apresentação não sabe se o SIVN serve para o seu caso.

## Decisão

1. **Software web.** O SIVN serve para pôr no ar e operar **software web**: sites, aplicações e
   APIs servidos por HTTP/HTTPS, com deploy pelo Kamal. Serviços expostos à internet por outros
   protocolos (e-mail, jogos, VPN para terceiros) estão **fora do escopo**.
2. **Escala pequena.** O SIVN é feito para **equipes pequenas** e infraestruturas de **3 a
   algumas dezenas de VPS**. Os limites técnicos que decorrem disso (um bloco `/24` por papel,
   malha completa, `apply` em todos os nós) são uma consequência aceita, não um defeito a
   corrigir.
3. **Simplicidade deliberada.** Quando simplicidade e escala entram em conflito, o SIVN escolhe
   a **simplicidade**. Uma rede que cresce além desses limites já tem escala para modelos mais
   elaborados, como um orquestrador, a rede gerenciada de uma nuvem ou uma VPN com roteamento.
   O SIVN não tenta competir com eles.
4. **O foco aparece na apresentação, não no nome.** O subtítulo passa a ser *A Unified
   Infrastructure & Deployment Network Standard for Web Software*. O nome (Secure Inter-VPS
   Network), a sigla SIVN, o domínio, os IDs, o CLI e os caminhos ficam como estão.

## Alternativas consideradas

- **Manter a apresentação genérica**: atrairia quem não é atendido (serviços que não são web,
  redes grandes) e esconderia de quem é atendido que o SIVN foi feito para ele.
- **Pôr "web" no nome e na sigla**: mudaria o repositório, os IDs da norma, a interface `sivn0`,
  o CLI `hibex-sivn`, o `sivn-network.toml`, os caminhos e quase todas as ADRs. O nome descreve
  o mecanismo, e o subtítulo diz o público.
- **Trocar só o domínio** (`vpswebnetwork.hibex.co`): o domínio deve acompanhar o nome. Trocar
  só ele cria uma terceira identidade e, depois da 1.0, mudaria a URL do instalador e os links
  citados pelo `diagnose`.
- **Projetar para crescer** (faixas maiores de endereços, hub de roteamento, configuração
  centralizada): prometeria uma escala que o resto do padrão não entrega e tornaria tudo mais
  complexo para o público que o SIVN quer atender.

## Consequências

- Propostas que estendam o escopo para serviços que não são web ou para escala maior precisam
  de uma ADR que substitua esta.
- A documentação diz os limites de forma clara, com o motivo e com o caminho para quem os
  ultrapassar: outros modelos servem melhor.
- A página do produto, na mudança do site, parte deste posicionamento.

## Referências

- [Visão do produto](../product/vision.md), seções 1, 3 e 19
- [`docs/standards/addressing.md`](../standards/addressing.md): limite de endereçamento
- [ADR-0008](0008-wireguard-full-mesh.md), [ADR-0010](0010-one-role-per-node.md),
  [ADR-0012](0012-docker-and-kamal.md)
