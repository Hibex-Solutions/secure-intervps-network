# Secure Inter-VPS Network (SIVN) — Visão do produto

> **A Unified Infrastructure & Deployment Network Standard for Web Software**

| | |
|---|---|
| **Situação** | Rascunho aceito para orientar as primeiras especificações |
| **Data** | 2026-12-06 |
| **Versão-alvo** | SIVN 1.0 |
| **Repositório** | `Hibex-Solutions/secure-intervps-network` (público, open source) |
| **Site** | <https://vpsnetwork.hibex.co> |

Este documento reúne a ideia, os princípios e as decisões tomadas até aqui. Ele é o ponto de
partida das especificações (OpenSpec) e da norma (`docs/standards/`). Quando uma especificação
ou a norma detalhar um ponto, o detalhe vale mais que este texto; quando contradisser uma
decisão daqui, a decisão deve ser revista de forma explícita, não esquecida.

O rascunho interno *HBX-INF-001 — Guia de implantação: rede privada WireGuard para 3 VPS*
(v1.4, não testado) serviu de material de consulta. Ele não é fonte da verdade: o que foi
aproveitado dele está escrito aqui.

---

## 1. Em uma frase

O SIVN é um **padrão aberto, verificável e independente de provedor** para pôr **software
web** no ar em algumas VPS comuns, ligadas por uma **rede privada segura** entre elas: deploy
com o Kamal, **ferramentas que diagnosticam e aplicam** o padrão em cada servidor e
**documentação versionada** que ensina e justifica cada escolha. Ele foi feito para equipes e
infraestruturas **pequenas**, e por isso escolhe ser simples.

## 2. O problema

VPS é a forma mais barata de colocar software profissional no ar, e há provedores no mundo
todo. Todos entregam mais ou menos a mesma coisa: um host com IP público e SSH de root. O resto
**varia de provedor para provedor**: imagem do sistema, usuário padrão, firewall ligado ou
desligado, rede privada disponível ou não, regras de nuvem com nomes diferentes.

Uma pequena equipe que quer operar alguns servidores com segurança acaba:

- configurando cada servidor à mão, cada vez de um jeito;
- expondo SSH e bancos de dados à internet "só até terminar a configuração";
- dependendo da rede privada de um provedor específico, o que a prende a ele;
- descobrindo tarde que o Docker publica portas **por cima** do firewall do sistema;
- tendo backup que nunca foi restaurado, guardado na mesma máquina do banco;
- sem saber dizer, num dia qualquer, se um servidor ainda está configurado como deveria.

Não falta tecnologia: WireGuard, UFW, Docker e Kamal resolvem cada parte. **Falta um padrão
que junte as partes, diga como cada servidor deve estar e permita verificar isso.**

## 3. Para quem

**Pequenas equipes de desenvolvimento de software profissional** que:

- implantam os próprios **sistemas web** (sites, aplicações e APIs) em poucas VPS (de 3 a
  algumas dezenas);
- querem custo baixo e liberdade de provedor;
- não têm, ou não querem ter, uma equipe dedicada de infraestrutura;
- querem operar com boas práticas de segurança **desde o primeiro dia**, não depois do
  primeiro incidente.

Não é para quem já usa Kubernetes gerenciado, nuvem pública com serviços gerenciados
(bancos, balanceadores, VPC) ou precisa de alta disponibilidade multi-região.

### Pequeno e simples, por escolha

O SIVN atende **uma faixa pequena** de propósito. Até 254 nós por papel, malha completa e
configuração aplicada nó a nó são limites aceitos em troca de um modelo que uma equipe pequena
consegue entender, conferir e operar sozinha. Alguns endereços ficam sem uso, e isso também é
proposital: o papel se lê no próprio IP.

Uma equipe ou uma infraestrutura que cresça muito além disso já está numa escala em que outros
modelos servem melhor, como um orquestrador, a rede gerenciada de uma nuvem ou uma VPN com
roteamento. O SIVN não tenta competir com eles: ele é um modelo **seguro, mais simples e
menor** ([ADR-0023](../adrs/0023-web-focus-and-small-scale.md)).

## 4. A promessa

Quem adota o SIVN:

1. contrata **no mínimo 3 VPS** (web, db e backup) no provedor que preferir;
2. inicializa um **repositório Git de infraestrutura** com um comando;
3. descreve a rede num **único arquivo** (`sivn-network.toml`) com a ajuda de um assistente;
4. segue um **roteiro** (runbook) para preparar cada VPS;

e ao final tem:

- uma **rede privada cifrada em malha** entre todas as VPS e as estações dos operadores;
- **nada além de HTTP/HTTPS exposto** ao público, e só nos nós web;
- SSH, deploy e acesso aos bancos **somente pela VPN**;
- usuários com **papéis separados** (administração, deploy, backup);
- **backups centralizados** fora das máquinas de banco, com retenção e cópia externa;
- um comando que responde, a qualquer momento: **"este servidor está conforme o SIVN 1.0?"**;
- runbooks para **adicionar e remover nós**, **entrada e saída de pessoas**, **restauração** e
  **recuperação de desastres**.

Pronto para o `kamal setup` do primeiro sistema.

## 5. O que o SIVN é: três camadas

