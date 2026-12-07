# Proposal

## Why

Na prática, o SIVN já é um padrão para **software web**. A norma só aceita HTTP/HTTPS vindo da
internet ([SIVN-FW-002](../../../../docs/standards/firewall.md#sivn-fw-002)), o deploy é com o
Kamal e o papel `web` é obrigatório ([SIVN-ROLE-002](../../../../docs/standards/roles.md#sivn-role-002)).
O SIVN também foi desenhado, de propósito, para **equipes e infraestruturas pequenas**. O limite
de 254 nós por papel, que a norma 0.1.0 já explica em `addressing.md`, é a expressão mais
visível dessa escolha.

Nada disso aparece na apresentação. O subtítulo, a frase da visão, o README e a descrição do
GitHub falam de uma "rede entre VPS" genérica. Quem procura uma solução para e-mail, jogos ou
centenas de servidores pode achar que o SIVN serve. Quem quer pôr uma aplicação web no ar com
segurança pode não perceber que ele foi feito para esse caso. Este é o momento de corrigir:
nada foi publicado ainda, e a mudança é só de texto.

## What Changes

- **ADR-0023, foco e escala:** o SIVN é para software web, operado por equipes pequenas, em
  infraestrutura pequena. A simplicidade é uma escolha deliberada, e redes maiores estão fora do
  escopo e são mais bem atendidas por outros modelos.
- **Posicionamento (opção A):** o subtítulo passa a citar software web, e a frase de
  apresentação, o público e o "Fora do escopo" da visão mudam de acordo. O mesmo vale para o
  README, o `AGENTS.md`, a descrição e os topics do GitHub, que o mantenedor atualiza à mão pelo
  roteiro.
- **Ficam como estão:** o nome (Secure Inter-VPS Network), a sigla SIVN, o domínio
  `vpsnetwork.hibex.co`, os IDs da norma, o CLI `hibex-sivn` e os caminhos. A troca do nome ou
  do domínio foi avaliada e descartada (veja o design).
- **README:** além do posicionamento, o aviso de estado passa a dizer que a norma 0.1.0 existe.

A mudança **não altera a norma**: nenhum ID `SIVN-*` é criado, alterado ou retirado.

## Capabilities

### New Capabilities

Nenhuma. É uma mudança de posicionamento e de documentação, sem comportamento do ferramental,
do instalador ou do site. Por isso a mudança declara `skip_specs: true`.

### Modified Capabilities

Nenhuma.

## Impact

- **Decisões da visão:** acrescenta uma decisão ao registro da seção 22, ligada à ADR-0023.
  Toca a apresentação da seção 17, sem mudar D14 (domínio) nem D25 (nomes).
- **ADR nova:** 0023. Nenhuma ADR existente é alterada.
- **Arquivos alterados:** `docs/product/vision.md` (cabeçalho e seções 1, 3, 17, 19 e 22),
  `README.md`, `AGENTS.md`, `docs/guides/maintainers/github-repository.md`, `docs/adrs/README.md`
  e `CHANGELOG.md`.
- **Fora do repositório:** a descrição e os topics do repositório no GitHub, atualizados pelo
  mantenedor seguindo o roteiro.
