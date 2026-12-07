# ADR-0011 — Firewall: UFW, travas na `DOCKER-USER`, portas por serviço e túnel SSH

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D23 e seção 8.5 de [`docs/product/vision.md`](../product/vision.md)

## Contexto

O padrão promete que só HTTP/HTTPS nos nós web e a porta do WireGuard ficam expostos à
internet. Dois fatos complicam isso:

- provedores entregam VPS com firewall ligado, desligado ou só no painel da nuvem;
- **o Docker publica portas de contêineres por fora das regras de entrada do UFW**: uma porta
  publicada por um contêiner fica acessível mesmo com o UFW negando tudo.

Além disso, as portas de banco variam com a tecnologia e a aplicação.

## Decisão

1. O firewall dos nós é o **UFW**, com política padrão de **negar** o que entra e o que seria
   roteado e **permitir** a saída.
2. Exposição por papel:

   | Papel | Aberto à internet | Aberto só pela VPN |
   |---|---|---|
   | web | 80/tcp, 443/tcp, porta do WireGuard | 22 a partir de operadores |
   | db | porta do WireGuard | 22 a partir de operadores; 22 para o `backup-user` a partir dos nós backup; portas de banco a partir dos papéis declarados |
   | backup | porta do WireGuard | 22 a partir de operadores |

3. **Travas na cadeia `DOCKER-USER`** **DEVEM** existir nos nós com Docker: nos nós web, só 80 e
   443 chegam a contêineres a partir da internet; nos nós db, cada porta de banco só aceita as
   origens declaradas. As travas sobrevivem a reinícios e a reinícios do Docker.
4. **Portas de banco são declaradas por serviço** no `sivn-network.toml` (nome, porta,
   protocolo, papéis de origem). O assistente oferece um catálogo de tecnologias conhecidas
   como atalho.
5. **Operadores não acessam portas de banco diretamente por padrão**: usam túnel SSH
   (`ssh -L`). A abertura direta é opcional e explícita, serviço a serviço.
6. O firewall do provedor, quando existe, **DEVERIA** espelhar a coluna "aberto à internet",
   mas a norma não depende dele.

## Alternativas consideradas

- **nftables direto, sem UFW**: mais poderoso, mas menos legível para equipes pequenas; o UFW
  vem no Ubuntu e é conhecido.
- **Desligar o controle de iptables do Docker (`"iptables": false`)**: quebra a rede dos
  contêineres e o Kamal.
- **Catálogo fixo de portas de banco na norma**: não cobre portas não padrão nem tecnologias
  novas.
- **Operadores com acesso direto às portas de banco por padrão** (como no rascunho anterior):
  mais portas abertas sem necessidade; o túnel SSH resolve a manutenção e fica registrado.

## Consequências

- **Ponto a validar** (visão, seção 20): o backend de firewall do Docker no Ubuntu 26.04
  (iptables ou nftables) e a existência da cadeia `DOCKER-USER`. Se o Docker usar nftables, as
  travas precisam ser reescritas, e esta ADR é revista.
- O `diagnose` precisa verificar a exposição de fora para dentro também (guias com `nmap` a
  partir de uma máquina externa).
- O fechamento do SSH público é o passo mais arriscado do bootstrap e tem travas próprias no
  ferramental.

## Referências

- <https://docs.docker.com/engine/network/packet-filtering-firewalls/>
- [ADR-0008](0008-wireguard-full-mesh.md), [ADR-0013](0013-users-and-access.md)