```
+------------------------------------------------------------------+
|                    SECURE INTER-VPS NETWORK                      |
+------------------------------------------------------------------+
|                                                                  |
|  1. A NORMA                     o que um nó DEVE ser             |
|     docs/standards/             papéis, endereçamento, usuários, |
|                                 exposição, backup, retenção      |
|                                 regras com ID: SIVN-FW-004       |
|                                                                  |
|  2. O FERRAMENTAL               verifica e aplica a norma        |
|     hibex-sivn                  assistente na estação;           |
|                                 diagnose / apply no nó           |
|                                                                  |
|  3. A NARRATIVA                 ensina e convence                |
|     vpsnetwork.hibex.co         site do produto + documentação,  |
|                                 diagramas, guias, runbooks, ADRs |
|                                                                  |
+------------------------------------------------------------------+
```

Cada camada depende da anterior. A norma é o produto; o ferramental torna a norma verificável;
a narrativa torna a norma compreensível.

## 6. Princípios

1. **Verificável, não só descrito.** Toda regra da norma que pode ser verificada numa máquina é
   verificada pelo `hibex-sivn diagnose`, que cita o ID da regra e o link da documentação da
   versão em uso.
2. **O arquivo é a verdade.** O `sivn-network.toml` descreve a rede inteira. O que não está nele
   não deveria existir nos nós (peers, operadores, regras de firewall), e o ferramental converge
   os nós para ele.
3. **Nada exposto por padrão.** Só HTTP/HTTPS nos nós web e a porta do WireGuard ficam abertos
   à internet. Todo o resto passa pela VPN, e dentro da VPN só passam os fluxos que a norma
   permite entre papéis.
4. **Independente de provedor.** Nada depende de rede privada, firewall ou API de um provedor.
   O firewall do provedor, quando existe, é uma camada extra, não a principal.
5. **Sem pré-setup.** Os nós partem do que o Ubuntu Server 26.04 entrega pronto. O ferramental
   usa Python 3 e a biblioteca padrão; o que mais for preciso, ele mesmo instala com `apt`.
6. **Seguro contra o próprio operador.** Passos irreversíveis (fechar o SSH público, remover um
   nó, remover um administrador) têm travas: pré-checagens, confirmação explícita e caminho de
   volta.
7. **Estável por versão.** Quem adota a versão 1.0 continua tendo, para sempre, a documentação,
   os scripts e o instalador da 1.0 funcionando, mesmo depois da 2.0.
8. **Legível por pessoas.** Arquivos de definição e scripts seguem os padrões de formatação da
   comunidade de cada ecossistema. Um operador deve conseguir ler o que o script vai fazer.
9. **Backup só conta depois de restaurado.** Backup sem teste de restauração não é considerado
   backup pela norma.

## 7. A pilha imposta

| Camada | Escolha | Por quê, em resumo |
|---|---|---|
| Sistema operacional | **Ubuntu Server 26.04 LTS** | Disponível em praticamente todo provedor; LTS; traz Python 3, OpenSSH e UFW |
| Rede overlay | **WireGuard**, em malha completa | Cifrado, simples, no kernel, sem servidor central |
| Firewall | **UFW** (+ travas na cadeia `DOCKER-USER`) | Nativo do Ubuntu, legível; as travas cobrem as portas que o Docker publica por fora do UFW |
| Execução | **Docker** | Isola as aplicações e é o que o Kamal usa |
| Deploy | **Kamal** | Deploy sem orquestrador pesado, via SSH, com proxy e TLS |
| Ferramental | **Python 3** (só biblioteca padrão nos nós) + **TOML** | Já presente no Ubuntu; `tomllib` na biblioteca padrão; formato legível com comentários |
| Cópia externa de backup | **restic** | Snapshots cifrados, verificação, retenção e modo só-acréscimo, com qualquer destino |

Cada escolha terá uma ADR própria em `docs/adrs/`, com as alternativas descartadas.

## 8. Conceitos

### 8.1 Nós e papéis

Todo host da rede é um **nó**, e todo nó é um **peer WireGuard**. Além disso, cada nó tem
**exatamente um papel** na v1:

| Papel | O que faz |
|---|---|
| **web** | Roda as aplicações (via Kamal) e é o único que atende o público, em 80/443 |
| **db** | Roda os bancos de dados. Gera os backups locais de cada banco |
| **backup** | Busca os backups dos nós db, guarda de forma centralizada, aplica a retenção e faz a cópia externa |

A **configuração mínima é de 3 VPS**, uma por papel. Pode haver mais de um nó de cada papel.
Juntar papéis no mesmo host (por exemplo, web e db) desfaria o isolamento que é o argumento
central do padrão e não é permitido na v1.

```
                        internet
                           |
                    80/443 |
                           v
   +----------+      +----------+      +----------+
   | backup   |      |   web    |      |    db    |
   | 10.50.3.1|<---->| 10.50.1.1|<---->| 10.50.2.1|
   +----------+      +----------+      +----------+
        ^   \______________________________/  ^
        |          malha WireGuard (sivn0)    |
        +-------------------------------------+
                           ^
                           |  cada operador é peer de TODOS os nós
                     [ estações dos operadores ]
                        172.16.1.x
```

### 8.2 Malha completa

Não existe hub. **Cada nó é peer de todos os outros nós, e cada estação de operador é peer de
todos os nós.**

