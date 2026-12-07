# Design

## Context

- O ferramental já tem o `validate`, com a estrutura de pacote, os testes e a CI da
  [ADR-0025](../../../docs/adrs/0025-engineering-conventions.md). O `facts` entra no mesmo
  pacote, como mais um subcomando.
- A norma 0.1.0 tem 57 regras de verificação automática. Dez delas dependem só do arquivo de
  definição e já são verificadas pelo `validate`; as demais (cerca de 47) dependem do estado do
  nó, e é para elas que o `diagnose` precisa de fatos.
- As travas de firewall da norma (SIVN-FW-005 e SIVN-FW-009) e a
  [ADR-0022](../../../docs/adrs/0022-forwarding-with-docker.md) supõem que o Docker cria regras
  pelo iptables e oferece a cadeia `DOCKER-USER`. Versões recentes do Docker têm um backend
  nativo de nftables, sem essa cadeia. O que vale no Ubuntu 26.04, com o Docker instalado como o
  Kamal instala, ainda não foi verificado.
- O mantenedor tem acesso só à OVHcloud e vai usar uma instância temporária. O agente não acessa
  as máquinas: ele escreve o coletor e os roteiros, e o mantenedor executa e entrega os JSONs.

## Goals / Non-Goals

**Goals:**

- Saber, antes de desenhar o `diagnose`, se as premissas de firewall das ADRs 0011 e 0022 valem
  no Ubuntu 26.04.
- Uma tabela que diga, para cada regra de verificação automática do nó, de onde ler a verdade.
- Um coletor só leitura e anonimizado, reaproveitável pelo `diagnose` e por quem quiser
  contribuir com dados de outros provedores.

**Non-Goals:**

- O `diagnose` em si, a interpretação dos fatos e a decisão de cumprida ou não por regra.
- Estações (WSL2, Python no macOS) e o modo só-acréscimo do restic: ficam para as mudanças de
  instalação e de backup.
- Mudar a norma: se a pesquisa pedir, isso vira uma mudança própria.
- Cobrir vários provedores: só a OVHcloud agora, com o caminho aberto para contribuições.

## Decisions

### 1. Fatos brutos, interpretação depois

O coletor guarda a **saída bruta** (anonimizada) de cada comando ou arquivo, agrupada por área,
sem interpretar. A interpretação fica com o `diagnose`.

```
 nó ---> facts (só leitura) ---> JSON anonimizado ---> diagnose: regras sobre os fatos
                                        |
                                        +---> fixtures de teste do diagnose
                                        +---> pesquisa (docs/research/)
```

- **Por quê:** a pesquisa quer ver o que existe, inclusive o inesperado; uma interpretação
  precoce esconderia justamente o que queremos descobrir. E o formato "fatos, depois regras"
  permite testar o `diagnose` com fatos gravados, sem máquinas.
- **Alternativa descartada: um script de pesquisa descartável.** Seria mais rápido agora, mas o
  `diagnose` reescreveria a coleta, e os dados da pesquisa não serviriam de fixture.
- A arquitetura do `diagnose` (avaliar ao vivo ou sobre um retrato dos fatos) é decidida, com
  ADR, na mudança do `diagnose`. Esta mudança só garante que a segunda opção é possível.

### 2. Lista fixa de comandos de consulta

Um único módulo declara todos os comandos que o coletor pode executar, cada um com tempo-limite
(10 s). Um executor recusa qualquer comando fora da lista. A execução usa `subprocess.run` com
lista de argumentos, sem shell. Arquivos são lidos diretamente, só para leitura.

Catálogo inicial, por área:

| Área | Fontes |
|---|---|
| `os` | `/etc/os-release`, `uname -r`, versão do Python que roda o coletor |
| `packages` | `dpkg-query` para um conjunto fixo: `openssh-server`, `ufw`, `nftables`, `iptables`, `wireguard-tools`, `unattended-upgrades`, `chrony`, `systemd-timesyncd`, `docker-ce`, `docker.io`, `cloud-init`, `python3` |
| `services` | `systemctl is-enabled` e `is-active` de `ssh`, `ufw`, `docker`, `unattended-upgrades`, `chrony`, `systemd-timesyncd`, `wg-quick@sivn0` |
| `users` | `/etc/passwd`, `/etc/group`, lista e conteúdo de `/etc/sudoers.d/` (root) |
| `ssh` | `sshd -T` (root), lista de `/etc/ssh/sshd_config.d/`, presença das chaves de host |
| `firewall` | `ufw status verbose` (root), `nft list ruleset` (root), `iptables-save` e `ip6tables-save` (root), `iptables -V` (indica o backend: `legacy` ou `nf_tables`) |
| `docker` | `docker version` e `docker info` em JSON (incluindo o backend de firewall), `/etc/docker/daemon.json` |
| `kernel` | arquivos de `/proc/sys` para `ip_forward`, `rp_filter` e os demais parâmetros de rede da norma |
| `time` | `timedatectl show` |
| `updates` | `/etc/apt/apt.conf.d/20auto-upgrades`, `systemctl list-timers` dos timers do apt, presença de `/var/run/reboot-required` |
| `network` | `ip -j addr`, `ip -j route`, `ss -tulpnH` (portas em escuta) |
| `wireguard` | `wg show interfaces`, `wg show all listen-port`, `wg show all allowed-ips` (root) |
| `cloud_init` | `cloud-init status --format json`, lista de `/etc/cloud/cloud.cfg.d/` |
| `host` | hostname (anonimizado; serve para comparar com o nome do nó) |

