# Proposal

## Why

A norma 0.1.0 existe, mas nada a verifica. O ferramental é grande demais para uma mudança só
(esquema, `validate`, `diagnose`, `apply` em fases, spikes), e misturar código que nunca toca
um servidor com código que pode trancar o operador fora dele tornaria a revisão inviável. Esta
é a primeira fatia, e a de menor risco: o formato do `sivn-network.toml` e a validação dele na
estação. Todas as mudanças seguintes do ferramental dependem desse formato.

A divisão do ferramental fica assim:

1. **`definition-file`** (esta): esqueleto do código, esquema, leitura do arquivo e `validate`.
2. Spikes da [seção 20 da visão](../../../../docs/product/vision.md#20-riscos-e-pontos-a-validar),
   em paralelo, como mudança de pesquisa.
3. `diagnose`: somente leitura no nó.
4. `apply`: fases bootstrap, network e lockdown.

## What Changes

- **Esqueleto do código em `eng/`**: pacote `hibex_sivn`, testes, `pyproject.toml` com a
  configuração do ruff e CI no GitHub Actions.
- **Esquema do `sivn-network.toml`** em `eng/schemas/sivn-network.schema.json`, que também
  serve para autocompletar e sublinhar erros nos editores. Em relação ao rascunho da visão:
  - o campo `standard` declara a versão da norma;
  - `wg_interface` sai, porque [SIVN-WG-001](../../../../docs/standards/wireguard.md#sivn-wg-001)
    fixa a interface `sivn0`;
  - as chaves públicas ficam opcionais até o bootstrap;
  - os operadores ganham o campo `kind`;
  - a seção `[backup]` traz a retenção.
- **Validação em duas camadas**: estrutura pelo esquema, com um validador próprio sem
  dependências; e regras da norma em código, cada uma com o seu ID.
- **Comando `validate`** (`python3 -m hibex_sivn validate`): relatório em pt-BR com o ID e o
  link de cada regra, saída em JSON, códigos de saída e a opção `--strict`.
- **Arquivo de exemplo** em `eng/templates/sivn-network.example.toml`.
- **ADR-0024** (validação do arquivo de definição) e **ADR-0025** (convenções de engenharia do
  código Python).

A mudança **não altera a norma**: nenhum ID `SIVN-*` é criado, alterado ou retirado. As
especificações citam os IDs.

## Capabilities

### New Capabilities

- `definition-file`: o formato do `sivn-network.toml` e as verificações que se fazem só com ele
  (estrutura e regras da norma que se aplicam ao arquivo de definição).
- `validate-command`: o comando que valida um arquivo de definição (entrada, relatório, saída
  em JSON e códigos de saída).

### Modified Capabilities

Nenhuma.

## Impact

- **Decisões da visão:** D2 e D3 ([ADR-0014](../../../../docs/adrs/0014-python-and-toml.md)),
  que esta mudança detalha. Também resolve a consequência em aberto da ADR-0014 sobre como
  validar sem dependências.
- **ADRs novas:** 0024 e 0025. Nenhuma ADR existente é alterada.
- **Regras da norma verificadas:** as que se aplicam ao arquivo de definição, como ROLE-001 e
  ROLE-002, ADDR-001 a ADDR-005, FW-006, BKP-008 e BKP-009, além da parte da WG-009 que dá
  para verificar no arquivo.
- **Arquivos novos:** `eng/hibex_sivn/`, `eng/schemas/`, `eng/templates/`, `eng/tests/`,
  `pyproject.toml` e `.github/workflows/`.
- **Arquivos alterados:** `eng/README.md`, `docs/product/vision.md` (o esboço da seção 9 passa a
  remeter ao esquema), `docs/adrs/README.md`, `AGENTS.md`, `CONTRIBUTING.md` (como rodar
  testes e lint) e `CHANGELOG.md`.
- **Dependências:** nenhuma em tempo de execução. Para desenvolver, só o ruff.
- **GitHub:** depois do primeiro PR com a CI verde, os checks passam a ser obrigatórios no
  ruleset da `main`, pelo roteiro.
