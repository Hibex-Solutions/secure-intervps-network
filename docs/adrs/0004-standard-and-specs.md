# ADR-0004 — Norma × especificações: IDs `SIVN-*` e termos da RFC 2119

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D12 (seção 18 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

O repositório tem dois conjuntos de textos normativos:

- a **norma** (`docs/standards/`), que diz a quem adota o SIVN como um nó deve estar;
- as **especificações do OpenSpec** (`openspec/specs/`), que dizem como o ferramental, o
  instalador e o site devem se comportar.

Sem uma regra, a mesma exigência ("o nó db não aceita conexões de banco vindas da internet")
seria escrita nos dois lugares e, com o tempo, de dois jeitos diferentes.

## Decisão

1. **Cada regra da norma é escrita uma única vez**, em `docs/standards/`, com um ID estável no
   formato `SIVN-<ÁREA>-<NNN>` (por exemplo, `SIVN-FW-004`). As áreas são definidas pela
   própria norma.
2. **IDs nunca são reaproveitados.** Uma regra retirada mantém o ID, marcado como retirado, na
   versão em que saiu.
3. **As especificações referenciam o ID e não repetem o texto da regra**: "o `diagnose` DEVE
   verificar SIVN-FW-004 e reportar ...".
4. **O `diagnose` cita o ID e o link da regra na documentação da versão em uso**, por exemplo
   `https://vpsnetwork.hibex.co/v1.0/standards/firewall#sivn-fw-004`.
5. **A norma usa os termos da RFC 2119 em português**, sempre em maiúsculas: **DEVE**, **NÃO
   DEVE**, **DEVERIA**, **NÃO DEVERIA** e **PODE**, com glossário na própria norma.
6. Mudanças na norma passam por mudanças do OpenSpec. A proposta altera a norma e as
   especificações afetadas na mesma mudança.

## Alternativas consideradas

- **A norma inteira como especificações do OpenSpec**: as especificações descrevem o produto
  para quem o constrói; a norma é o produto para quem o adota, publicada no site e versionada
  com ele.
- **Repetir o texto da regra nas especificações**: garante leitura isolada, mas cria duas
  fontes da verdade.
- **IDs por posição (seção 3.2)**: mudam quando a norma é reorganizada e quebram links e
  relatórios antigos.

## Consequências

- Relatórios do `diagnose` continuam válidos e com links corretos para sempre, porque cada
  versão da documentação fica publicada ([ADR-0006](0006-versioning-and-distribution.md)).
- Revisar uma regra exige olhar quais especificações referenciam o ID.
- A norma precisa de um glossário e de uma página com a lista de áreas.

## Referências

- RFC 2119 — *Key words for use in RFCs to Indicate Requirement Levels*
- [ADR-0003](0003-spec-driven-ai-assisted-development.md)
