# Design

## Context

O motivo está em `proposal.md`. O que molda o desenho:

- A apresentação do projeto se repete em cinco lugares, e eles precisam dizer a mesma coisa:
  - o cabeçalho e as seções 1, 3 e 17 da [visão](../../../../docs/product/vision.md);
  - o `README.md`;
  - o `AGENTS.md`;
  - o roteiro do GitHub;
  - a descrição e os topics do repositório no GitHub.
- A visão já define o público como equipes com "de 3 a algumas dezenas" de VPS (seção 3), mas
  não diz que a escala pequena é uma escolha.
- A norma 0.1.0 já explica o limite de endereçamento como escolha de escala pequena
  ([`addressing.md`](../../../../docs/standards/addressing.md)).

## Goals / Non-Goals

**Goals:**

- Qualquer pessoa que leia o subtítulo, a descrição do GitHub ou a primeira frase do README
  entende que o SIVN é para pôr **software web** no ar, com **equipes e infraestrutura
  pequenas**.
- Os limites (escala, tipo de serviço) aparecem como escolha, com o motivo e com a indicação de
  que outros modelos servem melhor fora deles.

**Non-Goals:**

- Mudar o nome, a sigla, o domínio, os IDs, o CLI ou os caminhos (Decisão 2).
- Mudar a norma.
- Escrever a página do produto do site, que nasce na mudança do site.

## Decisions

### 1. Foco e escala como ADR (ADR-0023)

A ADR-0023 registra três escolhas que valem para todo o produto:

1. **Software web:** o SIVN serve para pôr no ar e operar software web (sites, aplicações e
   APIs servidos por HTTP/HTTPS), com deploy pelo Kamal. Serviços expostos à internet por
   outros protocolos (e-mail, jogos, VPN para terceiros) estão fora do escopo.
2. **Escala pequena:** equipes pequenas e de 3 a algumas dezenas de VPS. Os limites técnicos
   (um bloco `/24` por papel, malha completa, `apply` em todos os nós) são consequência
   aceita dessa escolha.
3. **Simplicidade deliberada:** quando simplicidade e escala entram em conflito, o SIVN escolhe
   a simplicidade. Uma rede que cresce além desses limites já tem escala para modelos mais
   elaborados, como um orquestrador, a rede gerenciada de uma nuvem ou uma VPN com
   roteamento, e o SIVN não tenta competir com eles.

**Alternativa descartada:** registrar o foco só na visão. A regra do projeto pede ADR para
decisões com alternativas reais que valem além de uma mudança. Esta decisão vai orientar
propostas futuras, como "aceitar mais de 254 nós" ou "abrir a porta 25".

### 2. Mudar o posicionamento, não o nome

| Opção | Avaliação |
|---|---|
| **A. Posicionamento** (subtítulo, descrição, textos) | **Escolhida.** Dá o foco com custo baixo, agora e no futuro |
| B. Domínio `vpswebnetwork.hibex.co` | Descartada. O domínio deve acompanhar o nome; trocar só o domínio cria uma terceira identidade, e depois da 1.0 mudaria a URL do instalador e os links do `diagnose` |
| C. Nome e sigla com "web" | Descartada. Mudaria o repositório, os 66 IDs, `sivn0`, `hibex-sivn`, `sivn-network.toml`, os caminhos e quase todas as ADRs. O nome descreve o mecanismo (uma rede entre VPS) e o subtítulo diz o público |

### 3. Os textos

**Subtítulo** (em inglês, como o atual):

> *A Unified Infrastructure & Deployment Network Standard for Web Software*

**Descrição do GitHub** (250 caracteres; o limite é 350):

> *An open, provider-agnostic standard and toolkit to run web software on a small, secure
> private network of VPSs — Ubuntu Server 26.04, WireGuard mesh, UFW, Docker and Kamal — with
> definition files, diagnose/apply tooling, runbooks and a backup policy.*

**Topics:** os atuais, mais `web` e `web-applications`.

**Frase de apresentação** (visão §1, README e `AGENTS.md`, adaptada a cada um):

> O SIVN é um **padrão aberto, verificável e independente de provedor** para pôr **software
> web** no ar em algumas VPS comuns, ligadas por uma **rede privada segura** entre elas: deploy
> com o Kamal, **ferramentas que diagnosticam e aplicam** o padrão em cada servidor e
> **documentação versionada** que ensina e justifica cada escolha. Ele foi feito para equipes e
> infraestruturas **pequenas**, e por isso escolhe ser simples.

**Visão §3, "Para quem":** o primeiro item passa a dizer "implantam os próprios **sistemas
web**". Um parágrafo novo, "Pequeno e simples, por escolha", resume a ADR-0023 e remete a ela.

**Visão §19, "Fora do escopo da v1":** dois itens novos:

- serviços expostos à internet por protocolos que não sejam HTTP/HTTPS (e-mail, jogos, VPN para
  terceiros);
- redes além da escala pequena: mais de 254 nós por papel ou de 254 estações por tipo, e
  operação que exija mais que a malha completa e o `apply` nó a nó.

**Visão §22:** a decisão **D28** ("foco em software web, equipes e infraestrutura pequenas,
simplicidade deliberada"), ligada à ADR-0023.

## Risks / Trade-offs

- [O nome continua genérico, então quem só vê o nome não percebe o foco] → o subtítulo e a
  descrição aparecem junto do nome no GitHub, no README e no site.
- [Declarar limites pode afastar quem pensa em crescer] → a ADR e a visão dizem o que fazer ao
  crescer: outros modelos servem melhor. Isso é mais honesto que prometer uma escala que o
  padrão não entrega.

## Migration Plan

Não há migração. A descrição e os topics do GitHub são atualizados pelo mantenedor depois do
merge, pela seção 2 do roteiro.
