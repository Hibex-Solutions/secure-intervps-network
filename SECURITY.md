# Política de segurança

O SIVN é um padrão de segurança: levamos a sério qualquer falha nele, no ferramental ou na
documentação que possa deixar uma rede exposta.

## Como relatar uma vulnerabilidade

**Não abra uma issue, discussão ou pull request público.**

Use o **relato privado de vulnerabilidades do GitHub**: na aba **Security** deste repositório,
clique em **Report a vulnerability**. Só os mantenedores veem o relato.

Inclua, se possível:

- o que está vulnerável (regra da norma, comando do ferramental, runbook, instalador) e em qual
  versão;
- como reproduzir;
- o impacto que você imagina;
- uma sugestão de correção, se tiver.

Não envie dados reais da sua rede (IPs públicos, chaves, arquivos de definição completos).

## O que esperar

- Confirmação do recebimento em até **5 dias úteis**.
- Uma avaliação inicial e o plano de correção, conversados no próprio relato.
- Crédito no aviso de segurança publicado, se você quiser.

## Versões que recebem correções

| Versão | Correções de segurança |
|---|---|
| `main` (próxima versão) | sim |
| Linha estável mais recente | sim, depois do lançamento da 1.0 |
| Linhas anteriores | caso a caso, conforme a gravidade |

Até o lançamento da 1.0, só a `main` recebe correções.

## Escopo

Estão no escopo: a norma, o ferramental `hibex-sivn`, o instalador, os templates e a
documentação deste repositório.

Estão fora do escopo: vulnerabilidades do Ubuntu, WireGuard, UFW, Docker, Kamal, restic ou de
outros projetos usados pelo SIVN (relate ao projeto correspondente), e problemas na
configuração da rede de uma equipe que não decorram da norma ou do ferramental.
