# Design

## Context

O motivo e a divisão do ferramental estão em `proposal.md`, e o comportamento, nas specs
`definition-file` e `validate-command`. O que molda o desenho:

- [ADR-0014](../../../../docs/adrs/0014-python-and-toml.md): Python 3, só a biblioteca padrão nos
  nós, TOML lido com o `tomllib` (Python 3.11 ou mais recente), JSON Schema em `eng/schemas/`.
  Ela deixou em aberto como validar sem dependências e qual ferramenta de formatação usar.
- [ADR-0021](../../../../docs/adrs/0021-standard-format.md): cada regra tem um ID estável, e o link
  da regra segue o formato da [ADR-0004](../../../../docs/adrs/0004-standard-and-specs.md).
- Ainda não há código no repositório: esta mudança cria o esqueleto que as próximas usam.

## Goals / Non-Goals

**Goals:**

- O mesmo código valida o arquivo na estação e no nó, sem dependências.
- Uma única fonte para a estrutura do arquivo, que os editores também entendem.
- Uma regra da norma corresponde a uma função, com o ID dela, reutilizável pelo `diagnose`.

**Non-Goals:**

- `init` (assistente), `diagnose` e `apply`: ficam para as mudanças seguintes.
- Empacotar e instalar o comando `hibex-sivn`: fica para a mudança de instalação. Até lá, o
  comando roda como `python3 -m hibex_sivn`.
- Configuração da cópia externa do backup, que envolve segredos: fica para a mudança de backup.

## Decisions

### 1. Validação em duas camadas (ADR-0024)

```
 sivn-network.toml
        |
        v
 [tomllib]  ----- TOML inválido ------> erro de leitura (linha, coluna)      saída 2
        |
        v
 [camada 1: estrutura]  esquema JSON + validador próprio
        |  ----- erro de estrutura ---> erros com o caminho do campo          saída 2
        v
 [camada 2: regras]     uma função por ID da norma (rules/<área>.py)
        |
        v
 resultados: OK / FALHA / AVISO por regra  --> relatório ou JSON            saída 0 ou 1
```

- **Camada 1:** o esquema em `eng/schemas/sivn-network.schema.json` é a fonte da estrutura. Um
  validador próprio, só com a biblioteca padrão, implementa **apenas** as palavras-chave que o
  esquema usa: `type`, `properties`, `required`, `additionalProperties`, `patternProperties`,
  `propertyNames` (formato dos nomes de nós e operadores), `enum`, `pattern`, `minimum`,
  `maximum`, `minLength`, `maxLength`, `items`, `minItems`, `uniqueItems`, `default`, `$ref` e
  `$defs` (com `$ref` só para referências locais e com as palavras-chave vizinhas mantidas).
- **Um teste percorre o esquema** e falha se encontrar uma palavra-chave que o validador não
  implemente. Assim o subconjunto nunca fica desatualizado em silêncio.
- **Camada 2:** cada regra é uma função registrada com o seu ID e o arquivo de área da norma (que
  forma o link). Ela recebe o modelo já validado e devolve resultados. As regras de uma versão
  da norma ficam num registro por versão: `0.1` é a única conhecida.
- Verificações sem ID da norma, como chave WireGuard repetida, são falhas da camada 2 com o
  sujeito `arquivo` e sem link.

**Alternativas descartadas** (registradas na ADR-0024):

- **Validação só em Python, com o esquema como documentação:** duas fontes que divergem.
- **Biblioteca `jsonschema`:** quebra a regra de usar só a biblioteca padrão nos nós, que
  também precisam validar antes do `apply`.

### 2. O esquema também serve aos editores

O esquema declara `$schema` (draft 2020-12) e um `$id` com a URL em que o site vai publicá-lo:
`https://vpsnetwork.hibex.co/v0.1/schemas/sivn-network.schema.json`. O arquivo de exemplo começa
com a diretiva `#:schema` apontando para essa URL. Ela é reconhecida pela extensão Even Better
TOML (Taplo) do VS Code e por outros editores baseados no Taplo, que passam a autocompletar e a
sublinhar erros. Até o site existir, o guia mostra como apontar para o arquivo local.

### 3. Modelo e padrões

Depois da camada 1, o arquivo vira um modelo com os padrões aplicados:

- `wg_port` 51820;
- `protocol` `tcp` e `allow_operators` `false`;
- retenção 7/5/12/5.

As regras leem o modelo, nunca o dicionário cru, então um padrão é definido num lugar só: no
esquema, por `default`, e aplicado pelo carregador.

