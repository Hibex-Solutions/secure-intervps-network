# ADR-0020 — Linha de base do nó

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** nenhuma; decisão nova, complementar às seções 6 e 8.4 de
  [`docs/product/vision.md`](../product/vision.md)

## Contexto

A visão e as ADRs anteriores decidem papéis, rede, usuários, firewall e backup, mas deixam
implícitos alguns cuidados básicos de qualquer servidor exposto à internet. A
[ADR-0013](0013-users-and-access.md) diz que o acesso SSH é "por chave" e que `root` fica
bloqueado, mas não diz o que o serviço SSH aceita. Nada fala de atualizações de segurança, de
relógio ou de nome da máquina.

Dois desses cuidados são pré-requisito de decisões já tomadas:

- os nomes dos arquivos de backup usam data e hora UTC ([ADR-0017](0017-backup.md));
- o WireGuard rejeita handshakes quando o relógio está muito errado ([ADR-0008](0008-wireguard-full-mesh.md)).

Uma norma de segurança sem esses itens também não se sustenta numa auditoria: são as primeiras
perguntas de quem revisa um servidor.

## Decisão

A norma ganha a área **`BASE`**, com oito regras para todo nó:

1. O SSH **NÃO DEVE** aceitar autenticação por senha nem interativa por teclado.
2. O SSH **NÃO DEVE** aceitar login de `root`.
3. O SSH **NÃO DEVE** aceitar login de contas fora das previstas pela norma, incluindo o
   usuário padrão do provedor (`ubuntu` e similares).
4. Atualizações de segurança dos pacotes do Ubuntu **DEVEM** ser aplicadas automaticamente.
   Pacotes de outras origens, como o Docker, ficam de fora.
5. Um reinício pendente **DEVERIA** ser feito em até 7 dias. **Não há reinício automático**; o
   `diagnose` avisa.
6. O relógio **DEVE** estar sincronizado por NTP.
7. O fuso horário **DEVERIA** ser UTC.
8. O hostname **DEVE** ser igual ao nome do nó no arquivo de definição.

As regras de SSH (1 a 3) são de resultado. O que vale é o comportamento do serviço, não o
arquivo de configuração que o produz ([ADR-0021](0021-standard-format.md)).

## Alternativas consideradas

- **Reinício automático numa janela de manutenção**: reiniciaria nós db com bancos no ar, sem
  ninguém olhando. O risco de alguns dias com reinício pendente é menor.
- **Reinício automático só nos nós web**: faria os nós se comportarem de formas diferentes por
  papel, e o próximo passo natural seria estender a regra aos nós db.
- **Incluir o Docker nas atualizações automáticas**: a atualização reinicia os contêineres e
  derruba as aplicações no meio do expediente. O Docker é atualizado por decisão do operador.
- **Hostname como DEVERIA**: deixaria o nome dado pelo provedor, que não diz qual nó é qual.
  Como o `apply` já configura a máquina, ajustar o hostname não custa nada.
- **Não incluir a linha de base na v0**: manteria a norma estrita ao que a visão decidiu, mas
  deixaria de fora pré-requisitos reais do backup e do WireGuard.

## Consequências

- O `apply` passa a mexer em configurações do sistema que o provedor entrega: SSH, atualizações
  automáticas, relógio, fuso e hostname.
- **Ponto a validar** (visão, seção 20, "Ubuntu 26.04 de fábrica"): o que as imagens de
  provedores diferentes trazem de fábrica. Isso inclui o `unattended-upgrades` ligado, o
  `systemd-timesyncd` ativo, o nome do usuário padrão e eventuais arquivos de configuração do
  SSH colocados pelo provedor ou pelo `cloud-init`, que podem reabilitar a senha.
- Fechar o SSH por senha antes de a chave funcionar tranca o operador do lado de fora. O
  bootstrap precisa testar o acesso por chave antes, como manda o princípio 6 da visão.

## Referências

- [ADR-0008](0008-wireguard-full-mesh.md): WireGuard
- [ADR-0013](0013-users-and-access.md): usuários e acesso
- [ADR-0017](0017-backup.md): backup
- [ADR-0021](0021-standard-format.md): formato da norma
- [`docs/standards/base.md`](../standards/base.md)
