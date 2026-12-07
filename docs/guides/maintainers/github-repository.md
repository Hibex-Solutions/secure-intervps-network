# Configurar o repositório no GitHub

Roteiro para quem mantém o projeto. A configuração é feita **à mão** no GitHub, por uma pessoa
com permissão de administração na organização `Hibex-Solutions`. Nenhum agente de IA executa
estes passos.

## 1. Criar o repositório

- [ ] Criar `Hibex-Solutions/secure-intervps-network`, **público**, sem README, licença nem
      `.gitignore` (já existem aqui).
- [ ] Adicionar o remoto e enviar a `main`:

  ```sh
  git remote add origin git@github.com:Hibex-Solutions/secure-intervps-network.git
  git push -u origin main
  ```

## 2. Apresentação

Os valores vêm da [visão do produto, seção 17](../../product/vision.md#17-este-repositório).

- [ ] **Description:** *An open, provider-agnostic standard and toolkit to build a secure
      private network across VPSs — Ubuntu Server 26.04, WireGuard mesh, UFW, Docker and
      Kamal — with definition files, diagnose/apply tooling, runbooks and a backup policy.*
- [ ] **Website:** `https://vpsnetwork.hibex.co` (quando o site existir)
- [ ] **Topics:** `wireguard` `vps` `kamal` `docker` `ufw` `ubuntu` `infrastructure`
      `devops` `security` `standard`

## 3. Proteção da `main`

Em **Settings → Rules → Rulesets**, uma regra para a `main`:

- [ ] exigir pull request, com pelo menos uma aprovação;
- [ ] exigir a revisão dos donos do código (`CODEOWNERS`);
- [ ] bloquear push forçado e exclusão da branch;
- [ ] exigir os checks de CI, quando existirem.

## 4. Donos do código

- [ ] Confirmar que o usuário em [`.github/CODEOWNERS`](../../../.github/CODEOWNERS) tem acesso
      de escrita ao repositório. Sem esse acesso, o GitHub mostra o arquivo como inválido.
- [ ] Quando houver mais mantenedores, criar um time na organização (por exemplo,
      `sivn-maintainers`), dar a ele acesso de escrita e trocar o usuário pelo time.

## 5. Segurança

- [ ] **Settings → Code security**: ativar *Private vulnerability reporting* (o
      [`SECURITY.md`](../../../SECURITY.md) depende disso).
- [ ] Ativar *Dependabot alerts* e *Secret scanning* com *push protection*.

## 6. Comunidade

- [ ] Ativar **Discussions** (o [`SUPPORT.md`](../../../SUPPORT.md) aponta para ele) com as
      categorias "Dúvidas", "Ideias" e "Anúncios".
- [ ] Criar os rótulos usados pelos formulários de issue: `bug`, `proposal`, `documentation`.
- [ ] Publicar o endereço de contato do código de conduta e atualizar o
      [`CODE_OF_CONDUCT.md`](../../../CODE_OF_CONDUCT.md), quando a Hibex definir o endereço.

## 7. Site (quando a mudança do site chegar)

- [ ] **Settings → Pages**: publicar a partir da branch `gh-pages`.
- [ ] Domínio personalizado `vpsnetwork.hibex.co`, com o registro CNAME no DNS da Hibex e
      *Enforce HTTPS*.