- Se um nó cair, os demais continuam alcançáveis, pelos operadores e entre si.
- Nenhum nó encaminha o tráfego da malha para outros peers nem para fora dele: nenhum nó é
  roteador ([ADR-0022](../adrs/0022-forwarding-with-docker.md)).
- **O `AllowedIPs` funciona como autenticação de origem.** O nó db aceita o nó web apenas como
  `10.50.1.1/32`. Um nó web comprometido **não consegue se passar por um operador**
  (`172.16.x`), então regras como "SSH só a partir de operadores" valem de fato, e o movimento
  lateral fica limitado aos fluxos que a norma permite.
- Custo aceito: a porta do WireGuard (51820/udp, configurável) fica aberta à internet em todos
  os nós, porque operadores têm IP dinâmico. O WireGuard não responde a pacotes não
  autenticados.
- Acrescentar um operador ou um nó exige atualizar todos os nós. Como as configurações são
  geradas a partir do arquivo de definição, isso é um `apply` em cada nó, não trabalho manual.

A interface se chama **`sivn0`**, para não colidir com outras VPNs do usuário e para deixar
claro, no `ip a`, de onde ela veio.

### 8.3 Endereçamento

O papel de um endereço **se lê no próprio IP**: o terceiro octeto indica o papel.

```
 WORKLOADS (VPS)   10.50.0.0/16          OPERADORES   172.16.0.0/16
 -------------------------------         ----------------------------
 10.50.0.x   reservado                   172.16.0.x   reservado
 10.50.1.x   web                         172.16.1.x   pessoas
 10.50.2.x   db                          172.16.2.x   automação (CI)
 10.50.3.x   backup
 10.50.4.x+  papéis futuros
```

- `10.50.2.7` é, sem consultar nada, um nó db; `172.16.1.4` é uma pessoa.
- Até 254 nós por papel.
- Os operadores ficam em `172.16.x` porque o Docker usa por padrão as faixas de `172.17` a
  `172.31` e `192.168`.
- **A estrutura é a norma; a base é configurável.** `10.50` e `172.16` são valores padrão no
  arquivo de definição e podem ser trocados se colidirem com a rede do provedor ou com outra
  VPN da equipe.

### 8.4 Usuários

| Usuário | Onde | Função | Acesso |
|---|---|---|---|
| `admin-user` | todos os nós | Conta de **emergência e de bootstrap**. Chave guardada no cofre da equipe | sudo; SSH só pela VPN, só a partir de operadores |
| `admin-<nome>` | todos os nós | Uma conta **por pessoa** administradora (ex.: `admin-maria`), gerada a partir dos operadores declarados | sudo; SSH só pela VPN, só a partir de operadores |
| `deploy-user` | nós web e db | **Exclusivo para deploy** (Kamal) | grupo `docker`, sem sudo; SSH só pela VPN |
| `backup-user` | nós db | Leitura dos backups pelo nó backup | `rrsync` somente leitura, só a partir do IP do nó backup, sem shell |
| `root` e o usuário padrão do provedor (`ubuntu` etc.) | todos | — | login bloqueado depois do bootstrap |

Contas individuais existem para que se saiba quem fez o quê e para que o desligamento de uma
pessoa remova o acesso dela de verdade.

A norma declara abertamente: **pertencer ao grupo `docker` equivale a ter root.** Separar o
`deploy-user` dos administradores é uma separação de responsabilidade, não uma barreira de
segurança.

### 8.5 Exposição e firewall

```
                     ABERTO À INTERNET            ABERTO SÓ PELA VPN
 +--------+  -----------------------------   ------------------------------------
 | web    |  80/tcp, 443/tcp, 51820/udp       22 (operadores)
 | db     |  51820/udp                        22 (operadores)
 |        |                                   22 (backup-user, só do nó backup)
 |        |                                   portas dos bancos (só dos papéis
 |        |                                     declarados em cada serviço)
 | backup |  51820/udp                        22 (operadores)
 +--------+
```

- **Política padrão:** negar tudo o que entra e tudo o que seria roteado; permitir a saída.
- **O Docker contorna o UFW.** Portas publicadas por contêineres não passam pelas regras de
  entrada do UFW. Por isso a norma exige **travas na cadeia `DOCKER-USER`**: nos nós web, só
  80/443 chegam aos contêineres a partir da internet; nos nós db, cada porta de banco só aceita
  as origens declaradas.
- **Portas de banco são declaradas por serviço** no arquivo de definição (nome, porta, papéis
  que acessam). O assistente oferece um catálogo (PostgreSQL 5432, MySQL 3306, MongoDB 27017…)
  como atalho.
- **Operadores não acessam portas de banco diretamente por padrão:** usam túnel SSH
  (`ssh -L`). A abertura direta é opcional e explícita, serviço a serviço.
- O firewall do provedor, se existir, deve espelhar a coluna "aberto à internet". É uma camada
  extra; a norma não depende dele.

### 8.6 Backup, retenção e recuperação

```
 [nó db]   cada aplicação gera os backups dos seus bancos
           /backups/{app}/{banco}/{daily,weekly,monthly,yearly}/
           arquivos imutáveis: .partial -> renomeia -> .sha256
              ^
              | pull (rsync somente leitura, backup-user, só pela VPN)
              |
 [nó backup]  /backups centralizado
              check  (integridade pelo .sha256 e atraso)
              prune  (retenção)
              |
              v
 [destino externo]  restic: snapshots cifrados, de preferência só-acréscimo
                    (qualquer backend: S3, B2, SFTP, rclone...)
```

