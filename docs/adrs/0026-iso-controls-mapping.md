# ADR-0026 — Mapeamento para controles da ISO/IEC 27001: o SIVN apoia, não certifica

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** D12 (seção 18 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Muitas equipes que adotam o SIVN estão, ou vão estar, num caminho de certificação ISO/IEC
27001. Várias regras da norma correspondem à parte técnica de controles do Anexo A da
ISO/IEC 27001:2022: segurança e segregação de redes, controle de acesso, autenticação,
criptografia, backup e atualizações. Mostrar essa correspondência ajuda quem adota o padrão a
usá-lo numa auditoria e a enxergar o que ainda precisa complementar.

Três restrições moldam a forma de fazer isso:

- A ISO/IEC 27001 certifica o **sistema de gestão da segurança da informação** de uma
  organização, não um produto nem uma configuração. Uma rede SIVN pode implementar a parte
  técnica de alguns controles, mas não torna ninguém "conforme".
- O texto da ISO é pago e protegido por direitos autorais, e a documentação do SIVN é pública
  sob CC BY 4.0 ([ADR-0005](0005-licensing.md)).
- O projeto não tem acesso ao texto oficial da norma.

## Decisão

1. **O SIVN apoia controles.** Os textos do projeto **DEVEM** dizer que as regras do SIVN
   apoiam ou ajudam a implementar controles da ISO/IEC 27001. Eles **NÃO DEVEM** dizer que o
   SIVN, ou quem o adota, é conforme ou certificado.
2. **Uma página única.** O mapeamento fica em
   [`docs/guides/iso-controls.md`](../guides/iso-controls.md), organizado por controle, com o
   que o SIVN faz (IDs `SIVN-*`), o que fica com a organização e o que o SIVN não cobre. Outras
   normas da família entram como seções da mesma página. As regras da norma não ganham um campo
   de referências ([ADR-0021](0021-standard-format.md) não muda).
3. **Direitos autorais.** Do texto da ISO, a página **DEVE** citar só o número e o título em
   inglês de cada controle, como aparecem na edição mapeada. O que o controle pede é descrito
   com as palavras do projeto. O texto dos controles **NÃO DEVE** ser copiado.
4. **Situação por linha.** Cada linha do mapeamento é **indicativa** (montada a partir das
   regras e dos títulos públicos) ou **conferida** (revisada no texto oficial por alguém com
   acesso). A página diz a edição da norma que mapeia.
5. **Manutenção.** Toda mudança que cria, altera ou retira regras da norma **DEVE** revisar o
   mapeamento. A regra fica na configuração do OpenSpec, no `AGENTS.md` e no checklist do pull
   request.

## Alternativas consideradas

- **Dizer que o SIVN "está de acordo" com a ISO/IEC 27001**: soa mais forte, mas é falso no
  sentido da norma e pode prejudicar quem repetir isso numa auditoria.
- **Um campo de referências ISO em cada regra da norma**: muda a anatomia das regras, espalha o
  mapeamento em oito arquivos e duplica a página. Se o site quiser mostrar os controles de cada
  regra, ele pode gerar isso a partir da página.
- **Um arquivo em `docs/standards/`**: a pasta é a norma, com regras e IDs; o mapeamento não é
  normativo.
- **Esperar o acesso ao texto oficial para publicar**: atrasaria um material útil; as linhas
  indicativas, explicadas no topo da página, resolvem com honestidade.

## Consequências

- Quem adota o SIVN pode citá-lo na Declaração de Aplicabilidade como implementação técnica de
  controles e usar o relatório do `diagnose`, quando existir, como evidência.
- Cada mudança da norma ganha uma tarefa a mais: revisar o mapeamento.
- Uma nova edição da ISO/IEC 27001 exige uma mudança do OpenSpec para refazer o mapeamento.
- A mudança do site dá destaque à página na home e pode acrescentar um teste que confira que todo
  ID citado existe na norma.

## Referências

- [ADR-0004](0004-standard-and-specs.md): norma e especificações
- [ADR-0005](0005-licensing.md): licenças
- [ADR-0021](0021-standard-format.md): formato da norma
- [ADR-0023](0023-web-focus-and-small-scale.md): foco em software web e escala pequena
- ISO/IEC 27001:2022, *Information security, cybersecurity and privacy protection —
  Information security management systems — Requirements*: <https://www.iso.org/standard/27001>
