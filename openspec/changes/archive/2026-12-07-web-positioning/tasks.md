# Tasks

## 1. Decisão

- [x] 1.1 Escrever `docs/adrs/0023-web-focus-and-small-scale.md` (design §1, com as alternativas do design §2), com situação **proposta**, e verificar que tem todas as seções do modelo e cita `addressing.md` e a seção 3 da visão
- [x] 1.2 Acrescentar a ADR-0023 ao índice `docs/adrs/README.md` e verificar que todo arquivo `docs/adrs/0*.md` aparece no índice e todo link do índice existe

## 2. Visão

- [x] 2.1 Atualizar a visão (design §3): subtítulo do cabeçalho, frase da §1, "Para quem" (§3) com o parágrafo "Pequeno e simples, por escolha", subtítulo, descrição e topics da §17, dois itens novos na §19 e a decisão D28 na §22, e verificar que o subtítulo e a descrição batem, palavra por palavra, com o design §3

## 3. Apresentação do repositório

- [x] 3.1 Atualizar o `README.md` (subtítulo, frase de apresentação e aviso de estado dizendo que a norma 0.1.0 existe, sem estar publicada) e verificar que não promete nada que ainda não existe
- [x] 3.2 Atualizar a descrição do projeto no `AGENTS.md` e verificar que bate com a frase da visão
- [x] 3.3 Atualizar a seção 2 de `docs/guides/maintainers/github-repository.md` (descrição e topics) e verificar que bate com a §17 da visão
- [x] 3.4 Registrar a ADR-0023 e o novo posicionamento em "[Não lançado]" do `CHANGELOG.md`

## 4. Verificação

- [x] 4.1 Verificar que nenhum arquivo fora de `openspec/changes/archive/` ainda usa o subtítulo antigo (`grep "Deployment Network Standard\*"`), conferir todos os links relativos e âncoras (0 quebrados) e rodar `openspec validate web-positioning`

## Workflow follow-up

- O mantenedor revisa e aceita a ADR-0023 antes do merge.
- Depois do merge, o mantenedor atualiza a descrição e os topics no GitHub pelo roteiro.
- Arquivar a mudança depois do merge e acrescentar um `../` aos links relativos dos artefatos arquivados (a pasta desce um nível), conferindo os links de novo.