- **Contrato com as aplicações:** a rotina que gera o backup é de cada aplicação, mas o formato
  (pastas, nomes com data/hora UTC, arquivos imutáveis, `.partial`, `.sha256`, permissões) é da
  norma.
- **Dois perfis:** **A**, snapshot completo e autossuficiente (simples; perda de até um dia);
  **B**, cadeia incremental com logs contínuos (bases grandes ou perda de minutos). A norma
  traz exemplos por tecnologia.
- **Retenção padrão:** 7 diários, 5 semanais, 12 mensais e 5 anuais. O nó backup retém sempre
  **igual ou mais** que o nó db, senão o pull traz de volta o que foi apagado.
- **3-2-1:** pelo menos três cópias, uma delas fora das VPS. O destino externo é escolha do
  usuário. O modo só-acréscimo é recomendado para que um nó backup comprometido não consiga
  apagar a cópia externa.
- **Restauração testada:** runbook de restauração e de recuperação de desastres, com teste
  periódico em instância descartável e registro de data, duração e responsável.
- **Fora da v1:** alerta ativo de falha de backup. Na v1, a verificação registra em log.

## 9. O arquivo de definição

Um **único arquivo**, `sivn-network.toml`, descreve a rede inteira: rede, nós, serviços e
operadores. A mesma cópia vai para todos os nós; cada nó se identifica pelo hostname ou pela
opção `--node`.

O formato exato está no esquema
[`eng/schemas/sivn-network.schema.json`](../../eng/schemas/sivn-network.schema.json), e um
exemplo comentado, em
[`eng/templates/sivn-network.example.toml`](../../eng/templates/sivn-network.example.toml). Os
dois são a referência; o resumo abaixo só mostra a forma:

```toml
standard = "0.1"

[network]
name          = "acme-prod"
workload_cidr = "10.50.0.0/16"
operator_cidr = "172.16.0.0/16"
wg_port       = 51820

[nodes.web-01]
description   = "Aplicações web"
role          = "web"
public_ip     = "203.0.113.10"
vpn_ip        = "10.50.1.1"
wg_public_key = "..."

[nodes.db-01]
description   = "PostgreSQL principal"
role          = "db"
public_ip     = "203.0.113.20"
vpn_ip        = "10.50.2.1"
wg_public_key = "..."

  [[nodes.db-01.services]]
  name        = "postgres"
  port        = 5432
  allow_roles = ["web"]

[nodes.backup-01]
description   = "Central de backups"
role          = "backup"
public_ip     = "203.0.113.30"
vpn_ip        = "10.50.3.1"
wg_public_key = "..."

[operators.maria]
kind          = "person"
vpn_ip        = "172.16.1.1"
wg_public_key = "..."
```

- Tabelas com chave (`[nodes.db-01]`): o próprio TOML recusa nomes duplicados.
- Um **JSON Schema** valida a estrutura do arquivo antes de qualquer ação, e as regras da norma
  que dependem só do arquivo são verificadas em seguida
  ([ADR-0024](../adrs/0024-definition-file-validation.md)). O nome da interface não aparece no
  arquivo: é sempre `sivn0` (SIVN-WG-001).
- **Chaves públicas ficam no arquivo** (chave pública não é segredo). **Chaves privadas nunca**:
  são geradas no próprio nó ou na própria estação e não saem de lá.

## 10. O ferramental: `hibex-sivn`

Um CLI em Python 3, usando só a biblioteca padrão nos nós.

| Onde roda | Comando | O que faz |
|---|---|---|
| Estação | `hibex-sivn init` | Assistente que monta o `sivn-network.toml` |
| Estação | `hibex-sivn validate` | Valida o arquivo contra o esquema e as regras da norma |
| Nó | `hibex-sivn diagnose` | Compara o nó com a norma e o arquivo; relatório por regra (ID + link) |
| Nó | `hibex-sivn apply` | Leva o nó ao estado esperado, em fases |

Os nomes exatos dos comandos e as opções serão definidos na especificação do ferramental.

### Diagnosticar e aplicar

```
 diagnose  -->  relatório: OK / FALHA / AVISO por regra (SIVN-...)
    |
    v
 apply     -->  mostra o plano, pede confirmação, aplica
    |
    v
 diagnose  -->  "db-01: CONFORME ao SIVN 1.0"
```

Um `diagnose` num nó já configurado termina com a conclusão de que ele está conforme.

### Fases do `apply`

```
 fase 1: bootstrap   pacotes, usuários, SSH só por chave, gera a chave WireGuard
          |          e imprime a chave pública
          v          (o operador põe as chaves no sivn-network.toml e redistribui)
 fase 2: network     sivn0, UFW e travas do Docker, com o SSH público AINDA aberto
          |
          v          (diagnose confirma: SSH pela VPN funciona)
 fase 3: lockdown    fecha o SSH público  <-- irreversível; protegido por travas
```

As fases existem porque cada nó precisa das chaves públicas de todos os outros, e a chave
privada nasce no próprio nó.

### Convergência e travas

- O `apply` **remove** o que não está no arquivo: peers antigos, operadores desligados, regras
  sobrando. Sem isso, remover um nó ou uma pessoa deixa acesso pendurado.
