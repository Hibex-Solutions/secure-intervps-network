# O nó Ubuntu Server 26.04

Pesquisa da mudança `node-spikes` do OpenSpec. Responde aos pontos "Docker no Ubuntu 26.04",
"Firewalls de provedor" e "Ubuntu 26.04 de fábrica" da
[seção 20 da visão](../product/vision.md#20-riscos-e-pontos-a-validar).

> **Em andamento.** O roteiro abaixo está pronto; os resultados entram depois das coletas.

## O que se quer saber

1. **Docker com o firewall (bloqueante).** Com o Docker instalado como o Kamal instala, qual
   backend de firewall ele usa, se a cadeia `DOCKER-USER` existe, se uma porta publicada por
   contêiner fura o UFW e se uma regra na `DOCKER-USER` fecha essa porta. As travas
   [SIVN-FW-005](../standards/firewall.md#sivn-fw-005) e
   [SIVN-FW-009](../standards/firewall.md#sivn-fw-009) e a
   [ADR-0022](../adrs/0022-forwarding-with-docker.md) dependem disso.
2. **A imagem de fábrica.** Usuário padrão, o que o cloud-init grava no SSH e no sudo, versão do
   Python, UFW instalado e ativo ou não, atualizações automáticas, sincronização do relógio.
3. **O provedor.** O que o firewall de rede do provedor já filtra antes da máquina, inclusive o
   UDP do WireGuard.

## Máquinas

| Rótulo | Máquina | Para quê |
|---|---|---|
| `vm-local` | VM local com a imagem cloud oficial do Ubuntu Server 26.04 (Multipass ou LXD em modo VM) | Base reproduzível; responde à pergunta 1, que depende do Ubuntu e do Docker, não do provedor |
| `ovhcloud-<produto>` | Instância temporária da OVHcloud com Ubuntu 26.04, apagada no fim | Perguntas 2 e 3 num provedor real |

## Como reproduzir

Os passos **alteram** a máquina (instalam o Docker, ativam o UFW). Use só máquinas descartáveis.
Nos textos que você entregar, chame o endereço da máquina de `IP-DA-MAQUINA`: o IP real não vai
para o repositório.

### 1. Levar o coletor até a máquina

Na estação, a partir da raiz deste repositório:

```sh
tar --exclude=__pycache__ -C eng -czf hibex_sivn.tgz hibex_sivn
```

Copie o `hibex_sivn.tgz` para a máquina e extraia-o num diretório de trabalho:

```sh
tar -xzf hibex_sivn.tgz
python3 --version   # o coletor precisa do Python 3.11 ou mais recente
```

Em cada etapa, a coleta é:

```sh
sudo python3 -m hibex_sivn facts --label <rótulo> --output <rótulo>-<etapa>.json
```

### 2. Criar a máquina

**VM local com o Multipass:**

```sh
multipass find | grep 26.04            # confira o nome da imagem do 26.04
multipass launch 26.04 --name sivn-lab --cpus 2 --memory 2G --disk 10G
multipass transfer hibex_sivn.tgz sivn-lab:
multipass info sivn-lab                # anote o IP da VM (só para você)
multipass shell sivn-lab
```

Com o LXD, use uma **VM**, não um contêiner (um contêiner não tem firewall próprio):
`lxc launch ubuntu:26.04 sivn-lab --vm`.

**OVHcloud:** crie uma instância com a imagem Ubuntu 26.04 e a sua chave SSH. Anote o produto
(por exemplo, Public Cloud), o modelo da instância, a região e o nome e a data da imagem: eles
entram no resultado. Entre com o usuário que o painel indicar.

### 3. Só na OVHcloud: portas vistas de fora, antes de mexer em qualquer coisa

Na máquina, deixe um receptor UDP temporário na porta do WireGuard:

```sh
nc -u -l 51820
```

Na estação:

```sh
nc -zv -w 3 IP-DA-MAQUINA 22 80 443 8080      # TCP: o que responde ou é recusado
echo teste | nc -u -w 2 IP-DA-MAQUINA 51820    # UDP: a palavra "teste" aparece na máquina?
```

Anote o resultado e se o painel da OVHcloud mostra algum firewall de rede ativo para a
instância. Encerre o `nc` da máquina com `Ctrl+C`.

### 4. Etapa `fresh`: a máquina como veio

```sh
sudo python3 -m hibex_sivn facts --label <rótulo> --output <rótulo>-fresh.json
```

### 5. Etapa `docker`: o Docker instalado como o Kamal instala

O Kamal instala o Docker com o script oficial (`lib/kamal/commands/docker.rb`, versão 2.12.0):

```sh
curl -fsSL https://get.docker.com | sh
sudo docker version
sudo python3 -m hibex_sivn facts --label <rótulo> --output <rótulo>-docker.json
```

### 6. Experimento 1: o Docker fura o UFW?

**Permita o SSH antes de ativar o UFW**, ou você perde o acesso. Na OVHcloud, o console KVM do
painel é o caminho de volta se isso acontecer.

```sh
sudo ufw allow OpenSSH
sudo ufw default deny incoming
sudo ufw enable
sudo ufw status verbose                    # o 8080 NÃO deve aparecer como permitido
sudo docker run -d --name sivn-probe -p 8080:80 nginx:alpine
```

**A.** Na estação:

```sh
curl -sS -m 5 -o /dev/null http://IP-DA-MAQUINA:8080 && echo ABERTO || echo FECHADO
```

Na máquina, o backend de firewall do Docker e a cadeia `DOCKER-USER`:

```sh
sudo docker info | grep -i -A2 firewall
sudo iptables -V
sudo iptables -S DOCKER-USER
sudo nft list ruleset | grep -n DOCKER-USER
```

**B.** Se a cadeia `DOCKER-USER` existir, bloqueie nela o 8080 vindo de fora (a regra olha a
porta original, antes do redirecionamento para o contêiner) e teste de novo da estação:

```sh
IFACE=$(ip -o route get 1.1.1.1 | awk '{print $5}')
sudo iptables -I DOCKER-USER -i "$IFACE" -p tcp -m conntrack --ctorigdstport 8080 -j DROP
```

```sh
curl -sS -m 5 -o /dev/null http://IP-DA-MAQUINA:8080 && echo ABERTO || echo FECHADO
```

**C.** Reinicie o Docker, confira se a regra continua na cadeia e teste de novo:

```sh
sudo systemctl restart docker
sudo iptables -S DOCKER-USER
```

```sh
curl -sS -m 5 -o /dev/null http://IP-DA-MAQUINA:8080 && echo ABERTO || echo FECHADO
```

Por fim, a coleta da etapa:

```sh
sudo python3 -m hibex_sivn facts --label <rótulo> --output <rótulo>-experiment.json
```

### 7. Entregar e apagar

- Abra cada JSON e confira que não há IP público real, nome de pessoa nem chave. O coletor já
  anonimiza; a sua revisão é a segunda barreira.
- Entregue os três JSONs e as anotações: os resultados A, B e C, a saída dos comandos do
  experimento (com `IP-DA-MAQUINA` no lugar do IP) e, na OVHcloud, o resultado do passo 3 e os
  dados do produto e da imagem.
- Apague a máquina: `multipass delete --purge sivn-lab`, ou apague a instância no painel da
  OVHcloud.

## Resultados

A preencher depois das coletas.

## Como contribuir com outro provedor

Siga o roteiro numa máquina do seu provedor, com o rótulo `<provedor>-<produto>` (por exemplo,
`hetzner-cloud`), revise os JSONs e abra um pull request que os acrescente a
[`eng/tests/fixtures/facts/`](../../eng/tests/fixtures/facts/README.md), com as suas anotações
na descrição. O teste de varredura recusa JSONs com dados sensíveis.