### 4. Estrutura do código

```
pyproject.toml                    configuração do ruff e metadados mínimos do projeto
.github/workflows/ci.yml          lint + testes
eng/
  hibex_sivn/
    __init__.py                   versão do ferramental
    __main__.py                   python3 -m hibex_sivn
    cli.py                        argparse; subcomando validate
    definition/
      loader.py                   tomllib -> camada 1 -> modelo
      model.py                    dataclasses: Network, Node, Service, Operator, Retention
    schema.py                     validador do subconjunto do JSON Schema
    rules/
      __init__.py                 registro por versão da norma; resultado (nível, ID, sujeito, mensagem)
      role.py  addr.py  bkp.py  wg.py  fw.py
    report.py                     relatório em texto e JSON
  schemas/sivn-network.schema.json
  templates/sivn-network.example.toml
  tests/
    fixtures/                     arquivos TOML válidos e inválidos, um por cenário
    test_schema.py  test_loader.py  test_rules_*.py  test_cli.py
```

O pacote encontra o esquema pelo caminho relativo `eng/schemas/`. A mudança de instalação
decide como os dois são empacotados juntos.

### 5. Convenções de engenharia (ADR-0025)

| Tema | Decisão | Alternativa descartada |
|---|---|---|
| Testes | `unittest`, da biblioteca padrão; `python3 -m unittest discover -s eng/tests` | pytest: melhor ergonomia, mas exige instalar algo para rodar os testes |
| Formatação e lint | ruff (`ruff format`, `ruff check`), com versão fixada e configurada no `pyproject.toml`; linha de 100 caracteres, alvo Python 3.11 | black + flake8 + isort: três ferramentas para o mesmo trabalho |
| Versões do Python | CI com 3.11, 3.12, 3.13 e 3.14 | só a mais recente: esconderia incompatibilidades com o mínimo da estação |
| Tipagem | anotações de tipo em todo o código, sem verificador de tipos na CI por enquanto | mypy na CI: entra quando o código crescer |
| Mensagens | textos para o usuário em pt-BR; identificadores em inglês ([ADR-0002](../../../../docs/adrs/0002-language.md)) | — |
| CI | GitHub Actions, em todo push e PR: um job de lint e um job de testes por versão do Python | — |

### 6. Saída e códigos

- O relatório em texto mostra primeiro os erros de estrutura. Se não houver, mostra as falhas,
  depois os avisos, a contagem de regras cumpridas e o resumo. Cores só quando a saída é um
  terminal.
- O JSON tem a forma:

  ```json
  {
    "standard": "0.1", "file": "sivn-network.toml", "read_error": null,
    "structure_errors": [{"path": "nodes.web-01.vpn_ip", "message": "..."}],
    "results": [{"rule": "SIVN-ADDR-002", "level": "fail", "subject": "db-01",
                 "message": "...", "link": "https://..."}],
    "conformant": false, "counts": {"fail": 1, "warn": 0, "ok": 30}
  }
  ```

  As chaves e os valores de `level` (`ok`, `warn`, `fail`) são em inglês, porque são contrato
  para automação. As mensagens são em pt-BR.
- Códigos de saída: `0` conforme, `1` com falha (ou aviso com `--strict`), `2` para erro de
  leitura, de estrutura ou de uso.

### 7. Documentação

- O esboço da seção 9 da visão passa a remeter ao esquema e ao arquivo de exemplo, que são a
  referência.
- O `CONTRIBUTING.md` ganha como rodar o lint e os testes.
- O `eng/README.md` marca as pastas que passam a existir.

## Risks / Trade-offs

- [O validador próprio pode divergir do JSON Schema padrão no que implementa] → os testes
  comparam o comportamento com exemplos válidos e inválidos para cada palavra-chave
  suportada, e o teste de palavras-chave impede o uso de uma que não esteja implementada.
- [A versão do Python no Ubuntu 26.04 ainda não foi confirmada] → a CI cobre de 3.11 a 3.14;
  o spike das imagens confirma a versão de fábrica.
- [O formato do arquivo pode mudar quando o `apply` for desenhado] → o formato só fica estável
  na 1.0; antes disso, mudar exige uma mudança do OpenSpec, que atualiza o esquema e as specs.

## Migration Plan

Não há migração: é o primeiro código do repositório. Depois do merge, o mantenedor torna os
checks da CI obrigatórios no ruleset da `main` (seção 5 do roteiro do GitHub).
