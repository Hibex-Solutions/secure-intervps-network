# Como as regras do SIVN ajudam a implementar controles da ISO/IEC 27001

Muitas equipes que adotam o SIVN estão, ou vão estar, num caminho de certificação ISO/IEC 27001.
Esta página mostra quais controles do Anexo A da **ISO/IEC 27001:2022** as regras da
[norma do SIVN](../standards/README.md) ajudam a implementar, o que continua com a organização
e o que o SIVN não cobre. A decisão por trás desta página está na
[ADR-0026](../adrs/0026-iso-controls-mapping.md).

> **Mapeamento indicativo.** Este mapeamento foi montado a partir das regras do SIVN e dos
> títulos públicos dos controles, **sem conferência no texto oficial da norma**. Cada linha
> traz a sua situação: *indicativo* ou *conferido*. Se você tem acesso ao texto oficial (ISO/IEC
> 27001:2022 e ISO/IEC 27002:2022, ou as versões ABNT NBR), pode propor a conferência de uma
> linha num pull request.

## 1. O que isso significa (e o que não significa)

A ISO/IEC 27001 certifica o **sistema de gestão da segurança da informação (SGSI)** de uma
organização: o contexto, a liderança, a análise de riscos, a escolha justificada dos controles,
as auditorias internas e a melhoria contínua. Nenhuma configuração de servidores, nem o SIVN,
torna uma organização conforme ou certificada.

O que o SIVN faz é implementar, de forma verificável, a **parte técnica** de alguns controles do
Anexo A nas máquinas da rede. Quando a sua organização escolhe esses controles, ela pode apontar
o SIVN como a forma de implementá-los, e ainda precisa cuidar da parte de política, de processo e
de registro de cada um.

```
 ISO/IEC 27001:2022
 +--------------------------------------+   +---------------------------------+
 | Cláusulas 4 a 10: o SGSI             |   | Anexo A: 93 controles           |
 | contexto, liderança, riscos,         |   |  5.x organizacionais            |
 | Declaração de Aplicabilidade,        |   |  6.x pessoas                    |
 | auditoria, melhoria contínua         |   |  7.x físicos                    |
 +--------------------------------------+   |  8.x tecnológicos  <-- o SIVN   |
      responsabilidade da organização       |      ajuda em vários destes     |
                                            +---------------------------------+
```

## 2. Como usar na sua organização

- **Declaração de Aplicabilidade.** Para cada controle desta página que a organização escolher,
  cite o SIVN (com a versão da norma, por exemplo 0.1) como a implementação técnica nas máquinas
  da rede e liste os IDs `SIVN-*` correspondentes. A coluna "o que fica com a organização"
  indica o que ainda precisa ser descrito na política ou no procedimento.
- **Evidência.** O próprio `sivn-network.toml`, versionado no repositório de infraestrutura,
  mostra quem tem acesso a quê. O comando `hibex-sivn validate` já confere as regras do arquivo;
  quando o `diagnose` existir, o relatório dele, com o resultado de cada regra em cada nó, será a
  evidência de que a configuração continua de pé.
- **Escopo.** O SIVN cobre os nós da rede (web, db e backup) e o acesso das estações dos
  operadores a eles. As aplicações, o provedor de VPS, as estações em si e os processos da
  equipe ficam fora.
- **Exceções.** Se a sua rede não cumpre alguma regra, o controle correspondente não pode ser
  apontado como implementado pelo SIVN naquele ponto: registre a exceção e o tratamento.

## 3. ISO/IEC 27001:2022, Anexo A

Os controles aparecem com o número e o título em inglês da edição de 2022. A descrição de cada
um é nossa: o texto da norma não é reproduzido aqui.

