# Tasks

## 1. Decisão

- [x] 1.1 Escrever `docs/adrs/0026-iso-controls-mapping.md` (design §1 a §4 e §7, com as alternativas descartadas), com situação **proposta**, acrescentá-la ao índice de ADRs e verificar que todo arquivo `docs/adrs/0*.md` aparece no índice

## 2. Guia

- [x] 2.1 Escrever `docs/guides/iso-controls.md` com as seções do design §5 e o mapeamento do design §6, conferindo cada linha contra o texto das regras citadas, e verificar que todo ID `SIVN-*` citado existe em `docs/standards/` e que a página não usa "conforme" nem "certificado" para descrever o SIVN
- [x] 2.2 Acrescentar o guia ao `docs/guides/README.md` e, na tabela de documentos do `README.md`, uma linha para ele, e verificar os links

## 3. Manutenção

- [x] 3.1 Acrescentar a regra de tarefas do design §7 ao `openspec/config.yaml`, a mesma regra ao `AGENTS.md` e o item ao `.github/PULL_REQUEST_TEMPLATE.md`, e verificar que `openspec instructions tasks` passa a mostrar a regra

## 4. Visão e changelog

- [x] 4.1 Acrescentar à seção 16 da visão que o guia de controles ISO tem destaque na home do site, e registrar o guia e a ADR-0026 em "[Não lançado]" do `CHANGELOG.md`

## 5. Verificação

- [x] 5.1 Conferir todos os links relativos e âncoras do repositório (0 quebrados), procurar "conforme" e "certific" fora de contextos legítimos e rodar `openspec validate iso-controls`

## Workflow follow-up

- O mantenedor revisa e aceita a ADR-0026 antes do merge.
- Arquivar a mudança depois do merge e acrescentar um `../` aos links relativos dos artefatos arquivados, conferindo os links de novo.
