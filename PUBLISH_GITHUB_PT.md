# Publicar a versão 1.13 no GitHub Pages

## Objetivo

WordPress (`https://rdasilvax.home.blog/`) = apresentação académica e profissional principal. GitHub Pages (`https://rdasilvax.github.io/`) = bibliografia em formatos reutilizáveis, bases de dados, protocolos de investigação e coleção temática em português sobre a Guiné-Bissau.

## Carregar os ficheiros

1. Descompacta `rdasilvax_repositorio_complementar_v1_13.zip`.
2. Abre `https://github.com/rdasilvax/rdasilvax.github.io`, no ramo `main`.
3. Seleciona **Add file → Upload files** e carrega o **conteúdo** da pasta extraída para a raiz do repositório. Mantém `index.html`, `sitemap.xml`, `robots.txt`, `llms.txt` e as pastas `academic/`, `pt/`, `en/`, `metadata/`, `scripts/`, `templates/` e `validation/` nas respetivas posições. O ficheiro oculto `.nojekyll` também deve ficar na raiz.
4. Confirma o commit e, se necessário, verifica `Settings → Pages`: ramo `main`, `/(root)`.

O GitHub substitui ficheiros com o mesmo caminho ao receber as novas versões. Os cinco antigos endereços HTML de perfil, consultoria e liderança continuam a existir, agora como páginas de encaminhamento com `noindex,follow`; não deves apagá-los nem submeter esses endereços à indexação.

## Verificações após publicar

- `https://rdasilvax.github.io/` — agora é um índice de recursos, não uma segunda biografia.
- `https://rdasilvax.github.io/academic/publications.html` — bibliografia.
- `https://rdasilvax.github.io/academic/datasets-and-resources.html` — recursos.
- `https://rdasilvax.github.io/pt/educacao-guine-bissau.html` — coleção em português.
- `https://rdasilvax.github.io/pt/base-dados-educacao-guine-bissau.html` — base de dados.
- `https://rdasilvax.github.io/pt/publicacoes-educacao-guine-bissau.html` — artigos.
- `https://rdasilvax.github.io/sitemap.xml` — 9 URLs (antes eram 14; é intencional).
- `https://rdasilvax.github.io/academic/profile.html` — página curta que remete para o WordPress.

## Search Console

Mantém as propriedades **WordPress** e **GitHub Pages** separadas. Após a publicação, confirma que o sitemap do GitHub é obtido com êxito e contém **nove** páginas HTML. Não precisas de cancelar os pedidos de indexação anteriores, mas as cinco páginas de navegação deixarão de ser indexáveis por decisão editorial. Continua a dar prioridade à bibliografia, aos recursos e à coleção sobre a Guiné-Bissau. Aguarda a atualização dos relatórios; não são imediatos.

## WordPress

O HTML completo da página inicial, com **apenas o bloco final sobre o GitHub alterado**, é fornecido separadamente como `rdasilvax_wordpress_home_v1_13.html`. Podes colá-lo no único bloco de HTML personalizado da página inicial. Mantém a restante página inalterada.


## Validar a licença CC BY 4.0 no Google Search Console (v1.14)

Após publicar a versão 1.14, abre as páginas `pt/base-dados-educacao-guine-bissau.html` e `en/guinea-bissau-education-database.html`. Confirma que ambas apresentam a licença CC BY 4.0. No Search Console, abre **Dados estruturados de Conjuntos de dados**, consulta o problema **Campo "license" em falta** e seleciona **Validar correção**. O relatório poderá demorar algum tempo a atualizar.
