# ADR-0016 — Estações: Linux e macOS; Windows só via WSL2, com WireGuard dentro

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D9 e D20 (seção 13 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

A estação do operador roda o instalador, o assistente, o cliente WireGuard, o SSH e o Kamal.
Cada sistema operacional suportado multiplica runbooks, testes e suporte.

O Kamal é uma gem Ruby; a documentação oficial trata de macOS e Linux (inclusive com um alias
para rodá-lo em contêiner em cada um) e não trata de Windows. O ferramental conta com
permissões POSIX (`chmod 600` nas chaves), quebras de linha LF e o OpenSSH com `ssh-agent` no
comportamento Unix.

No Windows com WSL2, o WireGuard pode rodar no Windows (o app oficial) ou dentro do WSL2. No
Windows, a configuração fica fora do ambiente onde o ferramental roda: ele não consegue gerar,
aplicar nem diagnosticar o túnel, e o runbook passa a ter um caminho diferente. O *kill switch*
do app também quebra a rede do WSL2 quando ativado.

## Decisão

1. Estações suportadas oficialmente: **Linux** (x86_64 e arm64) e **macOS** (versões recentes).
2. **Windows só via WSL2**, com uma distribuição Ubuntu. Para o SIVN, a estação Windows *é* o
   WSL2; o Windows é só o hardware.
3. No WSL2, o **WireGuard roda dentro do WSL2** (`wg-quick` via systemd). O WireGuard no
   Windows hospedeiro não é suportado. O modo de rede padrão do WSL2 (NAT) é suficiente.
4. Pré-requisitos da estação: Git, cliente OpenSSH, `wireguard-tools` (ou o app oficial no
   macOS), **Python ≥ 3.11**, e, para deploy, Kamal (pela gem Ruby, como recomenda a
   documentação do Kamal) e Docker.
5. Não há instalador em PowerShell.
6. Suporte nativo ao Windows pode ser reavaliado no futuro, por uma nova ADR.

## Alternativas consideradas

- **Windows nativo com `irm | iex`**: o Kamal não tem suporte documentado e o restante do
  ferramental depende de comportamento POSIX.
- **WireGuard no Windows hospedeiro**: deixaria apps Windows acessarem a VPN, mas criaria um
  terceiro tipo de estação, sem gestão nem diagnóstico pelo ferramental.
- **Só Linux**: o Kamal roda nativo no macOS, e muitas equipes usam Mac.

## Consequências

- O `install.sh` usa POSIX `sh` portável (ferramentas BSD no macOS e GNU no Linux diferem) e
  entrega o trabalho ao Python o quanto antes; o CI testa nos dois sistemas.
- No macOS, o Python do sistema pode ser anterior à 3.11; o instalador detecta e orienta
  (Homebrew, mise ou python.org). O mesmo vale para distribuições Linux antigas.
- Macs Apple Silicon geram imagens arm64; o guia de Kamal orienta `builder.arch: amd64`,
  emulação local ou builder remoto.
- **Pontos a validar** (visão, seção 20): kernel do WSL2 com WireGuard, `wg-quick` via systemd
  e o comportamento do túnel quando a VM do WSL2 desliga por ociosidade.

## Referências

- <https://kamal-deploy.org/docs/installation/>
- <https://kamal-deploy.org/docs/installation/dockerized/>
- <https://learn.microsoft.com/windows/wsl/networking>
