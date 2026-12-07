# Configurar o repositório no GitHub

Roteiro para quem mantém o projeto. A configuração é feita **à mão** no GitHub, por uma pessoa
com permissão de administração na organização `Hibex-Solutions`. Nenhum agente de IA executa
estes passos.

Os nomes de menus e botões estão como aparecem na interface do GitHub, em inglês. O GitHub
renomeia telas com alguma frequência; por isso cada seção traz também o **link direto** da
página. Se uma opção aparecer desabilitada com um aviso de que é gerenciada pela organização,
quem administra a organização precisa liberá-la ou aplicá-la (veja a seção 5).

Endereço base dos links: `https://github.com/Hibex-Solutions/secure-intervps-network`.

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
Na página inicial do repositório, clique na engrenagem ao lado de **About** (coluna da direita).

- [ ] **Description:** *An open, provider-agnostic standard and toolkit to run web software
      on a small, secure private network of VPSs — Ubuntu Server 26.04, WireGuard mesh, UFW,
      Docker and Kamal — with definition files, diagnose/apply tooling, runbooks and a backup
      policy.*
- [ ] **Website:** `https://vpsnetwork.hibex.co`, só **quando o site existir**. Até lá, deixe
      vazio para não levar visitantes a um endereço que não responde.
- [ ] **Topics:** `wireguard` `vps` `kamal` `docker` `ufw` `ubuntu` `infrastructure`
      `devops` `security` `standard` `web` `web-applications`
- [ ] Em **Include in the home page**, desmarcar *Packages* e *Deployments* (não usamos); manter
      *Releases*.

## 3. Recursos e pull requests

Página: **Settings → General** (`/settings`).

Em **Features**:

- [ ] **Wikis:** desmarcar. A documentação vive no repositório, em `docs/`, e vai para o site.
- [ ] **Issues:** manter marcado.
- [ ] **Discussions:** marcar (detalhes na seção 6).
- [ ] **Projects** e **Sponsorships:** desmarcar, a menos que a Hibex decida usá-los.

Em **Pull Requests**:

- [ ] Deixar só **Allow squash merging** marcado, com *Default commit message* em
      **Pull request title and description**. Cada PR vira um commit na `main`, e o título do PR,
      no formato do Conventional Commits, vira a mensagem do commit.
- [ ] Desmarcar **Allow merge commits** e **Allow rebase merging**.
- [ ] Marcar **Always suggest updating pull request branches** e
      **Automatically delete head branches**.

## 4. Donos do código

Página: **Settings → Collaborators and teams** (`/settings/access`).

- [ ] Confirmar que o usuário em [`.github/CODEOWNERS`](../../../.github/CODEOWNERS) tem papel
      **Write**, **Maintain** ou **Admin** no repositório (direto ou por um time). Quem é
      *owner* da organização já tem **Admin** em todos os repositórios e **não aparece** nesta
      lista; isso é normal.
- [ ] Conferir se o GitHub aceitou o arquivo. A forma mais confiável é a API, que lista os erros
      encontrados (a resposta esperada é `{"errors": []}`):

  ```sh
  curl -s https://api.github.com/repos/Hibex-Solutions/secure-intervps-network/codeowners/errors
  ```

  Na página do arquivo no GitHub, um erro aparece sublinhado, com a explicação ao passar o mouse.
- [ ] Quando houver mais mantenedores, criar um time na organização (por exemplo,
      `sivn-maintainers`), dar a ele acesso de escrita e trocar o usuário pelo time.

## 5. Proteção da `main`

Página: **Settings → Rules → Rulesets** (`/settings/rules`). Use *rulesets*, não a tela antiga
de *Branches → Branch protection rules*.

> **Atenção, com um único mantenedor:** o GitHub não deixa quem abriu o PR aprovar o próprio PR.
> Exigir uma aprovação e a revisão dos donos do código, sem a lista de exceções abaixo, impede
> qualquer merge. A exceção para administradores, só em pull requests, mantém o fluxo por PR e
> libera o merge.

- [ ] Clicar em **New ruleset → New branch ruleset**.
- [ ] **Ruleset Name:** `main`.
- [ ] **Enforcement status:** *Active*.
- [ ] **Bypass list → Add bypass:** escolher **Repository admin** e, ao lado dele, mudar de
      *Always allow* para **For pull requests only**. Assim, nem administradores fazem push
      direto na `main`, mas podem fazer o merge de um PR sem aprovação de outra pessoa.
