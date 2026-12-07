# Changelog

Todas as mudanças relevantes deste projeto são registradas aqui.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), e o projeto usa
[Versionamento Semântico](https://semver.org/lang/pt-BR/) com uma única versão para a norma, o
ferramental e o formato do arquivo de definição
([ADR-0006](docs/adrs/0006-versioning-and-distribution.md)).

## [Não lançado]

### Adicionado

- Guia [Como as regras do SIVN ajudam a implementar controles da ISO/IEC 27001](docs/guides/iso-controls.md):
  mapeamento indicativo para 15 controles do Anexo A da edição de 2022, como usar isso numa
  certificação e o que o SIVN não cobre.
- ADR-0026: o SIVN apoia controles da ISO/IEC 27001, não certifica; o mapeamento é revisado a
  cada mudança da norma (configuração do OpenSpec, `AGENTS.md` e checklist do pull request).
- Comando `validate` do ferramental (`python3 -m hibex_sivn validate`): valida a estrutura do
  `sivn-network.toml` e as regras da norma que dependem só dele (`SIVN-ROLE-001`,
  `SIVN-ROLE-002`, `SIVN-ADDR-001` a `SIVN-ADDR-005`, `SIVN-FW-006`, `SIVN-BKP-008` e
  `SIVN-BKP-009`), com relatório em pt-BR, saída `--json`, opção `--strict` e códigos de saída.
- Esquema do arquivo de definição ([`eng/schemas/`](eng/schemas/sivn-network.schema.json)) e
  arquivo de exemplo ([`eng/templates/`](eng/templates/sivn-network.example.toml)).
- ADR-0024 (validação do arquivo de definição) e ADR-0025 (convenções de engenharia do código
  Python).
- CI no GitHub Actions: lint com o ruff e testes com Python 3.11 a 3.14.
- ADR-0023: foco em software web, equipes e infraestrutura pequenas e simplicidade deliberada,
  refletido no subtítulo, na visão, no README e na descrição do repositório.
- Norma 0.1.0 em [`docs/standards/`](docs/standards/README.md): 66 regras em oito áreas
  (`STACK`, `BASE`, `ROLE`, `ADDR`, `WG`, `USR`, `FW`, `BKP`), glossário e definição de rede
  conforme.
- ADR-0020 (linha de base do nó), ADR-0021 (formato da norma) e ADR-0022 (encaminhamento de
  pacotes nos nós com Docker, substituindo o item 2 da ADR-0008).
- Visão do produto ([`docs/product/vision.md`](docs/product/vision.md)).
- ADRs 0001 a 0019 com as decisões iniciais ([`docs/adrs/`](docs/adrs/README.md)).
- Documentos de projeto open source: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  `SECURITY.md`, `SUPPORT.md` e este changelog.
- Licenças: Apache-2.0 para o código, CC BY 4.0 para a documentação e `NOTICE` com a exceção do
  design system da Hibex.
- Instruções para agentes de IA (`AGENTS.md`, `CLAUDE.md`) e skills do OpenSpec.
- Templates de issue e de pull request do GitHub.
- Estrutura de pastas de `docs/` e `eng/`.