- A remoção de contas de administrador é **avisada pelo `diagnose` e só executada com
  confirmação explícita**, para que um erro no arquivo não tranque a equipe para fora.
- O fechamento do SSH público só acontece depois de verificado o acesso pela VPN, com caminho de
  volta (por exemplo, reversão automática se não houver confirmação).

### Onde fica no nó

| O quê | Caminho |
|---|---|
| Ferramenta | `/opt/hibex-sivn/` |
| Definição | `/etc/hibex-sivn/sivn-network.toml` |
| Estado | `/var/lib/hibex-sivn/` |
| Logs | `/var/log/hibex-sivn/` |
| Unidades systemd | `hibex-sivn-*.service` |

**Convenção de nomes:** `hibex-sivn` nomeia o que se instala numa máquina (CLI, pacote Python
`hibex_sivn`, caminhos, unidades systemd). `sivn` é o vocabulário da norma (o arquivo
`sivn-network.toml`, os IDs `SIVN-*`, a interface `sivn0`).

## 11. A jornada do dia 1

```
 1. Contrata 3 VPS            Ubuntu Server 26.04, IP público, SSH de root
          |
 2. Estação do operador       curl -fsSL https://vpsnetwork.hibex.co/install.sh | sh
          |                   -> inicializa o repositório de infra
          |                   hibex-sivn init  -> sivn-network.toml
          |
 3. Em cada VPS (runbook)     copia a ferramenta e a definição para os caminhos padrão
          |                   hibex-sivn diagnose
          |                   hibex-sivn apply   (fase bootstrap) -> chave pública
          |
 4. Estação                   cola as chaves públicas no arquivo; commit
          |
 5. Em cada VPS               hibex-sivn apply   (fase network)
          |                   valida a malha e o SSH pela VPN
          |                   hibex-sivn apply   (fase lockdown)
          |                   hibex-sivn diagnose  -> CONFORME
          |
 6. Pronto                    kamal setup do primeiro sistema
```

## 12. Ciclo de vida da rede

Cada operação tem um runbook com pré-requisitos, passos e verificação.

```
 ADICIONAR NÓ         provisiona -> bootstrap -> chave pública no arquivo -> commit
                      -> apply em TODOS os nós -> diagnose em todos = CONFORME

 REMOVER NÓ           pré-checagens por papel:
                        db:  backup final disparado -> puxado pelo nó backup
                             -> .sha256 conferido no centralizador -> idade dentro do limite
                             -> (recomendado) restauração de teste
                        web: retirado do deploy do Kamal e do DNS
                      -> remove do arquivo -> apply em todos -> verifica que sumiu
                      -> destrói a VPS

 ENTRADA DE OPERADOR  peer + admin-<nome> em todos os nós
 SAÍDA DE OPERADOR    remove peer + admin-<nome> de todos os nós   <-- caso crítico

 SUBSTITUIR NÓ (DR)   remover + adicionar com o mesmo papel e IP + restaurar
 ATUALIZAR O SIVN     de uma versão para outra: runbook de migração por versão
```

**Remover um nó db nunca acontece sem a garantia de que os backups dele já estão no
centralizador**, íntegros e recentes.

Depois do dia 1, a definição atualizada é levada aos nós pelo próprio runbook, pela VPN.
Automatizar essa distribuição a partir da estação é uma evolução possível, não um requisito da
v1.

## 13. A estação do operador

| Estação | Suporte | Observação |
|---|---|---|
| Linux (x86_64, arm64) | oficial | |
| macOS (versões recentes) | oficial | Python ≥ 3.11 fora do sistema (Homebrew, mise ou python.org) |
| Windows | via **WSL2** | WireGuard **dentro** do WSL2; o Windows é só o hardware |
| Windows nativo | fora da v1 | Pode ser reavaliado no futuro |

**Pré-requisitos:** Git, cliente OpenSSH, WireGuard (`wireguard-tools`), **Python ≥ 3.11**
(por causa do `tomllib`) e, para deploy, Kamal (instalado pela gem Ruby, como recomenda a
documentação do Kamal) e Docker. O `install.sh` confere os pré-requisitos e diz o que falta.

**Por que Windows só via WSL2:** o Kamal não tem suporte documentado no Windows nativo; o
ferramental conta com permissões POSIX (`chmod 600` nas chaves), quebras de linha LF e o
OpenSSH com `ssh-agent` no comportamento Unix; e um único tipo de ambiente mantém os runbooks
com um caminho só. A justificativa completa vai numa ADR.

**Por que WireGuard dentro do WSL2:** assim a estação Windows é igual a uma estação Linux:
mesmo runbook, mesmo `hibex-sivn`, mesmo formato de chave. O WireGuard no Windows hospedeiro
não é suportado (o ferramental não conseguiria gerenciar nem diagnosticar o túnel).

**macOS:** o script de instalação usa POSIX `sh` portável (ferramentas BSD e GNU diferem), e o
guia de Kamal orienta sobre arquitetura (Mac arm64 × VPS amd64: `builder.arch: amd64`,
emulação local ou builder remoto).

## 14. O repositório de infraestrutura do usuário

Cada equipe que adota o SIVN mantém um repositório Git próprio com a definição da sua rede.

