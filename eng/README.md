# Engenharia (`eng/`)

Tudo o que é executável neste repositório fica em `eng/`: o ferramental, o instalador, os
templates, os esquemas, as fontes dos diagramas e o gerador do site. O código daqui é
licenciado sob a Apache-2.0 ([`LICENSE`](../LICENSE)).

Cada subpasta nasce na mudança do OpenSpec que a preenche
([visão, seção 21](../docs/product/vision.md#21-próximos-passos)).

## Como rodar

O ferramental só usa a biblioteca padrão do Python 3.11 ou mais recente. A partir desta pasta:

```sh
python3 -m hibex_sivn validate templates/sivn-network.example.toml
```

Testes e lint, a partir da raiz do repositório
([ADR-0025](../docs/adrs/0025-engineering-conventions.md)):

```sh
python3 -m unittest discover -s eng/tests -t eng
ruff check && ruff format --check
```

## Organização

| Pasta | O que contém | Mudança que a cria |
|---|---|---|
| `hibex_sivn/` | O CLI `hibex-sivn` em Python 3. **Existe:** `validate`. Planejados: `init`, `diagnose`, `apply` | `definition-file` e seguintes |
| `schemas/` | **Existe:** `sivn-network.schema.json`, o esquema do arquivo de definição | `definition-file` |
| `templates/` | **Existe:** `sivn-network.example.toml`. Planejados: exemplos de Kamal e de rotinas de backup | `definition-file` e runbooks |
| `install/` | `install.sh`, o instalador da estação | instalação |
| `diagrams/` | Fontes dos diagramas, gerados como SVG em `docs/assets/diagrams/` | site |
| `site/` | Gerador e templates do site | site |
| `tests/` | **Existe:** testes do ferramental (`unittest`). Depois, do instalador e do gerador | cada mudança, com o seu código |

Os nomes seguem a [ADR-0015](../docs/adrs/0015-naming-and-paths.md): `hibex-sivn` para o que
se instala numa máquina, `sivn` para o vocabulário da norma.
