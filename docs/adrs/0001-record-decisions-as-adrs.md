# ADR-0001 — Registrar decisões como ADR

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** introdução e seção 22 de [`docs/product/vision.md`](../product/vision.md)

## Contexto

O SIVN é um padrão: muitas das suas regras só se sustentam se o porquê delas estiver escrito.
A visão do produto reúne 27 decisões, mas num documento corrido elas não podem ser citadas,
revistas ou substituídas uma a uma. Quem adota o padrão, quem contribui e os agentes de IA que
trabalham no repositório precisam encontrar a razão de cada escolha e as alternativas que
foram descartadas.

## Decisão

1. Toda decisão de arquitetura, de norma ou de processo que tenha alternativas reais é
   registrada como uma ADR (Architecture Decision Record) em `docs/adrs/`.
2. Cada ADR é um arquivo `NNNN-titulo-em-kebab-case.md`, com numeração sequencial de quatro
   dígitos que nunca é reaproveitada. O título do arquivo é em inglês; o texto, em pt-BR
   ([ADR-0002](0002-language.md)).
3. Cada ADR segue o [modelo](template.md): Situação, Data, Decisões da visão, Contexto,
   Decisão, Alternativas consideradas, Consequências e Referências.
4. Uma ADR aceita não é reescrita para mudar de ideia. A mudança é uma ADR nova que a
   substitui; a antiga recebe a situação "substituída por" e continua no repositório.
   Correções de forma (erros de digitação, links) não exigem ADR nova.
5. O índice fica em [`docs/adrs/README.md`](README.md).
6. A visão do produto continua sendo o resumo das decisões. Quando uma ADR detalha ou refina
   uma decisão da visão, a ADR vale mais.

## Alternativas consideradas

- **Decisões só dentro da visão**: não dá para citar, substituir ou discutir uma decisão
  isolada.
- **MADR completo**: mais campos do que o projeto precisa agora (decisores, consultados,
  informados). O formato adotado é próximo dele e do usado no design system da Hibex, que a
  equipe já conhece.
- **Decisões nas mudanças do OpenSpec (`design.md`)**: os `design.md` são arquivados com a
  mudança e descrevem como implementar algo, não por que o padrão é assim.

## Consequências

- Uma mudança do OpenSpec que contrarie uma ADR aceita precisa trazer a ADR que a substitui.
- O site publica as ADRs junto da documentação de cada versão: a razão de uma regra fica
  disponível para a versão em que ela vale.
- Manter o índice atualizado é parte de toda mudança que cria ou substitui uma ADR.

## Referências

- [`docs/product/vision.md`](../product/vision.md), seção 22
- Michael Nygard, *Documenting Architecture Decisions* (2011)
