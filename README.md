# Secure Inter-VPS Network (SIVN)

> **A Unified Infrastructure & Deployment Network Standard for Web Software**

Um **padrão aberto, verificável e independente de provedor** para pôr **software web** no ar
em algumas VPS comuns, ligadas por uma **rede privada segura** entre elas: deploy com o Kamal,
**ferramentas que diagnosticam e aplicam** o padrão em cada servidor e **documentação
versionada** que ensina e justifica cada escolha.

Feito para **equipes e infraestruturas pequenas**, de 3 a algumas dezenas de VPS. O SIVN escolhe
ser simples: quem cresce muito além disso já tem escala para modelos mais elaborados
([por quê](docs/adrs/0023-web-focus-and-small-scale.md)).

> [!IMPORTANT]
> **Estado atual: pré-1.0, em definição.** Este repositório contém a visão do produto, as
> decisões (ADRs), as convenções do projeto e a [norma 0.1.0](docs/standards/README.md), ainda
> não publicada. O ferramental `hibex-sivn`, o instalador e o site
> (<https://vpsnetwork.hibex.co>) ainda não existem. Nada aqui deve ser usado em produção por
> enquanto.

## A ideia

```
                        internet
                           |  80/443
                           v
   +----------+      +----------+      +----------+
   |  backup  |<---->|   web    |<---->|    db    |
   +----------+      +----------+      +----------+
        ^   \___________ malha WireGuard ________/   ^
        +--------------------------------------------+
                           ^
                           |  cada operador é peer de todos os nós
                  [ estações dos operadores ]
```

- **No mínimo 3 VPS** (web, db e backup), em qualquer provedor, com **Ubuntu Server 26.04**.
- **Malha WireGuard** entre todos os nós e as estações dos operadores, sem servidor central.
- **Só HTTP/HTTPS exposto**, e só nos nós web. SSH, deploy e bancos, **somente pela VPN**.
- **UFW** com travas para as portas que o Docker publica por fora dele.
- **Usuários com papéis separados**: administração, deploy e leitura de backup.
- **Backups centralizados** com retenção e cópia externa cifrada.
- **Um único arquivo** (`sivn-network.toml`) descreve a rede; o futuro CLI `hibex-sivn`
  diagnostica cada nó e aplica o que falta.
- Deploy com **Docker e Kamal**.

## Documentação

| Documento | O que tem |
|---|---|
| [Visão do produto](docs/product/vision.md) | O problema, a promessa, os conceitos e todas as decisões |
| [Decisões (ADRs)](docs/adrs/README.md) | O porquê de cada escolha e as alternativas descartadas |
| [Norma](docs/standards/README.md) | O que cada nó deve ser: 66 regras com ID, versão 0.1.0 (não publicada) |
| [Controles ISO/IEC 27001](docs/guides/iso-controls.md) | Quais controles do Anexo A as regras do SIVN ajudam a implementar, e o que fica com a sua organização |
| [Guias](docs/guides/README.md) | Conceitos e quickstart (em construção) |
| [Runbooks](docs/runbooks/README.md) | Procedimentos operacionais (em construção) |

## Contribuir

Contribuições são bem-vindas. Toda mudança de comportamento, da norma ou de convenção começa
por uma proposta no [OpenSpec](https://github.com/Fission-AI/OpenSpec). Leia o
[`CONTRIBUTING.md`](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).

Encontrou uma vulnerabilidade? **Não abra uma issue pública**: siga o
[`SECURITY.md`](SECURITY.md). Dúvidas: veja o [`SUPPORT.md`](SUPPORT.md).

## Licenças

- **Código:** [Apache-2.0](LICENSE)
- **Documentação** (`docs/`): [CC BY 4.0](docs/LICENSE)
- **Design system da Hibex** (`vendor/hibex/`, quando presente): licença própria, fora das
  licenças acima. Detalhes no [`NOTICE`](NOTICE).

---

Um projeto open source da [Hibex Solutions](https://hibex.co).