```
acme-infra/
|-- sivn-network.toml   nós, papéis, IPs, chaves públicas, serviços, operadores
|-- sivn.lock           versão exata do SIVN em uso + checksums
|-- .hibex-sivn/        ferramental da versão do lock (copiado pelo instalador)
|-- docs/               registro de operações (nós adicionados, restaurações testadas...)
`-- .gitignore          bloqueia chaves privadas e segredos
```

- **Nunca vão para o repositório:** chaves privadas, senhas de cifragem do backup, credenciais
  de registry e outros segredos. Eles ficam num cofre da equipe ou nos mecanismos de segredo
  do Kamal.
- **A norma recomenda que o repositório nunca seja público.** O arquivo revela IPs públicos e a
  topologia da rede. A decisão e a responsabilidade são da equipe que adota o SIVN; a norma
  deixa isso explícito.

## 15. Versões e distribuição

- **Uma versão semver** para tudo: norma, ferramental e formato do arquivo de definição. A
  versão major muda quando a norma ou o formato do arquivo deixam de ser compatíveis.
- **`main` é a próxima versão**, instável. Cada release é marcada com uma tag e publicada como
  release no GitHub, com o pacote do ferramental, os templates e o `.sha256`.
- **Documentação por versão X.Y; scripts por tag exata.** Uma correção 1.0.1 atualiza a
  documentação da 1.0; o instalador da 1.0 pega a 1.0.x mais recente e grava a versão exata no
  `sivn.lock`.

```
 curl -fsSL https://vpsnetwork.hibex.co/install.sh | sh        a versão mais recente
 curl -fsSL https://vpsnetwork.hibex.co/v1.0/install.sh | sh   sempre a linha 1.0
        |
        `-- baixa github.com/Hibex-Solutions/secure-intervps-network/
                  releases/download/v1.0.x/...  e confere o .sha256
```

## 16. O site

**<https://vpsnetwork.hibex.co>**: página do produto e documentação no mesmo site, publicado no
**GitHub Pages**.

```
 push na main    --> build --> gh-pages:/dev/        (próxima versão)
 release vX.Y.Z  --> build --> gh-pages:/vX.Y/       (escrito na release; patches atualizam)
                               gh-pages:/latest/     (cópia da release mais recente)
                               gh-pages:/            (página do produto)
                               gh-pages:/install.sh, /versions.json
 versões antigas --> nunca reescritas por releases de outras linhas
```

- **`docs/` é a fonte**: Markdown simples, legível também no GitHub, sem sintaxe de gerador.
- **Diagramas são SVG prontos** em `docs/assets/diagrams/`, gerados a partir de fontes em
  `eng/diagrams/`. A visão geral e cada conceito (malha, endereçamento, exposição, backup,
  jornada, ciclo de vida, fases do `apply`) ganham o seu diagrama.
- **Gerador próprio em Python** (`eng/site/`, com `markdown-it-py` só no build), com templates
  feitos no design system. **Busca** com Pagefind, gerada depois do build.
- **Destaque na home para os controles ISO:** a página do produto destaca o guia
  [Como as regras do SIVN ajudam a implementar controles da ISO/IEC 27001](../guides/iso-controls.md),
  porque ele pesa na decisão de quem adota o padrão
  ([ADR-0026](../adrs/0026-iso-controls-mapping.md)).
- **Seletor de versão** lido de `versions.json`. O GitHub Pages não faz redirecionamento: o
  `/latest/` é uma cópia.
- **Identidade visual:** o **design system da Hibex**, a mesma linguagem de
  design.enterprise.hibex.net e architecture.enterprise.hibex.net, na família de cor **Noite**
  (`night`). A navegação segue o design system (os três cantos, sem barra lateral): o menu do
  sistema lista as seções, cada seção tem uma página índice e cada página tem o "nesta página".
  O que faltar vira pedido ao design system, não um desvio local.

## 17. Este repositório

### Nome e apresentação no GitHub

- **Repositório:** `Hibex-Solutions/secure-intervps-network`
- **Nome:** Secure Inter-VPS Network (SIVN)
- **Subtítulo:** *A Unified Infrastructure & Deployment Network Standard for Web Software*
- **Descrição:** *An open, provider-agnostic standard and toolkit to run web software on a small, secure
  private network of VPSs — Ubuntu Server 26.04, WireGuard mesh, UFW, Docker and Kamal — with
  definition files, diagnose/apply tooling, runbooks and a backup policy.*
- **Topics:** `wireguard` `vps` `kamal` `docker` `ufw` `ubuntu` `infrastructure` `devops`
  `security` `standard` `web` `web-applications`

### Idioma

Nomes de arquivos e pastas **em inglês**; textos **em português do Brasil**. Identificadores no
código, em inglês.

### Estrutura

