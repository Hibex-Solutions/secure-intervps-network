# Proposal

## Why

Segurança é uma das promessas do SIVN, mas hoje nada liga as regras da norma a uma referência
internacional que organizações reconhecem. Muitas equipes que adotam o padrão estão, ou vão
estar, num caminho de certificação ISO/IEC 27001. Mostrar quais controles do Anexo A as regras
do SIVN ajudam a implementar dá peso à adoção e mostra o que a organização ainda precisa
complementar à medida que cresce. Agora é o momento certo: a norma 0.1.0 existe, e o mapeamento
pode nascer com ela e acompanhar cada mudança daqui em diante.

## What Changes

- Novo guia `docs/guides/iso-controls.md`: "Como as regras do SIVN ajudam a implementar
  controles da ISO/IEC 27001". Ele explica o que isso significa e o que não significa, como usar
  numa organização (Declaração de Aplicabilidade, relatório do `diagnose` como evidência),
  traz o mapeamento controle → regras `SIVN-*` → cobertura e lista o que o SIVN não cobre.
- O mapeamento é publicado como **indicativo**: foi montado a partir das regras e dos títulos
  públicos dos controles, sem conferência no texto oficial da norma. Cada linha pode passar a
  "conferida" quando alguém com acesso ao texto oficial a revisar.
- ADR-0026: o SIVN **apoia** controles, não certifica nem torna uma organização conforme; o
  mapeamento fica numa página única; do texto da ISO, só se citam o número e o título dos
  controles; toda mudança que mexe na norma revisa o mapeamento.
- Regra de manutenção em três lugares: a configuração do OpenSpec (regra de tarefas), o
  `AGENTS.md` e o modelo de pull request.
- Nota na seção 16 da visão (o site): a página ganha destaque na home do site.
- Não altera a norma: nenhum ID `SIVN-*` é criado, alterado ou retirado.

## Capabilities

### New Capabilities

Nenhuma. A mudança é só de documentação e de processo (`skip_specs: true`).

### Modified Capabilities

Nenhuma.

## Impact

- Decisões da visão: D11 (site e documentação versionados), D12 (norma com IDs `SIVN-*`) e
  D28 (foco em software web e equipes pequenas, que é o público do guia).
- ADRs: nova ADR-0026. Relacionadas: [ADR-0004](../../../../docs/adrs/0004-standard-and-specs.md)
  (norma e especificações), [ADR-0005](../../../../docs/adrs/0005-licensing.md) (licenças: a
  documentação é CC BY 4.0, por isso o texto da ISO não pode ser copiado),
  [ADR-0019](../../../../docs/adrs/0019-site.md) (site) e
  [ADR-0021](../../../../docs/adrs/0021-standard-format.md) (formato da norma, que não muda).
- Arquivos novos: `docs/guides/iso-controls.md` e `docs/adrs/0026-iso-controls-mapping.md`.
- Arquivos alterados: `docs/guides/README.md`, `docs/adrs/README.md`,
  `docs/product/vision.md` (seção 16), `openspec/config.yaml` (regra de tarefas), `AGENTS.md`,
  `.github/PULL_REQUEST_TEMPLATE.md`, `CHANGELOG.md` e, se couber, o `README.md` (link para o
  guia).
- Sem código e sem dependências.
