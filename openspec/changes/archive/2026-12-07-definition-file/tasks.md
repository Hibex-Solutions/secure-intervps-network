# Tasks

## 1. Decisões

- [x] 1.1 Escrever a ADR-0024 (validação do arquivo de definição: duas camadas, esquema como fonte e validador próprio; design §1 e §2) e a ADR-0025 (convenções de engenharia; design §5), com situação **proposta**, acrescentá-las ao índice de ADRs e verificar que todo arquivo `docs/adrs/0*.md` aparece no índice

## 2. Esqueleto e CI

- [x] 2.1 Criar `pyproject.toml` (ruff com versão fixada, linha de 100, alvo 3.11), o pacote `eng/hibex_sivn/` com `__init__.py`, `__main__.py` e um `cli.py` com o subcomando `validate` vazio, e verificar que `python3 -m hibex_sivn --help` funciona e que `ruff check` e `ruff format --check` passam
- [x] 2.2 Criar `.github/workflows/ci.yml` (lint e testes com Python 3.11 a 3.14) e um teste mínimo, e verificar localmente que `python3 -m unittest discover -s eng/tests` passa e que o YAML do workflow é válido

## 3. Esquema e carregamento

- [x] 3.1 Implementar `schema.py` (validador do subconjunto do design §1) com testes por palavra-chave (casos válidos e inválidos) e o teste que recusa palavras-chave não implementadas, e verificar que os testes passam
- [x] 3.2 Escrever `eng/schemas/sivn-network.schema.json` conforme a spec `definition-file` e verificar com testes que cada cenário de estrutura da spec (campo ausente, tipo errado, campo desconhecido, nome de nó, nome de operador, chave mal formada, serviço, retenção, versão) produz o erro esperado com o caminho do campo
- [x] 3.3 Implementar `definition/loader.py` e `definition/model.py` (TOML inválido com linha e coluna, padrões aplicados) e verificar com testes os cenários de leitura e de padrões da spec

## 4. Regras da norma

- [x] 4.1 Implementar o registro de regras por versão da norma e as regras de papel (ROLE-001, ROLE-002) e de serviço (FW-006, incluindo serviço fora de nó db), com testes dos cenários da spec
- [x] 4.2 Implementar as regras de endereçamento (ADDR-001 a ADDR-005, com aviso para a sobreposição com as faixas padrão do Docker), com testes de cada cenário da spec
- [x] 4.3 Implementar BKP-009, o aviso de peer pendente de bootstrap e a falha de chave repetida, com testes dos cenários da spec

## 5. Comando `validate`

- [x] 5.1 Implementar `report.py` e o subcomando `validate` (arquivo padrão, relatório em texto, `--json`, `--strict`, links e códigos de saída) e verificar com testes de ponta a ponta cada cenário da spec `validate-command`, incluindo que o arquivo validado não é alterado
- [x] 5.2 Escrever `eng/templates/sivn-network.example.toml` (rede mínima com os três papéis, comentado, com a diretiva `#:schema`) e verificar que ele passa no `validate` com o código 0

## 6. Documentação

- [x] 6.1 Atualizar a seção 9 da visão (remeter ao esquema e ao exemplo), `eng/README.md`, `CONTRIBUTING.md` (como rodar lint e testes), `AGENTS.md` (comandos de teste e lint) e `CHANGELOG.md`, e verificar que os links relativos resolvem

## 7. Verificação final

- [x] 7.1 Rodar lint, formatação e testes completos, `openspec validate definition-file --strict` e a conferência de links do repositório (0 quebrados)

## Workflow follow-up

- O mantenedor revisa e aceita as ADRs 0024 e 0025 antes do merge.
- Commit em branch própria e pull request; depois do primeiro PR com CI verde, tornar os checks obrigatórios no ruleset da `main`.
- Arquivar a mudança depois do merge, sincronizando as specs para `openspec/specs/` e acrescentando um `../` aos links relativos dos artefatos arquivados.
