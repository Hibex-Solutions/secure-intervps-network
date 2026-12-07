# ADR-0005 — Licenças: Apache-2.0, CC BY 4.0 e a exceção do design system

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D15 e D18 (seção 17 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

O repositório é público e reúne três tipos de conteúdo com necessidades diferentes:

- código (ferramental, instalador, gerador do site, templates), que equipes vão copiar para os
  próprios repositórios de infraestrutura;
- documentação (norma, guias, runbooks, ADRs), que deve poder ser citada e adaptada;
- o design system da Hibex, copiado para `vendor/hibex/` para gerar o site, que hoje não tem
  licença aberta e carrega a marca Hibex.

## Decisão

1. **Código sob Apache-2.0** (`LICENSE`): permissiva, com concessão explícita de patentes e
   regra clara para avisos (`NOTICE`).
2. **Documentação sob CC BY 4.0** (`docs/LICENSE`): permite copiar e adaptar a norma e os
   guias, inclusive comercialmente, com atribuição.
3. **`vendor/hibex/` com licença própria**: todos os direitos reservados para folhas de estilo,
   scripts, documentação e ativos de marca; "Hibex" e o logotipo são marcas da Hibex
   Solutions. Fontes (OFL 1.1) e ícones (ISC) mantêm as licenças originais. A pasta fica fora da
   Apache-2.0 e da CC BY 4.0, e isso é declarado no `NOTICE`.
4. A pasta `vendor/hibex/` é versionada no repositório, para que qualquer pessoa consiga gerar
   o site com a aparência real.
5. Contribuições entram sob a licença da parte do repositório que alteram. Não há CLA.

## Alternativas consideradas

- **MIT para o código**: tão permissiva quanto, mas sem concessão de patentes nem `NOTICE`.
- **Apache-2.0 para tudo, inclusive a documentação**: licença pensada para software; a CC BY é
  o padrão reconhecido para texto.
- **Não versionar `vendor/hibex/` e buscá-lo no CI com um token**: esconde a cópia, mas quem
  faz fork ou contribui não consegue gerar o site, e o pipeline passa a depender de um segredo.
  As folhas de estilo já são públicas nos sites da Hibex; o que importa é deixar a licença
  clara.

## Consequências

- O GitHub reconhece a Apache-2.0 pelo `LICENSE` da raiz.
- Forks podem usar o código e a documentação, mas não a marca Hibex de forma que sugira
  endosso.
- A mudança que trouxer `vendor/hibex/` confere o `NOTICE` e acrescenta os textos das licenças
  das fontes e dos ícones, se ainda não vierem na cópia.

## Referências

- <https://www.apache.org/licenses/LICENSE-2.0>
- <https://creativecommons.org/licenses/by/4.0/deed.pt-br>
- [ADR-0019](0019-site.md) — site e design system
