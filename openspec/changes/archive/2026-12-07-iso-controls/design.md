# Design

## Context

A norma 0.1.0 tem 66 regras em oito áreas, e várias delas correspondem a controles técnicos do
Anexo A da ISO/IEC 27001:2022: rede, acesso, autenticação, criptografia, backup e
atualizações. O texto da ISO é pago e protegido por direitos autorais. A documentação do SIVN é
pública e licenciada sob CC BY 4.0 ([ADR-0005](../../../../docs/adrs/0005-licensing.md)).
Ninguém no projeto tem hoje acesso ao texto oficial da norma.

A ISO/IEC 27001 certifica o sistema de gestão da segurança da informação (SGSI) de uma
organização: as cláusulas 4 a 10 (contexto, liderança, riscos, auditoria, melhoria) e a escolha
justificada dos controles do Anexo A na Declaração de Aplicabilidade. Uma configuração de
servidores não é "conforme" à norma; ela pode implementar a parte técnica de alguns controles.

## Goals / Non-Goals

**Goals:**

- Uma página que uma equipe em certificação consiga usar: o que o SIVN faz por cada controle,
  o que continua com a organização e como apresentar isso numa auditoria.
- Afirmações que um auditor aceite: nada de "conforme" ou "certificado".
- Um processo que mantenha o mapeamento em dia a cada mudança da norma.

**Non-Goals:**

- Mapear as cláusulas 4 a 10 (gestão): ficam com a organização, e o guia diz isso.
- Outros referenciais (ISO/IEC 27017, CIS Controls, LGPD): a página nasce preparada para
  eles, mas entram em mudanças futuras.
- Teste automático do mapeamento (IDs citados existem na norma): fica para a mudança do site,
  que já vai ler a norma.
- A home do site: o site ainda não existe; esta mudança só registra o destaque na visão.

## Decisions

### 1. "Apoia", não "conforme" (ADR-0026)

A página e qualquer outro texto do projeto dizem que as regras do SIVN **apoiam** ou **ajudam a
implementar** controles do Anexo A. Nunca dizem que o SIVN, ou quem o adota, é conforme ou
certificado.

- **Alternativa descartada: "o SIVN está de acordo com a ISO 27001".** É mais forte na
  divulgação, mas é falso no sentido da norma e pode prejudicar quem repetir isso numa
  auditoria.

### 2. Uma página única, por controle (ADR-0026)

O mapeamento fica em `docs/guides/iso-controls.md`, organizado por controle, que é como um
auditor lê.

- **Alternativa descartada: um campo "Referências ISO" em cada regra da norma.** Muda a
  anatomia da [ADR-0021](../../../../docs/adrs/0021-standard-format.md), espalha o mapeamento em
  oito arquivos e duplica a página. Se o site quiser mostrar os controles de cada regra, ele
  gera a partir da página.
- **Alternativa descartada: um arquivo em `docs/standards/`.** A pasta é a norma, com regras e
  IDs; o mapeamento não é normativo.

O nome `iso-controls` é genérico de propósito: outras normas da família (como a 27017) entram
como novas seções da mesma página.

### 3. Direitos autorais (ADR-0026)

Do texto da ISO, a página cita só o **número** e o **título em inglês** de cada controle, como
aparecem no Anexo A de 2022 (por exemplo, `8.20 Networks security`). O título em inglês evita
inventar uma tradução que divirja da ABNT NBR. O que o controle pede é descrito com as nossas
palavras, a partir do que as regras do SIVN fazem.

### 4. Mapeamento indicativo, com conferência por linha

Cada linha tem uma situação: **indicativo** (montado a partir das regras e dos títulos
públicos) ou **conferido** (revisado no texto oficial por alguém com acesso). Nesta mudança,
todas as linhas são indicativas, e o topo da página explica isso. Assim a página não depende do
acesso ao texto oficial para existir.

### 5. Estrutura da página

