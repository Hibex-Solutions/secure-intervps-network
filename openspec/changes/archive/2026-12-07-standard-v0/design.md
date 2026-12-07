# Design

## Context

O motivo está em `proposal.md`. O estado atual que molda o desenho:

- As regras existem em texto corrido na [visão](../../../../docs/product/vision.md) (seção 8) e
  na seção "Decisão" das ADRs 0007 a 0013 e 0017, às vezes já com **DEVE**. A
  [ADR-0004](../../../../docs/adrs/0004-standard-and-specs.md) fixou o formato do ID
  (`SIVN-<ÁREA>-<NNN>`), os termos da RFC 2119 e a âncora usada pelo `diagnose`
  (`.../standards/firewall#sivn-fw-004`).
- Ainda não existe ferramental. O campo "Verificação" diz o que ele **deverá** verificar.
- Os spikes da [seção 20 da visão](../../../../docs/product/vision.md#20-riscos-e-pontos-a-validar)
  (backend de firewall do Docker no 26.04, imagens de fábrica) ainda não foram feitos.

## Goals / Non-Goals

**Goals:**

- Uma regra por ID, atômica: uma afirmação que se cumpre ou não.
- Todo **DEVE** e **NÃO DEVE** da visão e das ADRs vira regra, ou fica registrado aqui por que
  não virou.
- A norma pode ser lida e adotada por quem não usa o `hibex-sivn`.

**Non-Goals:**

- Como verificar cada regra: isso vai nas especificações do ferramental.
- Passo a passo e exemplos longos, como os exemplos de backup por tecnologia: vão para
  `docs/guides/` e `docs/runbooks/`, nas mudanças correspondentes.
- O esquema do `sivn-network.toml`: a norma cita os campos que precisa (`role`,
  `workload_cidr`, serviços de banco), e o esquema completo nasce no ferramental.

## Decisions

### 1. Contrato e resultado (ADR-0021)

Toda regra tem um de dois tipos:

- **Contrato:** nomes, caminhos, faixas e escolhas que outras peças (ferramental, Kamal,
  rotinas de backup das aplicações, outras pessoas) precisam encontrar **literalmente**. Por
  exemplo: `sivn0`, `admin-user`, `/backups/{app}/...`, Ubuntu 26.04, UFW.
- **Resultado:** uma propriedade de segurança observável, **sem prescrever o mecanismo**. Por
  exemplo: "uma porta publicada por contêiner num nó web NÃO DEVE ser alcançável da internet,
  exceto 80/443", em vez de "DEVE haver regras na `DOCKER-USER`".

O mecanismo das ADRs continua valendo como decisão de implementação. A cadeia `DOCKER-USER` da
[ADR-0011](../../../../docs/adrs/0011-firewall-and-exposure.md), por exemplo, vira assunto das
especificações e dos guias, não da norma. Isso **não contraria** a ADR-0011: a norma passa a
exigir o efeito, e o ferramental continua usando o mecanismo decidido.

**Alternativa descartada:** regras de mecanismo. São mais concretas, mas prendem a norma a
`iptables`/`nftables`, tornam o spike do Docker um bloqueio da norma e excluem quem adota o
padrão sem o `hibex-sivn`.

### 2. Anatomia de uma regra (ADR-0021)

```markdown
### SIVN-FW-005

Uma porta publicada por contêiner num nó web **NÃO DEVE** ser alcançável a partir da internet,
exceto 80/tcp e 443/tcp.

- **Tipo:** resultado · **Aplica-se a:** web · **Verificação:** automática
- **Origem:** [ADR-0011](../adrs/0011-firewall-and-exposure.md) · **Desde:** 0.1.0

> Nota: o Docker publica portas por fora das regras de entrada do UFW. (texto não normativo)
```

- O título é **só o ID**, para que a âncora seja `#sivn-fw-005` no GitHub e no site, como a
  ADR-0004 prevê.
- **Aplica-se a:** `web`, `db`, `backup`, `todos os nós`, `estação`, `arquivo de definição`
  ou `rede` (propriedades do conjunto).
- **Verificação:** `automática` (o ferramental consegue verificar numa máquina ou no arquivo)
  ou `manual` (exige uma pessoa: cofre, teste de restauração).
- **Notas** são não normativas, sempre em bloco de citação começando por "Nota:".
- Uma regra retirada mantém o título e ganha a linha **Retirada em:** X.Y.Z, com o texto
  riscado.

**Alternativa descartada:** metadados numa tabela única por arquivo. É mais compacta, mas
separa a regra do contexto dela e dificulta linkar uma regra isolada.

### 3. Conformidade e versão (ADR-0021)

- Uma rede é **conforme à versão X.Y** da norma quando o arquivo de definição, todos os nós e
  todas as estações declaradas cumprem todas as regras **DEVE** e **NÃO DEVE** que se aplicam
  a eles.
- **DEVERIA** e **NÃO DEVERIA** não cumpridas não quebram a conformidade; o `diagnose` mostra
  um aviso. Na 0.x não há registro formal de exceções.
- A primeira versão publicada é a **0.1.0**. Antes da 1.0, uma regra pode mudar de texto ou de
  força numa versão minor. IDs **nunca** são reaproveitados
  ([ADR-0004](../../../../docs/adrs/0004-standard-and-specs.md)).
- Os IDs são numerados a partir de `001` em cada área, na ordem do arquivo, sem lacunas na
  0.1.0.

### 4. Linha de base do nó (ADR-0020)

Os oito itens da área `BASE` abaixo, com as alternativas descartadas:

- **Reinício automático numa janela:** descartado. Reiniciar um nó db sozinho é pior que o
  risco de um reinício pendente por alguns dias.
- **Hostname como DEVERIA:** descartado. Um hostname igual ao nome do arquivo torna inequívoco
  em qual nó se está, e o `apply` já toca a máquina.
- **Incluir Docker nas atualizações automáticas:** descartado. A atualização reinicia os
  contêineres no meio do expediente.

### 5. Arquivos

```
docs/standards/
  README.md      índice das áreas, como ler uma regra, conformidade, versão
  glossary.md    termos da norma e termos normativos
  stack.md       STACK   base.md    BASE    roles.md     ROLE   addressing.md  ADDR
  wireguard.md   WG      users.md   USR     firewall.md  FW     backup.md      BKP
```

Cada arquivo de área começa com uma introdução curta e não normativa (o que a área cobre e as
ADRs de origem) e depois traz as regras em ordem.

Uma regra fica numa **única** área, mesmo quando o tema atravessa várias (SSH aparece em
`BASE`, `USR` e `FW`). O critério: `BASE` trata do serviço SSH, `USR` das contas e `FW` de
quem alcança a porta. Os arquivos remetem uns aos outros pelo ID.

### 6. Rascunho das regras

O texto final é escrito na implementação. Esta lista fixa **o conteúdo, a força e a
numeração**. As linhas marcadas com **(nova)** trazem um detalhe que a visão e as ADRs não decidiam;
revise essas com atenção.

Legenda das colunas: **T** = tipo (C contrato, R resultado); **Ver.** = verificação
(A automática, M manual).

#### `STACK`: pilha imposta

| ID | Regra | T | Aplica-se a | Ver. | Origem |
|---|---|---|---|---|---|
| STACK-001 | Todo nó **DEVE** rodar Ubuntu Server 26.04 LTS | C | todos os nós | A | 0007 |
| STACK-002 | A rede privada entre nós e estações **DEVE** ser WireGuard | C | rede | A | 0008 |
| STACK-003 | O firewall do nó **DEVE** ser o UFW, ativo | C | todos os nós | A | 0011 |
| STACK-004 | Aplicações e bancos de dados **DEVEM** rodar em contêineres Docker | C | web, db | A | 0012 |
| STACK-005 | O deploy de aplicações **DEVE** ser feito com o Kamal | C | rede | M | 0012 |
| STACK-006 | A cópia externa de backup **DEVE** ser feita com o restic | C | backup | A | 0017 |
| STACK-007 **(nova)** | A rede **DEVE** ser descrita por um único `sivn-network.toml`; peers, operadores e regras de firewall dos nós **DEVEM** corresponder a ele | C | rede | A | 0014, princípio 2 da visão |

#### `BASE`: linha de base do nó (ADR-0020)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| BASE-001 | O SSH **NÃO DEVE** aceitar autenticação por senha nem interativa por teclado | R | todos os nós | A |
| BASE-002 | O SSH **NÃO DEVE** aceitar login de `root` | R | todos os nós | A |
| BASE-003 | O SSH **NÃO DEVE** aceitar login de contas fora das previstas em `USR`, incluindo o usuário padrão do provedor | R | todos os nós | A |
| BASE-004 | Atualizações de segurança dos pacotes do Ubuntu **DEVEM** ser aplicadas automaticamente | R | todos os nós | A |
| BASE-005 | Um reinício pendente **DEVERIA** ser feito em até 7 dias | R | todos os nós | A |
| BASE-006 | O relógio **DEVE** estar sincronizado por NTP | R | todos os nós | A |
| BASE-007 | O fuso horário **DEVERIA** ser UTC | C | todos os nós | A |
| BASE-008 | O hostname **DEVE** ser igual ao nome do nó no arquivo de definição | C | todos os nós | A |

#### `ROLE`: papéis (ADR-0010)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| ROLE-001 | Cada nó **DEVE** ter exatamente um papel: `web`, `db` ou `backup` | C | arquivo de definição | A |
| ROLE-002 | A rede **DEVE** ter pelo menos um nó de cada papel; **PODE** haver vários do mesmo papel | C | arquivo de definição | A |
| ROLE-003 **(nova)** | Os bancos de dados das aplicações **DEVEM** rodar em nós `db` | R | web, backup | A |
| ROLE-004 **(nova)** | Um nó `backup` **NÃO DEVE** rodar aplicações nem bancos de dados | R | backup | A |

#### `ADDR`: endereçamento (ADR-0009)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| ADDR-001 | Os nós **DEVEM** ter endereço na faixa `/16` de workloads (`workload_cidr`, padrão `10.50.0.0/16`) | C | arquivo de definição | A |
| ADDR-002 | O terceiro octeto do endereço de um nó **DEVE** indicar o papel: `1` web, `2` db, `3` backup; `0` e `4` em diante são reservados; o último octeto vai de 1 a 254 | C | arquivo de definição | A |
| ADDR-003 | As estações **DEVEM** ter endereço na faixa `/16` de operadores (`operator_cidr`, padrão `172.16.0.0/16`), com o terceiro octeto `1` para pessoas e `2` para automação; `0` é reservado | C | arquivo de definição | A |
| ADDR-004 | Cada endereço **DEVE** ser único na rede | C | arquivo de definição | A |
| ADDR-005 **(nova)** | As faixas de workloads e de operadores **NÃO DEVEM** se sobrepor, e **NÃO DEVERIAM** se sobrepor às redes do Docker nem às do provedor | C | arquivo de definição | A |

#### `WG`: malha WireGuard (ADR-0008)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| WG-001 | A interface **DEVE** se chamar `sivn0` | C | todos os nós, estação | A |
| WG-002 | A porta UDP do WireGuard **DEVE** ser a declarada no arquivo (padrão 51820) | C | todos os nós | A |
| WG-003 | Cada nó **DEVE** ter como peer todos os outros nós | C | todos os nós | A |
| WG-004 | Cada estação declarada **DEVE** ser peer de todos os nós | C | todos os nós | A |
| WG-005 | Um nó **NÃO DEVE** ter peers que não estejam no arquivo de definição | R | todos os nós | A |
| WG-006 | Um nó **NÃO DEVE** aceitar, de um peer, pacotes com origem diferente do endereço desse peer | R | todos os nós | A |
| WG-007 | Um nó **NÃO DEVE** encaminhar o tráfego recebido pela `sivn0` para outros peers nem para fora do nó (ADR-0022) | R | todos os nós | A |
| WG-008 | A chave privada do WireGuard **DEVE** ser gerada na própria máquina e **NÃO DEVE** sair dela | R | todos os nós, estação | M |
| WG-009 | O arquivo de definição **NÃO DEVE** conter chaves privadas | C | arquivo de definição | M |

> Nota: WG-006 é o resultado do `AllowedIPs` com `/32`, que faz do endereço uma autenticação de
> origem. O mecanismo fica nas especificações.

#### `USR`: usuários (ADR-0013)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| USR-001 | **DEVE** existir a conta `admin-user`, com sudo | C | todos os nós | A |
| USR-002 | A chave do `admin-user` **DEVERIA** ficar no cofre da equipe e **NÃO DEVERIA** ser usada no dia a dia | R | rede | M |
| USR-003 | Cada pessoa operadora **DEVE** ter a sua conta `admin-<nome>`, com sudo; contas de administração **NÃO DEVEM** ser compartilhadas | C | todos os nós | A |
| USR-004 | Quando um operador sai do arquivo de definição, a conta dele **DEVE** ser removida de todos os nós | R | todos os nós | A |
| USR-005 | **DEVE** existir a conta `deploy-user` nos nós web e db, e só neles, no grupo `docker` e sem sudo | C | web, db | A |
| USR-006 **(nova)** | O grupo `docker` **NÃO DEVE** ter outros membros além do `deploy-user` | R | web, db | A |
| USR-007 | **DEVE** existir a conta `backup-user` nos nós db, sem shell interativo e com leitura somente de `/backups` | C | db | A |
| USR-008 | A chave privada SSH de uma pessoa operadora **NÃO DEVE** sair da estação dela | R | estação | M |

> Nota em USR-005: pertencer ao grupo `docker` equivale a ter root. Separar o `deploy-user` é
> uma separação de responsabilidade, não uma barreira de segurança.

Ficam fora de `USR`, porque pertencem a outra área: SSH só por chave (BASE-001), root e conta
do provedor bloqueados (BASE-002 e BASE-003) e SSH só pela VPN (FW-004).

#### `FW`: exposição e firewall (ADR-0011)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| FW-001 | O tráfego de entrada e o roteado **DEVEM** ser negados por padrão; a saída é permitida | R | todos os nós | A |
| FW-002 | Da internet, um nó web **DEVE** aceitar só 80/tcp, 443/tcp e a porta do WireGuard | R | web | A |
| FW-003 | Da internet, nós db e backup **DEVEM** aceitar só a porta do WireGuard | R | db, backup | A |
| FW-004 | O SSH **DEVE** aceitar conexões só pela `sivn0` e só de estações declaradas; nos nós db, o `backup-user` aceita só os nós backup | R | todos os nós | A |
| FW-005 | Uma porta publicada por contêiner num nó web **NÃO DEVE** ser alcançável da internet, exceto 80/tcp e 443/tcp | R | web | A |
| FW-006 | As portas de banco **DEVEM** ser declaradas por serviço no arquivo (nome, porta, protocolo, papéis de origem) | C | arquivo de definição | A |
| FW-007 | Uma porta de banco **DEVE** aceitar conexões só pela `sivn0` e só dos papéis declarados para ela | R | db | A |
| FW-008 | As estações **NÃO DEVEM** alcançar portas de banco diretamente, exceto quando o serviço declara essa abertura de forma explícita | R | db | A |
| FW-009 | Pela `sivn0`, um nó **NÃO DEVE** aceitar conexões além das previstas nesta área | R | todos os nós | A |
| FW-010 | As regras de firewall **DEVEM** continuar valendo após reiniciar o nó e o Docker | R | todos os nós | A |
| FW-011 | O firewall do provedor, quando existir, **DEVERIA** espelhar FW-002 e FW-003 | R | todos os nós | M |

#### `BKP`: backup e restauração (ADR-0017)

| ID | Regra | T | Aplica-se a | Ver. |
|---|---|---|---|---|
| BKP-001 | Os backups **DEVEM** ficar em `/backups/{app}/{banco}/{daily,weekly,monthly,yearly}/` | C | db | A |
| BKP-002 **(nova)** | O nome de cada arquivo **DEVE** começar pelo nome do banco seguido da data e hora UTC no formato `AAAAMMDDTHHMMSSZ` (por exemplo, `orders-20261207T031500Z.dump.gz`) | C | db | A |
| BKP-003 | Um arquivo **DEVE** ser escrito com o sufixo `.partial` e renomeado só ao terminar; depois disso, **NÃO DEVE** ser alterado | C | db | A |
| BKP-004 | Cada arquivo **DEVE** ter ao lado um `.sha256` com o hash dele | C | db | A |
| BKP-005 | O `backup-user` **DEVE** conseguir ler e **NÃO DEVE** conseguir alterar os arquivos de backup | R | db | A |
| BKP-006 | Cada banco **DEVE** seguir um perfil: A (snapshot completo e autossuficiente) ou B (cadeia incremental com logs contínuos) | C | db | M |
| BKP-007 | O nó backup **DEVE** buscar os backups (pull); os nós db **NÃO DEVEM** conseguir escrever no nó backup | R | db, backup | A |
| BKP-008 | A retenção **DEVE** ser declarada por nível; o padrão é 7 diários, 5 semanais, 12 mensais e 5 anuais | C | arquivo de definição | A |
| BKP-009 | O nó backup **DEVE** reter, em cada nível, igual ou mais que os nós db | C | arquivo de definição | A |
| BKP-010 | **DEVE** existir uma cópia externa dos backups, fora das VPS da rede | R | rede | A |
| BKP-011 | O destino da cópia externa **DEVERIA** ser só-acréscimo | R | rede | M |
| BKP-012 | O nó backup **DEVE** verificar a integridade (pelo `.sha256`) e o atraso de cada banco e registrar o resultado em log | R | backup | A |
| BKP-013 **(nova)** | A cópia externa **DEVE** ser verificada (`restic check`) pelo menos uma vez por semana | R | backup | A |
| BKP-014 **(nova)** | A restauração **DEVE** ser testada pelo menos a cada 3 meses, em instância descartável, com registro de data, duração e responsável | R | rede | M |

### 7. O que não virou regra

- **Configurações geradas pelo ferramental, nunca editadas à mão** (ADR-0008, item 6): é uma
  regra de uso do `hibex-sivn`, não do nó. STACK-007 cobre o resultado: o nó corresponde ao
  arquivo.
- **Bancos publicados só no endereço da VPN** (ADR-0012, item 4): coberto por FW-007, que é o
  resultado.
- **Mínimo de 3 VPS**: é consequência de ROLE-001 e ROLE-002; aparece como nota.
- **Exemplos de backup por tecnologia** (ADR-0017, item 2): são guias, não regras.

### 8. Um bloco `/24` por papel, com o limite explícito

Durante a implementação, avaliamos dar a cada papel uma faixa de terceiros octetos (por
exemplo, 10 a 19 para web), para passar de 254 nós por papel. **Mantivemos um `/24` por papel**:

- o limite real de escala é a malha completa e o `apply` em todos os nós, não o endereço;
- uma faixa de dezenas não forma um bloco CIDR único e deixaria as regras de firewall menos
  legíveis;
- os terceiros octetos de `4` em diante continuam reservados para uma expansão futura.

O limite passa a ser explícito na abertura de `addressing.md`, como escolha de escala pequena e
simples. A declaração de foco e escala do produto vai para a visão e para uma ADR na mudança
seguinte (`web-positioning`).

## Risks / Trade-offs

- [Regras de resultado são mais difíceis de verificar que as de mecanismo] → as
  especificações do ferramental dizem como verificar cada uma; uma regra que se mostrar
  inverificável vira **manual** numa versão 0.x.
- [Detalhar a norma antes de existir ferramental pode gerar regras impraticáveis] → antes da
  1.0, texto e força podem mudar numa versão minor; só os IDs são permanentes.
- [As regras marcadas com (nova) são decisões novas tomadas no design] → todos aparecem neste rascunho para revisão
  antes da implementação.
- [Temas que atravessam áreas, como o SSH, podem gerar regras duplicadas] → critério da
  Decisão 5 e remissão por ID.

## Migration Plan

Não há migração: nada consome a norma ainda. A mudança é só documentação, entra por pull
request e é desfeita revertendo o commit.