- [ ] **Target branches → Add target → Include default branch**.
- [ ] Em **Branch rules**, marcar:
  - [ ] **Restrict deletions**;
  - [ ] **Block force pushes**;
  - [ ] **Require linear history**;
  - [ ] **Require a pull request before merging**, e, em *Show additional settings*:
    - **Required approvals:** `1`;
    - **Dismiss stale pull request approvals when new commits are pushed:** marcado;
    - **Require review from Code Owners:** marcado;
    - **Require conversation resolution before merging:** marcado;
    - **Allowed merge methods:** só *Squash*.
  - [ ] **Require status checks to pass:** deixar desmarcado até existir CI; depois, adicionar
        os checks pelo nome do job.
- [ ] Clicar em **Create**.

Verificação: um `git push` direto na `main` deve ser recusado com a mensagem
`GH013: Repository rule violations found`.

## 6. Segurança

Página: **Settings → Advanced Security** (`/settings/security_analysis`). Em versões anteriores
da interface, a mesma página se chamava *Code security* ou *Code security and analysis*. Em
repositórios públicos, tudo abaixo é gratuito.

- [ ] **Private vulnerability reporting:** *Enable*. O [`SECURITY.md`](../../../SECURITY.md)
      depende disso.
- [ ] **Dependency graph:** manter ativado (vem ativado em repositórios públicos).
- [ ] **Dependabot alerts:** *Enable*.
- [ ] **Dependabot security updates:** *Enable*.
- [ ] **Secret Protection** (em versões anteriores, *Secret scanning*): *Enable*, e depois
      **Push protection:** *Enable*. Com isso, o GitHub recusa um push que contenha um segredo
      conhecido.
- [ ] **Code scanning:** deixar para quando houver código Python (CodeQL).

Se as opções aparecerem desabilitadas com o aviso de uma *security configuration* da
organização, quem administra a organização deve aplicá-la ou ajustá-la em **Organization
settings → Advanced Security → Configurations**. A configuração *GitHub recommended* cobre todos
os itens acima.

Verificação: a aba **Security** do repositório mostra o botão **Report a vulnerability**.

## 7. Comunidade

### Discussions

Depois de marcar *Discussions* na seção 3, abra a aba **Discussions** (`/discussions`).

- [ ] Clicar em **Get started** e publicar a primeira discussão, de boas-vindas. Sugestão de
      texto:

  > **Boas-vindas ao SIVN.** Este é o espaço para dúvidas de uso, ideias e anúncios do projeto.
  > Erros e propostas de mudança vão para as issues; vulnerabilidades, nunca em público (veja o
  > `SECURITY.md`). Não publique o seu `sivn-network.toml` real, IPs de servidores nem chaves.

- [ ] Na coluna da esquerda, clicar no lápis ao lado de **Categories** e deixar três categorias,
      editando as que o GitHub cria:

  | Categoria padrão | Novo nome | Formato |
  |---|---|---|
  | *Q&A* | Dúvidas | *Question / Answer* |
  | *Ideas* | Ideias | *Open-ended discussion* |
  | *Announcements* | Anúncios | *Announcement* (só mantenedores publicam) |

- [ ] Apagar *General*, *Polls* e *Show and tell*.
- [ ] Conferir que o [`SUPPORT.md`](../../../SUPPORT.md) e o
      `.github/ISSUE_TEMPLATE/config.yml` apontam para o Discussions.

### Rótulos

Página: **Issues → Labels** (`/labels`). O GitHub já cria `bug` e `documentation`, usados pelos
formulários de issue.

- [ ] **New label:** nome `proposal`, descrição `Proposta de mudança no padrão, no ferramental
      ou na documentação`, qualquer cor.
- [ ] Opcional: traduzir as descrições dos rótulos padrão para pt-BR.

Verificação: abrir **Issues → New issue** e conferir que os três formulários aparecem e que não
há a opção de issue em branco.

### Código de conduta

- [ ] Conferir que o endereço de contato do
      [`CODE_OF_CONDUCT.md`](../../../CODE_OF_CONDUCT.md), `opensource@hibex.co`, recebe
      mensagens e que alguém da Hibex as acompanha.

Verificação geral: **Insights → Community Standards** (`/community`) deve mostrar todos os itens
marcados.

## 8. Site (quando a mudança do site chegar)

A branch `gh-pages` precisa existir antes destes passos.

- [ ] **Organization settings → Pages → Add a domain:** verificar o domínio `hibex.co` (o GitHub
      pede um registro TXT no DNS). Isso impede que outra conta use o subdomínio.
- [ ] No DNS da Hibex, criar o registro `CNAME` de `vpsnetwork` para
      `hibex-solutions.github.io`.
- [ ] **Settings → Pages** (`/settings/pages`): em **Source**, escolher *Deploy from a branch*,
      branch `gh-pages`, pasta `/ (root)`.
- [ ] **Custom domain:** `vpsnetwork.hibex.co`, esperar a verificação do DNS e marcar
      **Enforce HTTPS**.
- [ ] Preencher o **Website** da seção 2.
