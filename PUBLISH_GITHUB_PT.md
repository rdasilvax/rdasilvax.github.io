# Publicar o repositório académico no GitHub Pages

Versão preparada: 1.12 (6 de dezembro de 2026).

Este repositório foi preparado para `https://rdasilvax.github.io/`. O WordPress continua a ser o website pessoal principal; o GitHub Pages é um repositório complementar que disponibiliza conteúdos académicos também em HTML, Markdown e dados estruturados.

## 1. Descompactar o pacote

Descarrega `rdasilvax_academic_repository_v1_12.zip` e extrai os ficheiros. Dentro da pasta extraída deves encontrar `index.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, o ficheiro oculto `.nojekyll` e as pastas `academic`, `metadata`, `scripts`, `validation`, `pt` e `en`. **Não publiques apenas o ZIP.**

## 2. Enviar para o repositório certo

Abre `https://github.com/rdasilvax/rdasilvax.github.io` e confirma que estás no ramo `main`. Através da opção **Add file > Upload files**, envia os conteúdos extraídos para a raiz do repositório, preservando as pastas e o ficheiro oculto `.nojekyll`.

Em alguns computadores Mac, os ficheiros ocultos só aparecem no Finder depois de usar `Cmd + Shift + .`. Se o GitHub não aceitar uma pasta ao arrastar, podes usar o GitHub Desktop ou `git` para preservar a estrutura de diretórios. Ao concluir, escolhe **Commit changes**.

## 3. Confirmar a publicação

Em **Settings > Pages**, confirma **Deploy from a branch**, ramo `main`, pasta `/ (root)`. A configuração já tinha sido preparada anteriormente, mas deve ser confirmada após o envio.

Depois, verifica estes endereços:

- `https://rdasilvax.github.io/`
- `https://rdasilvax.github.io/academic/publications.html`
- `https://rdasilvax.github.io/academic/research-projects.html`
- `https://rdasilvax.github.io/academic/profile.html`
- `https://rdasilvax.github.io/sitemap.xml`
- `https://rdasilvax.github.io/llms.txt`
- `https://rdasilvax.github.io/pt/educacao-guine-bissau.html`
- `https://rdasilvax.github.io/pt/base-dados-educacao-guine-bissau.html`
- `https://rdasilvax.github.io/pt/publicacoes-educacao-guine-bissau.html`

Os endereços devem devolver páginas ou ficheiros públicos, sem erro 404. Se ainda não estiverem disponíveis, confirma no separador **Actions** se a publicação terminou e se houve erros. A validação local não substitui esta verificação.

## 4. Ligar o WordPress ao repositório

No WordPress, atualiza o texto da página inicial, que ainda mostra funções profissionais desatualizadas. Mantém a informação sobre o teu trabalho académico e acrescenta uma ligação explícita para `https://rdasilvax.github.io/`, por exemplo:

`Academic publications, research projects and resources: https://rdasilvax.github.io/`

Podes colocar a mesma ligação na página About ou no menu. Para a audiência lusófona, inclui também uma ligação com o texto «Educação na Guiné-Bissau — base de dados e artigos» para `https://rdasilvax.github.io/pt/educacao-guine-bissau.html`. Encontras uma sugestão pronta a colar no ficheiro `WORDPRESS_LIGACAO_GUINE_BISSAU_PT.md`. Não é necessário transferir o WordPress para o GitHub.

## 5. Google Search Console

Depois de os endereços funcionarem publicamente, adiciona `https://rdasilvax.github.io/` ao Google Search Console usando o método de verificação ao qual tens acesso (por exemplo, um ficheiro HTML). Envia `https://rdasilvax.github.io/sitemap.xml` e verifica a indexação de algumas páginas com a ferramenta de inspeção de URL. Esta etapa **não garante** que as páginas apareçam no Google, nem que sejam utilizadas por sistemas de IA.

## Atualizações futuras

Atualiza as fontes (`academic/*.md`, `metadata/*.json`) de acordo com o README e regenera tudo através de:

```bash
python3 scripts/build_repository.py
python3 scripts/audit_site.py
```

A auditoria verifica ficheiros locais; não verifica a disponibilidade online de todas as páginas externas.
