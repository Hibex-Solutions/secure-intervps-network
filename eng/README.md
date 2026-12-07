# Engenharia (`eng/`)

Tudo o que é executável neste repositório fica em `eng/`: o ferramental, o instalador, os
templates, os esquemas, as fontes dos diagramas e o gerador do site. O código daqui é
licenciado sob a Apache-2.0 ([`LICENSE`](../LICENSE)).

> **Ainda vazia.** Cada subpasta nasce na mudança do OpenSpec que a preenche
> ([visão, seção 21](../docs/product/vision.md#21-próximos-passos)).

## Organização planejada

| Pasta | O que vai conter | Mudança que a cria |
|---|---|---|
| `hibex_sivn/` | O CLI `hibex-sivn` em Python 3 (`init`, `validate`, `diagnose`, `apply`) | ferramental |
| `schemas/` | `sivn-network.schema.json`, o esquema do arquivo de definição | ferramental |
| `templates/` | `sivn-network.example.toml`, exemplos de Kamal e de rotinas de backup | ferramental e runbooks |
| `install/` | `install.sh`, o instalador da estação | instalação |
| `diagrams/` | Fontes dos diagramas, gerados como SVG em `docs/assets/diagrams/` | site |
| `site/` | Gerador e templates do site | site |
| `tests/` | Testes do ferramental, do instalador e do gerador | cada mudança, com o seu código |

Os nomes seguem a [ADR-0015](../docs/adrs/0015-naming-and-paths.md): `hibex-sivn` para o que
se instala numa máquina, `sivn` para o vocabulário da norma.
