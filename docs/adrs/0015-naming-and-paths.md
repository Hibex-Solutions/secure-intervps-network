# ADR-0015 — Nomes: `hibex-sivn` no sistema, `sivn` na norma

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D25 (seção 10 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

O ferramental instala comandos, arquivos e serviços nas máquinas. Quem administra um servidor
precisa reconhecer de imediato o que veio do SIVN, e os nomes não podem colidir com outros
pacotes. Ao mesmo tempo, a norma precisa de um vocabulário curto e citável.

## Decisão

1. **`hibex-sivn` nomeia o que se instala numa máquina:**

   | Item | Nome |
   |---|---|
   | CLI | `hibex-sivn` |
   | Pacote Python | `hibex_sivn` (em `eng/hibex_sivn/`) |
   | Ferramenta no nó | `/opt/hibex-sivn/` |
   | Definição no nó | `/etc/hibex-sivn/sivn-network.toml` |
   | Estado | `/var/lib/hibex-sivn/` |
   | Logs | `/var/log/hibex-sivn/` |
   | Unidades systemd | `hibex-sivn-*.service` |
   | Ferramenta no repositório do usuário | `.hibex-sivn/` |

2. **`sivn` é o vocabulário da norma:** o arquivo `sivn-network.toml`, o `sivn.lock`, os IDs
   `SIVN-*`, a interface `sivn0` e o nome do padrão ("SIVN 1.0").
3. Os caminhos seguem o FHS (Filesystem Hierarchy Standard) do Linux.

## Alternativas consideradas

- **CLI `sivn`**: curto, mas genérico e sem a marca de quem mantém o padrão.
- **Tudo em `/opt/hibex-sivn/`**: mais simples de remover, mas mistura configuração, estado e
  logs, e foge do que administradores esperam.
- **Interface `hibex-sivn0`**: cabe no limite de 15 caracteres do Linux, mas fica longa em
  `ip a` e em regras de firewall.

## Consequências

- `ls /etc`, `systemctl list-units` e `ip a` mostram de imediato o que pertence ao SIVN.
- A documentação usa "SIVN" para o padrão e `hibex-sivn` para o comando.

## Referências

- <https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html>