```
 docs/guides/iso-controls.md
 1. O que isso significa (e o que não significa)
 2. Como usar na sua organização
    - Declaração de Aplicabilidade: citar o SIVN como implementação técnica
    - Evidência: o relatório do `diagnose` (quando existir) e o `sivn-network.toml`
    - O que revisar: escopo (só os nós da rede e as estações), exceções, versão da norma
 3. ISO/IEC 27001:2022, Anexo A
    tabela: controle | o que o SIVN faz (IDs) | o que fica com a organização | situação
 4. O que o SIVN não cobre
 5. Como este mapeamento é mantido
```

A tabela troca a ideia de "cobertura total ou parcial" por duas colunas: **o que o SIVN faz** e
**o que fica com a organização**. Quase todo controle tem uma parte de política e processo, e
dizer isso explicitamente é mais útil que um rótulo.

### 6. Rascunho do mapeamento (indicativo)

| Controle | Regras do SIVN |
|---|---|
| 5.15 Access control | FW-004, FW-007, FW-008, USR-003 |
| 5.17 Authentication information | BASE-001, USR-002, USR-008, WG-008, WG-009 |
| 5.18 Access rights | USR-003, USR-004, WG-004, WG-005 |
| 5.30 ICT readiness for business continuity | BKP-010, BKP-013, BKP-014 |
| 8.2 Privileged access rights | USR-001, USR-002, USR-003, USR-005, USR-006 |
| 8.3 Information access restriction | FW-007, FW-008, BKP-005, USR-007 |
| 8.5 Secure authentication | BASE-001, BASE-002, BASE-003, FW-004 |
| 8.8 Management of technical vulnerabilities | BASE-004, BASE-005 |
| 8.9 Configuration management | STACK-007, BASE-008 |
| 8.13 Information backup | BKP-001 a BKP-014 |
| 8.17 Clock synchronization | BASE-006, BASE-007 |
| 8.20 Networks security | FW-001 a FW-003, FW-009 a FW-011, WG-005 a WG-007 |
| 8.21 Security of network services | FW-002, FW-005, FW-011 |
| 8.22 Segregation of networks | ROLE-001 a ROLE-004, ADDR-001 a ADDR-003, FW-007 |
| 8.24 Use of cryptography | STACK-002, WG-003, WG-004, WG-008 |

O que o SIVN não cobre: as cláusulas 4 a 10; 8.7 (malware), 8.15 (registro de eventos), 8.16
(monitoramento), 8.14 (redundância), 8.32 (gestão de mudanças das aplicações), 5.23 (escolha e
gestão do provedor de nuvem) e 8.1 (estações, além das chaves: USR-008 e WG-008).

Ao escrever a página, cada linha é conferida contra o texto das regras citadas: só entra uma
regra que de fato contribui para o controle.

### 7. Manutenção

- **Configuração do OpenSpec:** nova regra de tarefas: quando a mudança criar, alterar ou
  retirar regras da norma, incluir a tarefa de revisar `docs/guides/iso-controls.md`.
- **`AGENTS.md`:** a mesma regra, na seção da norma.
- **Modelo de pull request:** item no checklist: mapeamento ISO revisado quando a mudança mexe
  na norma.

## Risks / Trade-offs

- [Um mapeamento sem o texto oficial pode errar o escopo de um controle] → todas as linhas são
  marcadas como indicativas, a página explica isso no topo e qualquer pessoa com acesso ao texto
  pode propor a conferência linha a linha.
- [Alguém pode ler a página como promessa de certificação] → a primeira seção diz o que a
  página não significa, e a ADR-0026 proíbe "conforme" e "certificado" em todo o projeto.
- [O mapeamento pode envelhecer quando a norma muda] → a regra de tarefas do OpenSpec, o
  `AGENTS.md` e o checklist do PR; o teste automático vem com o site.
- [Uma nova revisão da ISO/IEC 27001 muda a numeração] → a página diz a edição (2022); uma nova
  edição vira uma mudança do OpenSpec.