```
secure-intervps-network/
|-- README.md  LICENSE  NOTICE  CHANGELOG.md
|-- CONTRIBUTING.md  CODE_OF_CONDUCT.md  SECURITY.md  SUPPORT.md
|-- AGENTS.md                 instruções para agentes de IA
|-- CLAUDE.md                 só inclui o AGENTS.md (@AGENTS.md)
|-- .github/                  ISSUE_TEMPLATE/, PULL_REQUEST_TEMPLATE.md, workflows/, CODEOWNERS
|-- openspec/                 especificações e mudanças (como o produto é construído)
|-- docs/                     fonte do site: Markdown + SVG
|   |-- index.md              página do produto
|   |-- product/vision.md     este documento
|   |-- adrs/                 decisões, uma por arquivo
|   |-- standards/            a norma, com IDs SIVN-*
|   |-- guides/               conceitos e quickstart
|   |-- runbooks/             bootstrap, adicionar/remover nó, operadores, restauração, DR
|   |-- design-system/        registro da adoção do design system (aplicação e família)
|   `-- assets/diagrams/      SVGs gerados
|-- eng/
|   |-- hibex_sivn/           o CLI (Python)
|   |-- install/              install.sh
|   |-- templates/            sivn-network.example.toml, exemplos de Kamal e de backup
|   |-- schemas/              sivn-network.schema.json
|   |-- diagrams/             fontes dos diagramas
|   |-- site/                 gerador e templates do site
|   `-- tests/
`-- vendor/hibex/             cópia versionada do design system da Hibex
```

### Licenças

| O quê | Licença |
|---|---|
| Código (ferramental, instalador, gerador do site, templates) | **Apache-2.0** |
| Documentação (`docs/`) | **CC BY 4.0** |
| `vendor/hibex/` (design system e marca Hibex) | **Licença própria** (todos os direitos reservados; marca Hibex), fora da Apache-2.0 e declarada no `NOTICE`. As fontes e ícones mantêm as licenças originais (OFL, ISC) |

### Desenvolvido com IA

O projeto é desenvolvido com auxílio de IA (Claude Code). As instruções para agentes ficam no
`AGENTS.md`, padrão aberto lido por várias ferramentas; o `CLAUDE.md` apenas o inclui. O
trabalho é conduzido por especificações (OpenSpec); decisões são tomadas por pessoas.

## 18. Norma e especificações

```
 docs/standards/   O QUE um nó deve ser       para quem adota; normativo; versionado
                   regra com ID:  SIVN-FW-004  "O nó db NÃO DEVE ..."

 openspec/specs/   COMO o produto se comporta  ferramental, instalador, site
                   "o diagnose DEVE verificar SIVN-FW-004 e reportar ..."
```

- **Cada regra é escrita em um único lugar**, na norma. As especificações referenciam o ID e
  não repetem o texto.
- O `diagnose` mostra o ID e o link da documentação da versão em uso, por exemplo
  `https://vpsnetwork.hibex.co/v1.0/standards/firewall#sivn-fw-004`.
- Mudanças na norma também passam por mudanças do OpenSpec: a proposta altera a norma e as
  especificações afetadas juntas.
- A norma usa os termos da RFC 2119 em português (**DEVE**, **NÃO DEVE**, **DEVERIA**,
  **PODE**), com glossário próprio.

## 19. Fora do escopo da v1

- Provisionar VPS (criar máquinas pela API dos provedores). O SIVN começa com a VPS entregue.
- Windows nativo como estação.
- Mais de um papel por nó.
- Alerta ativo de falha de backup (a verificação registra em log).
- Alta disponibilidade e replicação de bancos.
- Endereçamento IPv6 na rede overlay.
- Restrição do tráfego de saída dos nós.
- Monitoramento e observabilidade.
- Orquestradores além do Kamal (Kubernetes, Swarm, Nomad).
- Gestão de segredos além da recomendação de um cofre.
- Serviços expostos à internet por protocolos que não sejam HTTP/HTTPS (e-mail, jogos, VPN para
  terceiros).
- Redes além da escala pequena: mais de 254 nós por papel ou de 254 estações por tipo, ou uma
  operação que exija mais que a malha completa e a configuração nó a nó
  ([ADR-0023](../adrs/0023-web-focus-and-small-scale.md)).

## 20. Riscos e pontos a validar

| Tema | O que validar |
|---|---|
| Docker no Ubuntu 26.04 | Backend de firewall do Docker (iptables ou nftables) e a existência da cadeia `DOCKER-USER`, da qual dependem as travas |
| Fechamento do SSH público | Trava e reversão automática que impeçam o operador de ficar trancado fora |
| WireGuard no WSL2 | Kernel com WireGuard, `wg-quick` via systemd, comportamento quando a VM do WSL2 desliga por ociosidade |
| Python nas estações | Python ≥ 3.11 no macOS e em distribuições Linux mais antigas |
| Firewalls de provedor | Provedores que já filtram portas, inclusive UDP, antes do UFW |
| restic só-acréscimo | Opções por tipo de destino (rest-server `--append-only`, object lock em S3) |
| Ubuntu 26.04 de fábrica | O que realmente vem instalado em imagens de provedores diferentes (Python, UFW, usuários) |

Cada ponto vira um spike na mudança que depender dele.

## 21. Próximos passos

Ordem sugerida de mudanças no OpenSpec:

1. **Fundação do repositório:** documentos de projeto open source, `AGENTS.md`/`CLAUDE.md`,
   licenças, `NOTICE`, estrutura de pastas, templates do GitHub e as primeiras ADRs (as decisões
   da seção 22).
2. **Norma v0:** `docs/standards/` com as regras e IDs de papéis, endereçamento, usuários,
   exposição e backup.
3. **Ferramental:** esquema do `sivn-network.toml`, `hibex-sivn validate`, `diagnose` e `apply`
   em fases, com os spikes da seção 20.
