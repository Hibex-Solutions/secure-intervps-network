# Proposal

## Why

A visão do produto (`docs/product/vision.md`) está aprovada, mas o repositório ainda não tem o
que um projeto open source público precisa para receber pessoas e agentes de IA: apresentação,
licenças, regras de contribuição, canal de segurança, instruções para agentes, a estrutura de
pastas combinada e o registro formal das decisões. Sem essa base, cada mudança seguinte (norma,
ferramental, site) teria que inventar convenções no caminho.

## What Changes

- **Documentos de projeto open source** na raiz, em pt-BR: `README.md`, `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md` e `CHANGELOG.md`.
- **Licenças**: `LICENSE` (Apache-2.0) para o código, CC BY 4.0 para a documentação e `NOTICE`
  declarando as exceções (o futuro `vendor/hibex/`, com licença própria e marca Hibex).
- **Instruções para agentes de IA**: `AGENTS.md` com as regras do projeto e `CLAUDE.md` que
  apenas o inclui.
- **Arquivos de higiene do repositório**: `.editorconfig`, `.gitattributes` (LF) e `.gitignore`.
- **Templates do GitHub** em `.github/`: formulários de issue, modelo de pull request e
  `CODEOWNERS`.
- **Estrutura de pastas** da visão, com um `README.md` em cada seção de `docs/` e em `eng/`
  explicando o propósito; as pastas de `eng/` só nascem nas mudanças que as preenchem.
- **ADRs iniciais** em `docs/adrs/`: o formato das ADRs, o índice e uma ADR para cada decisão
  registrada na seção 22 da visão (agrupadas por tema), com contexto e alternativas
  descartadas.
- **Contexto do OpenSpec**: `openspec/config.yaml` passa a declarar as convenções do projeto
  (idioma, norma × specs), para orientar as próximas mudanças.
- **Roteiro de configuração do repositório no GitHub** (nome, descrição, topics, proteção da
  `main`, relato privado de vulnerabilidades) para o mantenedor aplicar à mão.

Nada aqui cria código executável, a norma (`docs/standards/`), o ferramental ou o site.

## Capabilities

### New Capabilities

Nenhuma. Esta mudança só cria documentação, licenças, convenções e estrutura do repositório;
nenhum comportamento do produto (ferramental, instalador, site) é especificado. Por isso a
mudança declara `skip_specs: true`.

### Modified Capabilities

Nenhuma.

## Impact

- **Arquivos novos** na raiz, em `.github/`, `docs/` (exceto `docs/product/vision.md`, que já
  existe) e `eng/README.md`.
- **`openspec/config.yaml`** ganha `context` e `rules`.
- **Sem dependências** novas e sem código.
- **Fora do repositório:** a configuração no GitHub fica a cargo do mantenedor, seguindo o
  roteiro; o repositório ainda não tem remoto.
- **Mudanças seguintes** (norma v0, ferramental, instalador, runbooks, site) passam a partir
  destas convenções e ADRs.
