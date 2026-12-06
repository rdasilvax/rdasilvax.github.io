# Auditoria da descoberta em português: educação na Guiné-Bissau — v1.12

Data: 6 de dezembro de 2026. Revisão de conteúdo editorial e da estrutura do pacote; não é uma confirmação de publicação ou indexação em motores de busca.

## Objetivo e abordagem

O site académico mantém a navegação geral em inglês, mas inclui agora seis páginas temáticas completas (três em português e três correspondentes em inglês). O público principal desta expansão são estudantes e investigadores que procuram informação em português sobre o sistema educativo da Guiné-Bissau, políticas de ensino, currículo, professores, cooperação, acesso à escola, estudos e uma base bibliográfica histórica.

As três páginas portuguesas incluem uma apresentação, uma página de consulta da base de dados 1975–2015 e uma bibliografia selecionada. Cada uma tem conteúdo original em português, um título e descrição específicos, canonical próprio, `hreflang=pt,en,x-default` recíproco e uma versão Markdown. O `sitemap.xml` inclui as seis páginas. Ligações para a entrada portuguesa foram adicionadas à página inicial, à navegação principal, às secções inglesas de publicações, projetos, recursos e especialização, a `llms.txt` e `llms-full.txt`.

## Registos bibliográficos

A seleção contém **18 publicações associadas a Rui da Silva**, das quais **14 artigos**, **3 capítulos** e **1 livro**. As quatro áreas são: (1) mapeamento da investigação; (2) acesso à escola e política educativa; (3) currículo, línguas e memória; (4) cooperação e formação de professores. Os títulos, autores, anos e DOI/URLs são gerados a partir dos 50 registos já existentes em `metadata/publications.json`, com IDs selecionados em `metadata/guinea-bissau.json`. O inventário original continua com 50 referências, 38 DOI e nove projetos.

## Cuidados de interpretação e fontes

- [Base pública da RELAAPPE, em português](https://www.relaappe.fe.unicamp.br/pt-br/base-de-dados-mapeamento-da-investigacao-em-educacao-na-guine-bissau-de-1975-a-2015): apresenta atualmente **139 registos** e disponibiliza pesquisa/filtro por ano. Foram observados em 6 de dezembro de 2026.
- [Silva e Oliveira (2017), International Journal of Educational Development](https://doi.org/10.1016/j.ijedudev.2017.09.003): o resumo apresenta **148 estudos analisados**. Os dois números são assinalados separadamente; a razão para a diferença não foi apurada.
- [Silva e Oliveira (2023), CEAUP](https://doi.org/10.21747/9789898156341/qua): livro sobre quatro décadas de investigação em educação na Guiné-Bissau, publicado em dezembro de 2023.
- [Página original do autor com informação sobre o ficheiro](https://rdasilvax.home.blog/database-map-the-education-research-terrain-in-guinea-bissau-from-1975-to-2015/): é ligada, mas o formato/estado atual do ficheiro de descarga não foi verificado neste trabalho.
- [Google Search Central: versões localizadas](https://developers.google.com/search/docs/specialty/international/localized-versions): recomenda URLs próprios para línguas distintas e links `hreflang` equivalentes, recíprocos. O Google avalia a língua a partir do conteúdo visível, não de uma lista de palavras-chave.
- [Google Search Central: dados estruturados Dataset](https://developers.google.com/search/docs/appearance/structured-data/dataset): o registo do catálogo histórico é descrito com metadata `Dataset` e URL da RELAAPPE; não foi inventada uma licença aberta nem um ficheiro de distribuição.

Uma página de recursos sobre a Guiné-Bissau não deve ser confundida com um conjunto de dados estatísticos atuais sobre o país. O catálogo inclui obras de diferentes autores e tipos; a seleção de 18 referências, por sua vez, é específica das publicações em que Rui da Silva participa.

## SEO e sistemas de IA: limites

As páginas em português ajudam a tornar compreensível a pertinência dos documentos para pesquisas em português. Links, identidade académica, metadata e conteúdo localizável em HTML são sinais de descoberta convencionais; `llms.txt` funciona apenas como índice opcional e experimental. Não há garantia de indexação, posição nos resultados, utilização ou citação por assistentes de IA. O domínio não foi atualizado pelo pacote; é necessário publicar os ficheiros no GitHub, abrir as URLs reais e configurar/consultar Google Search Console.

## Próxima intervenção editorial opcional

Após publicação, acrescentar no WordPress uma ligação contextual para `https://rdasilvax.github.io/pt/educacao-guine-bissau.html`, idealmente na página sobre a base de dados e na página de apresentação, com texto de ligação em português. Um texto pronto a adaptar está em `WORDPRESS_LIGACAO_GUINE_BISSAU_PT.md`.
