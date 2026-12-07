# ADR-0002 — Idioma: textos em pt-BR, nomes em inglês

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D4 (seção 17 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

O projeto é da Hibex Solutions, uma equipe que pensa e escreve em português do Brasil. Ao mesmo
tempo, é um projeto open source público, e o ecossistema que ele usa (WireGuard, Docker,
Kamal, Python) tem convenções de nomes em inglês. URLs, caminhos e identificadores em inglês
também evitam problemas com acentos em sistemas de arquivos, shells e URLs.

## Decisão

1. **Textos em português do Brasil**: documentação, norma, guias, runbooks, ADRs, mensagens de
   commit (a descrição), issues, pull requests e mensagens do ferramental para quem o usa.
2. **Nomes em inglês**: arquivos, pastas, identificadores no código, chaves do
   `sivn-network.toml`, nomes de comandos e opções do CLI.
3. Os termos técnicos consagrados ficam como são (peer, deploy, firewall, commit, hook), sem
   tradução forçada. Na primeira ocorrência num documento, um termo pouco conhecido ganha uma
   explicação curta.
4. Arquivos cujo conteúdo é legalmente fixado ficam no idioma original (o `LICENSE` da Apache
   2.0, por exemplo).

## Alternativas consideradas

- **Tudo em inglês**: amplia o público, mas afasta a equipe que mantém o projeto e o público
  inicial, que é brasileiro. A tradução pode vir depois, pelo site (internacionalização).
- **Tudo em português, inclusive nomes**: acentos e cedilhas em caminhos e chaves de
  configuração criam atrito com ferramentas e com quem não fala português.

## Consequências

- A mesma convenção do design system da Hibex: quem trabalha nos dois repositórios não precisa
  mudar de regra.
- Uma tradução para o inglês no futuro exige internacionalização do site; os nomes de arquivos
  já estão prontos para isso.
- Agentes de IA recebem a regra no `AGENTS.md`.

## Referências

- [`docs/product/vision.md`](../product/vision.md), seção 17 (Idioma)