4. **Instalação e repositório do usuário:** `install.sh`, `hibex-sivn init`, `sivn.lock`,
   pré-requisitos da estação.
5. **Runbooks:** bootstrap, ciclo de vida, backup, restauração e recuperação de desastres.
6. **Site:** adoção do design system, gerador, diagramas, versões e publicação no GitHub Pages.

## 22. Registro de decisões

| # | Decisão | ADR |
|---|---|---|
| D1 | Rede em **malha completa**, sem hub: cada nó e cada estação de operador é peer de todos os nós; nenhum nó encaminha tráfego da malha; `AllowedIPs` como autenticação de origem | [0008](../adrs/0008-wireguard-full-mesh.md), [0022](../adrs/0022-forwarding-with-docker.md) |
| D2 | **TOML + Python 3**, só com a biblioteca padrão nos nós | [0014](../adrs/0014-python-and-toml.md) |
| D3 | Arquivo único de definição: **`sivn-network.toml`** | [0014](../adrs/0014-python-and-toml.md) |
| D4 | Nomes de arquivos e pastas **em inglês**; textos **em pt-BR** | [0002](../adrs/0002-language.md) |
| D5 | Scripts, templates, esquemas, diagramas e gerador do site em **`eng/`** | [0019](../adrs/0019-site.md) |
| D6 | Destino da cópia externa de backup **agnóstico** | [0017](../adrs/0017-backup.md) |
| D7 | Repositório de infra do usuário: a norma **recomenda que nunca seja público**; a responsabilidade é de quem adota | [0018](../adrs/0018-user-infrastructure-repository.md) |
| D8 | Instalação só por **`curl -fsSL https://vpsnetwork.hibex.co/install.sh \| sh`**, sem PowerShell | [0006](../adrs/0006-versioning-and-distribution.md) |
| D9 | Estações suportadas: **Linux e macOS** oficialmente; **Windows só via WSL2**; Python ≥ 3.11 | [0016](../adrs/0016-operator-workstations.md) |
| D10 | **Uma versão semver** para norma, ferramental e formato do arquivo; `main` é a próxima versão; releases imutáveis | [0006](../adrs/0006-versioning-and-distribution.md) |
| D11 | **Site e documentação versionados**, gerados a partir de `docs/` | [0019](../adrs/0019-site.md) |
| D12 | Norma em `docs/standards/` com IDs `SIVN-*`; especificações referenciam os IDs | [0004](../adrs/0004-standard-and-specs.md) |
| D13 | **Runbooks de ciclo de vida**: adicionar e remover nós (db só com backup conferido no centralizador), operadores, substituição, atualização de versão | [0018](../adrs/0018-user-infrastructure-repository.md) |
| D14 | Domínio **vpsnetwork.hibex.co** | [0019](../adrs/0019-site.md) |
| D15 | **Apache-2.0** para o código; **CC BY 4.0** para a documentação | [0005](../adrs/0005-licensing.md) |
| D16 | Alerta de falha de backup **fora da v1** | [0017](../adrs/0017-backup.md) |
| D17 | Site no **design system da Hibex**, família **Noite**, com **gerador próprio em Python** | [0019](../adrs/0019-site.md) |
| D18 | `vendor/hibex/` **versionado no repositório com licença própria**, fora da Apache-2.0, declarado no `NOTICE` | [0005](../adrs/0005-licensing.md) |
| D19 | Site publicado no **GitHub Pages**, com a branch `gh-pages` acumulando as versões | [0019](../adrs/0019-site.md) |
| D20 | WireGuard **dentro do WSL2** nas estações Windows | [0016](../adrs/0016-operator-workstations.md) |
| D21 | Endereçamento com **papel no terceiro octeto** (`10.50.1.x` web, `10.50.2.x` db, `10.50.3.x` backup; `172.16.1.x` pessoas, `172.16.2.x` CI), base configurável; interface **`sivn0`**; porta **51820/udp** configurável | [0009](../adrs/0009-addressing.md) |
| D22 | **Um papel por nó** na v1; mínimo de 3 VPS | [0010](../adrs/0010-one-role-per-node.md) |
| D23 | Portas de banco **declaradas por serviço** no arquivo; operadores acessam bancos **por túnel SSH** por padrão | [0011](../adrs/0011-firewall-and-exposure.md) |
| D24 | **`admin-user`** de emergência e bootstrap + **`admin-<nome>`** por pessoa | [0013](../adrs/0013-users-and-access.md) |
| D25 | CLI **`hibex-sivn`**; caminhos FHS (`/opt`, `/etc`, `/var/lib`, `/var/log` com `hibex-sivn`); `hibex-sivn` nomeia o que se instala, `sivn` é o vocabulário da norma | [0015](../adrs/0015-naming-and-paths.md) |
| D26 | Cópia externa de backup com **restic**, modo só-acréscimo recomendado | [0017](../adrs/0017-backup.md) |
| D27 | Navegação do site **segue o design system** (três cantos, sem barra lateral); o que faltar vira pedido ao design system | [0019](../adrs/0019-site.md) |
| D28 | Foco em **software web**, **equipes e infraestrutura pequenas** e **simplicidade deliberada**; o foco aparece no subtítulo, não no nome | [0023](../adrs/0023-web-focus-and-small-scale.md) |
