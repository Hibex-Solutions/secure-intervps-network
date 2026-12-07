# Decisões (ADRs)

Cada escolha do SIVN que tinha alternativas reais está registrada aqui como uma ADR
(Architecture Decision Record): o contexto, a decisão, as alternativas descartadas e as
consequências. O formato e as regras estão na [ADR-0001](0001-record-decisions-as-adrs.md); o
modelo, em [`template.md`](template.md).

A [visão do produto](../product/vision.md) resume as decisões; quando uma ADR detalha ou refina
uma decisão da visão, a ADR vale mais.

## Índice

| ADR | Decisão | Situação |
|---|---|---|
| [0001](0001-record-decisions-as-adrs.md) | Registrar decisões como ADR | aceita |
| [0002](0002-language.md) | Idioma: textos em pt-BR, nomes em inglês | aceita |
| [0003](0003-spec-driven-ai-assisted-development.md) | Desenvolvimento conduzido por especificações e assistido por IA | aceita |
| [0004](0004-standard-and-specs.md) | Norma × especificações: IDs `SIVN-*` e termos da RFC 2119 | aceita |
| [0005](0005-licensing.md) | Licenças: Apache-2.0, CC BY 4.0 e a exceção do design system | aceita |
| [0006](0006-versioning-and-distribution.md) | Versão semver única e distribuição por releases imutáveis | aceita |
| [0007](0007-ubuntu-server-26-04.md) | Ubuntu Server 26.04 LTS como sistema dos nós | aceita |
| [0008](0008-wireguard-full-mesh.md) | WireGuard em malha completa, sem hub | aceita; item 2 substituído pela 0022 |
| [0009](0009-addressing.md) | Endereçamento: papel no terceiro octeto | aceita |
| [0010](0010-one-role-per-node.md) | Um papel por nó e mínimo de 3 VPS | aceita |
| [0011](0011-firewall-and-exposure.md) | Firewall: UFW, travas na `DOCKER-USER`, portas por serviço e túnel SSH | aceita |
| [0012](0012-docker-and-kamal.md) | Docker e Kamal para execução e deploy | aceita |
| [0013](0013-users-and-access.md) | Usuários e acesso | aceita |
| [0014](0014-python-and-toml.md) | Ferramental em Python 3 e definição única em TOML | aceita |
| [0015](0015-naming-and-paths.md) | Nomes: `hibex-sivn` no sistema, `sivn` na norma | aceita |
| [0016](0016-operator-workstations.md) | Estações: Linux e macOS; Windows só via WSL2, com WireGuard dentro | aceita |
| [0017](0017-backup.md) | Backup: pull centralizado, retenção e cópia externa com restic | aceita |
| [0018](0018-user-infrastructure-repository.md) | O repositório de infraestrutura do usuário e o ciclo de vida da rede | aceita |
| [0019](0019-site.md) | Site: design system da Hibex, gerador próprio, versões por ref e GitHub Pages | aceita |
| [0020](0020-node-baseline.md) | Linha de base do nó: SSH, atualizações, relógio, fuso e hostname | aceita |
| [0021](0021-standard-format.md) | Formato da norma: contrato e resultado, conformidade e versão | aceita |
| [0022](0022-forwarding-with-docker.md) | Encaminhamento de pacotes nos nós com Docker | aceita |
| [0023](0023-web-focus-and-small-scale.md) | Foco em software web, escala pequena e simplicidade deliberada | aceita |
| [0024](0024-definition-file-validation.md) | Validação do arquivo de definição: esquema como fonte e validador próprio | aceita |
| [0025](0025-engineering-conventions.md) | Convenções de engenharia do código Python | aceita |
| [0026](0026-iso-controls-mapping.md) | Mapeamento para controles da ISO/IEC 27001: o SIVN apoia, não certifica | aceita |

## Como propor uma decisão nova

1. Abra uma mudança do OpenSpec que descreva o problema (veja o
   [`CONTRIBUTING.md`](../../CONTRIBUTING.md)).
2. Copie o [modelo](template.md) para o próximo número livre, com a situação **proposta**.
3. Se a decisão substitui outra, marque a antiga como "substituída por" e acrescente a nova
   neste índice.
