# ADR-0007 — Ubuntu Server 26.04 LTS como sistema dos nós

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** seção 7 de [`docs/product/vision.md`](../product/vision.md)

## Contexto

O SIVN quer ser independente de provedor, e o sistema operacional é o primeiro ponto onde os
provedores divergem. Uma norma verificável precisa de um alvo único: cada distribuição
diferente multiplicaria regras, pacotes, caminhos e testes.

## Decisão

1. Todo nó de uma rede SIVN 1.x **DEVE** rodar **Ubuntu Server 26.04 LTS**.
2. O ferramental parte do que a imagem do Ubuntu Server entrega e instala o restante com
   `apt` (por exemplo, `wireguard-tools`), sem pré-setup manual.
3. A troca da versão do Ubuntu (por exemplo, para a próxima LTS) é uma mudança da norma, com
   versão nova do SIVN e runbook de migração.

## Alternativas consideradas

- **Debian estável**: ótima base, mas menos presente como imagem pronta nos provedores de VPS
  baratos.
- **Suportar várias distribuições**: multiplica o custo de manter e testar o `diagnose` e o
  `apply`, contra o objetivo de um padrão simples.
- **Ubuntu 24.04 LTS**: mais testado hoje, mas a 26.04 tem suporte por mais tempo; começar nela
  evita uma migração logo depois da 1.0.

## Consequências

- Pontos a validar antes da 1.0 (visão, seção 20): o que as imagens de provedores diferentes
  realmente trazem instalado (Python 3, UFW, usuários padrão) e o backend de firewall do Docker
  no 26.04 ([ADR-0011](0011-firewall-and-exposure.md)).
- O `diagnose` recusa ou avisa ao rodar em outro sistema.
- O suporte da 26.04 define o horizonte da linha 1.x.

## Referências

- <https://ubuntu.com/about/release-cycle>