O `user-data` do cloud-init **não** é lido: ele pode conter segredos.

### 3. Anonimização em duas passadas

1. **Descobrir o que é sensível:** o hostname; os IPs globais das interfaces (`ip -j addr`); as
   contas com UID ≥ 1000 que não são previstas pela norma (`admin-user`, `deploy-user`,
   `backup-user`) nem o usuário padrão da imagem (`ubuntu`).
2. **Substituir em todas as saídas:**
   - IPv4 públicos (qualquer endereço fora de privado, loopback, link-local, CGNAT e
     documentação) viram `203.0.113.N`, e IPv6 globais viram `2001:db8::N`, sempre o mesmo
     substituto para o mesmo endereço;
   - MACs viram `00:00:5e:00:53:NN` (faixa de documentação);
   - o hostname vira `node-host`;
   - `admin-<nome>` vira `admin-person-N`, e outras contas de pessoas viram `person-N`;
   - qualquer sequência com o formato de chave WireGuard (44 caracteres em base64) vira
     `<chave>`; o conteúdo das chaves de host do SSH nunca é lido, só a presença.

Além dos testes do anonimizador, um teste percorre `eng/tests/fixtures/facts/` e falha se
encontrar IP público fora das faixas de documentação, MAC fora da faixa de documentação ou algo
com formato de chave. Assim um JSON mal anonimizado não entra no repositório. O mantenedor
também revisa cada JSON antes de entregá-lo.

### 4. Os experimentos

Os experimentos **alteram** a máquina e por isso não fazem parte do coletor: são passos manuais,
escritos em `docs/research/ubuntu-26.04-node.md` ("Como reproduzir"), executados pelo mantenedor.

```
 máquina nova --facts--> <label>-fresh.json
      |
      | instalar o Docker como o Kamal instala (conferir no código do Kamal)
      v
 --facts--> <label>-docker.json
      |
      | experimento 1: UFW ativo (permitindo o SSH ANTES de ativar), negando 8080;
      |   contêiner publicado em 8080; testar de fora da máquina
      |   - o 8080 responde de fora?  (fura o UFW?)
      |   - backend de firewall do Docker? cadeia DOCKER-USER existe?
      |   - uma regra de bloqueio na DOCKER-USER fecha o 8080?
      v
 --facts--> <label>-experiment.json
```

- **VM local** (`vm-local`): imagem cloud oficial do Ubuntu 26.04 via Multipass ou LXD. Serve de
  base e responde ao experimento 1, que depende do Ubuntu e do Docker, não do provedor.
- **OVHcloud** (`ovhcloud-public-cloud`, ou o produto realmente usado): os mesmos passos, mais o
  teste de fora para dentro das portas antes de ativar o UFW, para ver o que o firewall de rede
  da OVH já filtra (inclusive o UDP 51820). A instância é apagada no fim.
- **Segurança na OVH:** permitir o SSH no UFW antes de ativá-lo; o console KVM do painel é o
  caminho de volta se algo der errado.

### 5. Portão de decisão

O experimento 1 roda primeiro, na VM local. Se o backend padrão não oferecer a cadeia
`DOCKER-USER`, ou se uma regra nela não fechar a porta publicada, a implementação para: o agente
relata o resultado e propõe uma ADR nova (que substitui a parte afetada da ADR-0011 ou da
ADR-0022) antes de seguir com a OVHcloud.

### 6. Onde fica cada resultado

```
 docs/research/README.md            o que é a pasta: pesquisas com data, máquina e versão
 docs/research/ubuntu-26.04-node.md resultados, diferenças VM x OVHcloud, como reproduzir,
                                    como contribuir com outro provedor
 docs/research/rule-evidence.md     regra SIVN-* -> área e fonte do fato -> o que olhar ->
                                    observado na VM e na OVHcloud -> notas
 eng/tests/fixtures/facts/          <label>-<etapa>.json (fresh, docker, experiment)
```

`docs/research/` é nova e entra na tabela "Onde fica cada coisa" do `AGENTS.md`. Uma pesquisa não
é norma nem guia: ela registra o que foi observado, numa data, numa máquina; a norma e os guias
citam a pesquisa quando se apoiam nela.

### 7. Interface do comando

```
python3 -m hibex_sivn facts [--output ARQUIVO] [--label RÓTULO]
```

- Avisa na saída de erro quando não roda como root, sem falhar.
- No `--help`, aparece como ferramenta de pesquisa e diagnóstico; o formato do JSON tem um campo
  de versão e não tem promessa de estabilidade antes da 1.0.

## Risks / Trade-offs

- [A anonimização deixar escapar um dado] → duas passadas, testes com saídas sintéticas, o teste
  que varre as fixtures e a revisão do mantenedor antes da entrega.
- [Um provedor só não mostra variação entre provedores] → a pesquisa diz isso com clareza, e o
  coletor e o "como contribuir" abrem o caminho para outros.
- [A imagem do provedor muda com o tempo] → cada resultado registra a data, o produto e a versão
  da imagem.
- [O experimento travar o acesso à instância] → SSH permitido antes de ativar o UFW e o console
  KVM como saída; a instância é descartável.
- [O portão do experimento 1 derrubar uma premissa] → é o resultado mais valioso da mudança:
  melhor agora que depois do `diagnose` e do `apply` escritos.

## Migration Plan

Não há migração. Depois do merge, a mudança do `diagnose` parte da tabela regra → evidência e
das fixtures.