| Controle | O que o SIVN faz | O que fica com a organização | Situação |
|---|---|---|---|
| 5.15 Access control | O acesso às máquinas e aos bancos segue regras explícitas: SSH só pela VPN e só das estações (SIVN-FW-004), portas de banco só para os papéis declarados (SIVN-FW-007, SIVN-FW-008, SIVN-FW-009) e uma conta por pessoa (SIVN-USR-003) | A política de controle de acesso e quem aprova cada acesso | indicativo |
| 5.17 Authentication information | Sem senha no SSH (SIVN-BASE-001); chaves privadas geradas e mantidas na própria máquina (SIVN-USR-008, SIVN-WG-008) e fora do arquivo de definição (SIVN-WG-009); a chave de emergência fica no cofre da equipe (SIVN-USR-002) | O cofre, quem tem acesso a ele e o que fazer quando uma chave vaza | indicativo |
| 5.18 Access rights | O acesso de cada pessoa nasce e morre no arquivo de definição: conta criada (SIVN-USR-003) e removida (SIVN-USR-004) em todos os nós; só peers declarados entram na VPN (SIVN-WG-004, SIVN-WG-005) | A revisão periódica de quem consta no arquivo e o registro das concessões e revogações | indicativo |
| 5.30 ICT readiness for business continuity | Cópia externa dos backups (SIVN-BKP-010), verificação semanal da cópia (SIVN-BKP-013) e teste de restauração a cada 3 meses (SIVN-BKP-014) | Os objetivos de recuperação (RTO e RPO) e o plano de continuidade como um todo | indicativo |
| 8.2 Privileged access rights | Contas administrativas individuais (SIVN-USR-001, SIVN-USR-003), sem login de `root` (SIVN-BASE-002), conta de emergência guardada (SIVN-USR-002), deploy sem sudo (SIVN-USR-005) e o grupo `docker` restrito (SIVN-USR-006) | Quem pode ser administrador e a revisão desses acessos | indicativo |
| 8.3 Information access restriction | Bancos alcançáveis só pelos papéis declarados (SIVN-FW-007, SIVN-FW-008); a conta de backup só lê os backups (SIVN-USR-007, SIVN-BKP-005) | O controle de acesso dentro das aplicações e dos bancos | indicativo |
| 8.5 Secure authentication | SSH só com chave (SIVN-BASE-001), sem `root` (SIVN-BASE-002), só para contas previstas (SIVN-BASE-003) e só pela VPN (SIVN-FW-004) | A autenticação nas aplicações e no painel do provedor | indicativo |
| 8.8 Management of technical vulnerabilities | Sistema operacional com suporte (SIVN-STACK-001), atualizações de segurança automáticas (SIVN-BASE-004) e reinício quando necessário (SIVN-BASE-005) | As vulnerabilidades das aplicações e das imagens de contêiner | indicativo |
| 8.9 Configuration management | Um único arquivo de definição descreve a rede, e os nós correspondem a ele (SIVN-STACK-007, SIVN-BASE-008) | O processo de mudança do arquivo (revisão, aprovação) e a configuração das aplicações | indicativo |
| 8.13 Information backup | Backups com local e nomes padronizados, integridade por hash, retenção declarada, cópia centralizada por pull e cópia externa (SIVN-BKP-001 a SIVN-BKP-014) | O que entra no backup além dos bancos e a política de retenção do negócio | indicativo |
| 8.17 Clock synchronization | Relógio sincronizado por NTP (SIVN-BASE-006), em UTC (SIVN-BASE-007) | A fonte de tempo, se houver exigência específica | indicativo |
| 8.20 Networks security | Firewall ativo (SIVN-STACK-003) que recusa por padrão (SIVN-FW-001), exposição mínima à internet (SIVN-FW-002, SIVN-FW-003), regras persistentes (SIVN-FW-010) e espelhadas no provedor (SIVN-FW-011); na VPN, só peers declarados, com origem conferida e sem encaminhamento (SIVN-WG-005 a SIVN-WG-007; SIVN-FW-009) | A segurança das redes do escritório e das estações | indicativo |
| 8.21 Security of network services | Só 80/443 e o WireGuard ficam expostos (SIVN-FW-002), contêineres não abrem portas por fora do firewall (SIVN-FW-005) e o firewall do provedor espelha as regras (SIVN-FW-011) | Os acordos com o provedor e a segurança dos serviços web das aplicações (TLS, cabeçalhos, WAF) | indicativo |
| 8.22 Segregation of networks | Um papel por nó (SIVN-ROLE-001 a SIVN-ROLE-004), papel legível no endereço (SIVN-ADDR-001 a SIVN-ADDR-003) e bancos só para os papéis declarados (SIVN-FW-007) | A segregação de outras redes da organização | indicativo |
| 8.24 Use of cryptography | Todo o tráfego privado passa pelo WireGuard (SIVN-STACK-002, SIVN-WG-003, SIVN-WG-004), com chaves que não saem das máquinas (SIVN-WG-008) nem entram no arquivo (SIVN-WG-009) | A política de criptografia, o TLS das aplicações e a criptografia dos backups externos | indicativo |

## 4. O que o SIVN não cobre

Estes pontos ficam inteiramente com a organização, e são o próximo passo natural à medida que
ela cresce:

- **As cláusulas 4 a 10:** análise de riscos, políticas, Declaração de Aplicabilidade,
  auditorias internas, análise crítica pela direção e melhoria contínua.
- **8.15 Logging e 8.16 Monitoring activities:** o SIVN não centraliza logs nem monitora os
  nós. Só os resultados das verificações de backup são registrados (SIVN-BKP-012).
- **8.7 Protection against malware.**
- **8.14 Redundancy of information processing facilities:** a rede mínima tem um nó por papel,
  sem redundância.
- **8.32 Change management:** o processo de mudança das aplicações e do próprio arquivo de
  definição.
- **5.23 Information security for use of cloud services:** a escolha e a gestão do provedor de
  VPS.
- **8.1 User endpoint devices:** além de manter as chaves privadas na estação (SIVN-USR-008,
  SIVN-WG-008), a segurança das estações não é tratada.
- **Os controles de pessoas (6.x) e físicos (7.x).**

## 5. Como este mapeamento é mantido

- Toda mudança do OpenSpec que cria, altera ou retira regras da norma revisa esta página.
- Uma linha passa de *indicativo* para *conferido* quando alguém com acesso ao texto oficial a
  revisa e registra isso no pull request.
- Uma nova edição da ISO/IEC 27001 exige uma mudança do OpenSpec que refaz o mapeamento.
- Outras normas da família (como a ISO/IEC 27017, para serviços de nuvem) podem entrar como novas
  seções desta página.
