# Norma

Esta pasta contém **a norma do SIVN**: o que o arquivo de definição, os nós e as estações de uma
rede SIVN **DEVEM** ser. A norma é o produto. O ferramental `hibex-sivn` existe para verificá-la
e aplicá-la, mas ela pode ser seguida sem ele.

> **Versão 0.1.0, ainda não publicada.** Antes da 1.0, o texto e a força das regras podem mudar
> numa versão minor; os IDs não mudam (veja [Versão](#versão)).

## Áreas

| Área | Arquivo | O que cobre |
|---|---|---|
| `STACK` | [Pilha imposta](stack.md) | Ubuntu, WireGuard, UFW, Docker, Kamal, restic; o arquivo de definição como verdade |
| `BASE` | [Linha de base do nó](base.md) | SSH, atualizações de segurança, relógio, fuso e hostname |
| `ROLE` | [Papéis](roles.md) | Um papel por nó, papéis obrigatórios, o que roda em cada papel |
| `ADDR` | [Endereçamento](addressing.md) | Faixas de nós e de estações, papel no terceiro octeto |
| `WG` | [Malha WireGuard](wireguard.md) | Interface `sivn0`, malha completa, origem autenticada, chaves |
| `USR` | [Usuários](users.md) | `admin-user`, `admin-<nome>`, `deploy-user`, `backup-user` |
| `FW` | [Exposição e firewall](firewall.md) | O que cada papel aceita da internet e da VPN, portas de banco |
| `BKP` | [Backup e restauração](backup.md) | Formato dos arquivos, pull, retenção, cópia externa, testes |

Os termos usados nas regras estão no [glossário](glossary.md).

## Como ler uma regra

```markdown
### SIVN-FW-005

Uma porta publicada por contêiner num nó web **NÃO DEVE** ser alcançável a partir da internet,
exceto 80/tcp e 443/tcp.

- **Tipo:** resultado · **Aplica-se a:** web · **Verificação:** automática
- **Origem:** ADR-0011 · **Desde:** 0.1.0
```

- **O título é o ID**, no formato `SIVN-<ÁREA>-<NNN>`. Ele serve de âncora para links como
  `firewall.md#sivn-fw-005` e é o que o `diagnose` cita.
- **A frase** usa os termos normativos em maiúsculas e negrito: **DEVE**, **NÃO DEVE**,
  **DEVERIA**, **NÃO DEVERIA** e **PODE** (veja o [glossário](glossary.md#termos-normativos)).
- **Tipo:**
  - **contrato**: um nome, caminho ou escolha que precisa ser exatamente aquele;
  - **resultado**: uma propriedade observável, sem dizer com qual mecanismo ela é obtida.
- **Aplica-se a:** `web`, `db`, `backup`, `todos os nós`, `estação`, `arquivo de definição` ou
  `rede`.
- **Verificação:**
  - **automática**: o ferramental consegue verificar a regra numa máquina ou no arquivo;
  - **manual**: a verificação exige uma pessoa.
- **Origem:** a ADR que justifica a regra. **Desde:** a versão em que a regra entrou.
- **Notas** em bloco de citação são explicações e **não são normativas**.

O formato está decidido na [ADR-0021](../adrs/0021-standard-format.md).

## Conformidade

Uma rede é **conforme à versão X.Y** da norma quando o arquivo de definição, todos os nós e
todas as estações declaradas cumprem todas as regras **DEVE** e **NÃO DEVE** que se aplicam a
eles.

Regras **DEVERIA** e **NÃO DEVERIA** não cumpridas não quebram a conformidade: o `diagnose`
mostra um aviso. Quem decide não cumprir uma delas precisa entender e aceitar as consequências.

## Versão

- A norma, o ferramental e o formato do arquivo de definição têm **uma única versão semver**
  ([ADR-0006](../adrs/0006-versioning-and-distribution.md)). A primeira versão publicada da
  norma será a **0.1.0**.
- Antes da 1.0, uma regra **PODE** mudar de texto ou de força numa versão minor. A partir da
  1.0, enfraquecer ou retirar uma regra exige versão major.
- **IDs nunca são reaproveitados.** Uma regra retirada continua no arquivo com o título
  original, a linha **Retirada em:** e o texto riscado.
- Mudanças na norma passam por uma mudança do OpenSpec
  ([ADR-0004](../adrs/0004-standard-and-specs.md)).

## O que não entra aqui

- **Como o ferramental verifica e aplica cada regra:** vai nas especificações do OpenSpec
  (`openspec/specs/`), que citam os IDs daqui sem repetir o texto.
- **Explicações longas, exemplos e passo a passo:** vão para os [guias](../guides/README.md) e
  os [runbooks](../runbooks/README.md).

## Referências

- [Visão do produto](../product/vision.md), seções 8 e 18
- [ADR-0004](../adrs/0004-standard-and-specs.md): norma × especificações
- [ADR-0021](../adrs/0021-standard-format.md): formato da norma
