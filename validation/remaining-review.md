# Validação bibliográfica — auditoria v1.4 e adenda v1.5

**Rui da Silva · Repositório académico rdasilvax · 6 de dezembro de 2026**

## Adenda de 6 de dezembro de 2026 — versão 1.5

O autor, Rui da Silva, confirmou expressamente que os 11 registos **024, 028, 029, 030, 043, 044, 045, 046, 047, 049 e 050** não têm DOI próprio. Esta declaração ficou registada nos metadados como `no_doi_author_confirmed`, com data e proveniência da confirmação do autor. Mantêm-se `doi: null` e o estado de verificação bibliográfica `source_verified`.

A confirmação refere-se a cada publicação identificada: no registo 043, ao capítulo; nos registos 049 e 050, às próprias recensões. Não altera os ISBN das edições do livro nem os identificadores das obras recenseadas. O registo 032, verificado anteriormente pela ficha técnica, não integra esta confirmação.

Foram encerradas apenas as quatro pendências explícitas sobre existência de DOI nos registos 024, 028, 029 e 030. Os restantes sete já não tinham esse item de pendência. As pesquisas anteriores, as fontes consultadas e as respetivas notas conservam-se como histórico. A proveniência da nova informação é a declaração do autor; não é atribuída à Crossref ou às editoras.

Esta adenda conserva os campos de citação das 50 publicações e os 38 DOI principais existentes. Os outros 39 objetos de publicação permanecem integralmente iguais aos da versão 1.4. A auditoria abaixo e a verificação do pacote no final documentam a etapa histórica v1.4; o estado relativo a DOI destes 11 registos incorpora agora esta confirmação.

## Resultado do passo original — v1.4

Foram revistos os 19 registos que aguardavam verificação individual na versão 1.3. As correções estão integradas no pacote v1.4. O inventário conserva as mesmas 50 publicações; não foram acrescentadas publicações novas nem criado um segundo registo para uma obra com dois DOI.

| Indicador | Resultado |
|---|---:|
| Registos revistos neste passo | 19 |
| DOI principais acrescentados | 8 |
| Novos DOI com registo exato Crossref e redirecionamento doi.org | 8 de 8 |
| Publicações com DOI principal verificado, no total | 38 de 50 |
| Registos revistos por fontes nesta etapa, sem DOI próprio encontrado | 11 |
| Livro já verificado pela ficha técnica fornecida pelo autor | 1 |
| Registos com identidade bibliográfica verificada, após as três etapas | 50 de 50 |
| Registos inteiros ainda sem revisão individual | 0 |
| Registos anteriores conservados sem alteração no JSON | 31 |

**O alcance de “verificado” é a identidade da publicação e os campos sustentados pelas fontes indicadas.** Não significa que o inventário represente o currículo completo, que todos os campos possíveis estejam disponíveis, nem que a disponibilização deste pacote garanta indexação. Permanecem limitações pontuais explicitadas abaixo.

## Correções com maior impacto

- **Autoria do PEPIP:** cinco autores, incluindo Isaiete Jabula, com a ordem da ficha técnica final. A referência anterior tinha quatro.
- **Identificadores exatos:** oito DOI acrescentados; os DOI de livros, capítulos e recensões são tratados de acordo com a obra que identificam.
- **Artigo de Configurações:** DOI atual .3283 como principal; .2930 documentado como alternativo para a mesma publicação, sem duplicação.
- **Capítulo sobre Amílcar Cabral:** corrigido o título do livro de acolhimento, confirmado o DOI terminado em -13 e evitada a confusão com o capítulo diferente terminado em -14.
- **Nomes e títulos:** distinguidos Rui da Silva e Rosa Silva; corrigidos quatro títulos em detalhes de pontuação, palavras ou atribuição, sem alterar anos de citação nesta etapa.
- **Exportação da FINEDUCA:** conservados simultaneamente o número do artigo 36 e as páginas 1–18 em Markdown, HTML, texto consolidado e BibTeX.

## Oito DOI acrescentados

| Registo | Publicação, em forma abreviada | Âmbito do DOI | DOI |
|---|---|---|---|
| 010 | ODS 4 nas redes sociais | Artigo | [10.21747/0874-2375/afr38a8](https://doi.org/10.21747/0874-2375/afr38a8) |
| 013 | Parceria Global pela Educação e financiamento | Artigo | [10.22491/2236-5907113005](https://doi.org/10.22491/2236-5907113005) |
| 019 | Support for teachers in challenging situations | Artigo | [10.32865/fire202062181](https://doi.org/10.32865/fire202062181) |
| 026 | Currículo, memória e fragilidades | Artigo | [10.4000/configuracoes.3283](https://doi.org/10.4000/configuracoes.3283) |
| 033 | Education privatisation in sub-Saharan Africa | Livro organizado | [10.21747/978-989-8156-35-8/edu](https://doi.org/10.21747/978-989-8156-35-8/edu) |
| 037 | European Foundations and Education in Africa | Capítulo | [10.4324/9781003670056-7](https://doi.org/10.4324/9781003670056-7) |
| 038 | Conclusion: Philanthropy, Governance, and Education Policy Spaces | Capítulo | [10.4324/9781003670056-11](https://doi.org/10.4324/9781003670056-11) |
| 040 | Amílcar Cabral: Memory and Legacy… | Capítulo | [10.4324/9781003204831-13](https://doi.org/10.4324/9781003204831-13) |

Os oito registos exatos foram obtidos da Crossref e confrontados com a identidade da obra. Cada pedido HEAD ao resolvedor doi.org devolveu HTTP 302, sem seguir o redirecionamento. Este teste comprova a resposta do resolvedor; o acesso à página de destino e a disponibilidade do texto integral são questões separadas. Os 30 DOI anteriores têm os seus comprovativos no relatório da etapa v1.3, preservado no pacote.

### Caso dos dois DOI de Configurações

O PDF e a página atuais indicam 10.4000/configuracoes.3283. O identificador 10.4000/configuracoes.2930 também tem registo Crossref, com o mesmo título em português, a mesma ordem de autores e as mesmas páginas. Ambos os resolvedores redirecionam. Na consulta efetuada nesta auditoria, a página antiga /2930 devolveu HTTP 404, enquanto a atual /3283 forneceu o artigo. A Crossref não declara uma relação formal de substituição ou alias. A escolha do DOI principal apoia-se na citação atual do editor; o identificador antigo permanece documentado, sem contar como outra publicação ou como um nono DOI principal acrescentado.

## Critérios de verificação

Foram privilegiadas fichas técnicas, primeiras e últimas páginas dos textos, páginas das revistas, catálogos das editoras e repositórios institucionais. Metadados Crossref incompletos não substituem assinaturas ou títulos mais completos que o editor confirma. As fontes e o método de acesso são registados por publicação em validation/remaining-review.json.

Os anos dos números de revistas foram separados das datas de publicação online, migração de plataformas e copyright. Nos capítulos 037, 038 e 040, a data depositada na Crossref, o lançamento do livro e o copyright são mantidos como eventos distintos. A escolha do ano de publicação do repositório está documentada e não é apresentada como regra universal para todos os estilos de citação.

Uma pesquisa Crossref sem correspondência exata não demonstra inexistência de DOI. Por isso, os 11 registos sem identificador próprio encontrado nesta etapa usam o estado “não encontrado nas fontes consultadas”. O livro Cabral verificado anteriormente conserva o ISBN confirmado na ficha técnica e nenhum DOI inventado.

## Revisão dos 19 registos

### 010 — Objetivo Desenvolvimento Sustentável 4, nas redes sociais. O que se pode concluir? Análise do Twitter de 2020 a 2022

Confirmados Rui da Silva e Carla Delgado, Africana Studia, n.º 38, 2022, pp. 117–125. Acrescentados o DOI específico do artigo e a vírgula depois de «4» no título. O ano online 2023 registado na Crossref fica separado do ano 2022 do número da revista. O DOI do número completo não substitui o DOI do artigo.

**Fontes consultadas:**

- [Africana Studia 38: article PDF](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/download/13360/12065).
- [Africana Studia no. 38 cover](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/download/13362/12066#page=1).
- [CEAUP issue 38 announcement and contents](https://africanos.eu/index.php/en/news/item/594-africana-studia-no-38-%C3%A1frica-e-os-ods-objetivos-com-futuro).
- [Crossref metadata for 10.21747/0874-2375/afr38a8](https://api.crossref.org/works/10.21747/0874-2375/afr38a8).

### 013 — A Parceria Global pela Educação e o Financiamento da Educação: países, atores e contribuições

Confirmados Rui da Silva e Joana Oliveira, volume 11, 2021, artigo 36, pp. 1–18, e o DOI impresso. A indicação do PDF é «Volume 11 – 2021 | n. 36»; a plataforma organiza o ano num volume anual sem um número de fascículo distinto. Guardámos 36 como article_number e 1–18 como pages. O gerador foi corrigido para conservar ambos os campos.

**Fontes consultadas:**

- [FINEDUCA article PDF](https://seer.ufrgs.br/fineduca/article/download/113005/64909).
- [FINEDUCA article landing page](https://seer.ufrgs.br/fineduca/article/view/113005).
- [Crossref metadata for 10.22491/2236-5907113005](https://api.crossref.org/works/10.22491/2236-5907113005).

### 019 — Support for teachers in challenging situations as a factor of change: reflections from a continuing professional development programme in Guinea-Bissau

Confirmados Rui da Silva e Joana Oliveira, FIRE: Forum for International Research in Education, 6(2), 2020, pp. 71–88, e o DOI. A paginação vem do PDF da revista preservado pelo ERIC, porque o registo Crossref não a fornece. O registo exato confirma a data online de 4 de fevereiro de 2020.

**Fontes consultadas:**

- [FIRE article PDF preserved by ERIC](https://files.eric.ed.gov/fulltext/EJ1248140.pdf).
- [IPVC programme annual report](https://www.ipvc.pt/wp-content/uploads/2020/09/RAC-ESE-Educacao-Pre-Escolar-e-Ensino-do-1o-Ciclo-do-EB-2019_20.pdf#page=15).
- [Crossref metadata for 10.32865/fire202062181](https://api.crossref.org/works/10.32865/fire202062181).

### 024 — Sindicalismo, professores e Educação para Todos: reflexões sobre a Guiné-Bissau e Moçambique

O título impresso termina em «Guiné-Bissau e Moçambique»; foi removido o «em» adicional da referência anterior. O PDF distingue Rui da Silva, Rosa Silva e Miguel Filipe Silva, por esta ordem. Mantidos 2017, n.º 28, pp. 143–152. A data de 2020 apresentada pelo OJS não substitui o ano do número impresso. DOI não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [Sindicalismo: publisher PDF](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/download/7606/6974/24660).
- [Sindicalismo: journal landing page](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/view/7606).

### 026 — Currículo, memória e fragilidades: contributos para (re)pensar a educação na Guiné-Bissau

Corrigido «fragilidade» para «fragilidades». Autores: José Carlos Morgado, Júlio Santos e Rui da Silva; Configurações, n.º 17, 2016, pp. 57–77. A página e o PDF atuais designam 10.4000/configuracoes.3283. O DOI 10.4000/configuracoes.2930 também está registado para a mesma obra e fica como identificador alternativo. A relação formal de substituição não é declarada pela Crossref. Mantém-se um único registo. A revista apresenta 17 como número nas suas etiquetas bibliográficas atuais; não se preenchem volume e número com o mesmo valor.

**Fontes consultadas:**

- [Current Configurações article and citation metadata](https://journals.openedition.org/configuracoes/3283).
- [Current publisher PDF title and bibliographic page](https://journals.openedition.org/configuracoes/pdf/3283#page=1).
- [Publisher PDF original printed first page](https://journals.openedition.org/configuracoes/pdf/3283#page=2).
- [Crossref metadata for 10.4000/configuracoes.3283](https://api.crossref.org/works/10.4000/configuracoes.3283).
- [Crossref metadata for 10.4000/configuracoes.2930](https://api.crossref.org/works/10.4000/configuracoes.2930).

### 028 — PASEG II – uma aposta contínua na qualidade e inovação educativa na Guiné-Bissau

Confirmados Júlio Santos, Rui da Silva e Carolina Mendes, nesta ordem, Africana Studia, n.º 22, 2014, pp. 59–72. Datas de submissão ou revisão não são usadas como ano de publicação. Não se expandiu o nome Júlio Santos para além do que a própria assinatura deste artigo fornece. DOI não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [PASEG II: publisher PDF](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/download/7485/6864/24377).
- [PASEG II: journal landing page](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/view/7485).
- [Africana Studia no. 22 (2014) contents](https://ojs.letras.up.pt/index.php/AfricanaStudia/issue/view/514).

### 029 — Globalização e currículo – um caso de estudo na Guiné-Bissau

Confirmados Rui da Silva, título, Africana Studia, n.º 22, 2014, pp. 39–57. O PDF prevalece sobre uma bibliografia secundária que apresenta 39–58. O registo da plataforma em 2020 fica separado do ano 2014 da publicação. DOI não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [Globalização e currículo: publisher PDF](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/download/7483/6863/24374).
- [Globalização e currículo: journal landing page](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/view/7483).

### 030 — Cooperação e Educação Internacional: algumas lições da aprendizagem com o Sul

Confirmada a ordem Júlio Gonçalves dos Santos, Rui da Silva e Rosa Silva; os dois nomes Silva representam pessoas distintas. Global Education Magazine, n.º 1, 2012, pp. 79–85. Título, autores e ano são sustentados pelo editor; a paginação é corroborada pela bibliografia institucional do coautor. O download integral do número através do serviço indicado pelo editor não ficou acessível. DOI não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [Publisher full article](https://globaleducationmagazine.com/cooperacao-e-educacao-internacional-algumas-licoes-da-aprendizagem-com-o-sul/).
- [Publisher issue 1: International Day for the Eradication of Poverty, 17 October 2012](https://globaleducationmagazine.com/global-education-magazine-1/).
- [Publisher announcement/archive of first issue](https://globaleducationmagazine.wordpress.com/2012/12/14/global-education-magazine-1/).
- [CEAUP institutional profile of coauthor Júlio Santos](https://africanos.eu/index.php/pt/es/ceaup-i-d/investigadores/104-julio-pedrosa).

### 033 — Education privatisation in Sub-Saharan Africa: Agendas, policies and trends

Confirmado como livro organizado por Rui da Silva, Theresa Adrião, Thibaut Lauwerier e Rita Locatelli, por esta ordem. A ficha técnica estabelece a primeira edição em outubro de 2024, o CEAUP, ISBN 978-989-8156-35-8 e DOI 10.21747/978-989-8156-35-8/edu. A Crossref regista apenas Rui como editor; a ficha técnica completa prevalece. O DOI acrescentado identifica o livro inteiro.

**Fontes consultadas:**

- [Publisher full book PDF: title and imprint, PDF pages 2–3](https://africanos.eu/images/publicacoes/livros/Livro_12.pdf).
- [Crossref publisher-deposited record: 10.21747/978-989-8156-35-8/edu](https://api.crossref.org/works/10.21747/978-989-8156-35-8/edu).
- [Università Cattolica institutional record: edited book](https://publires.unicatt.it/en/publications/education-privatisation-in-sub-saharan-africa-agendas-policies-an/).

### 037 — European Foundations and Education in Africa: Networks, Geographies, and Policy Spaces

Confirmados Rui da Silva e Aiganym Khamitkhanova, DOI específico 10.4324/9781003670056-7 e pp. 104–123. Completados o subtítulo do livro e os seus editores. A Crossref abrevia o título do capítulo; o índice da editora confirma o título completo conservado. Mantido 2026: data registada do capítulo 21 de julho de 2026; lançamento do volume 30 de julho de 2026; copyright 2027. Removido o aviso antigo de validação pendente.

**Fontes consultadas:**

- [Crossref publisher-deposited record: 10.4324/9781003670056-7](https://api.crossref.org/works/10.4324/9781003670056-7).
- [Routledge parent volume: title, editors, copyright and complete table of contents](https://www.routledge.com/Private-Philanthropy-and-Education-in-the-Global-South-From-Service-Delivery-to-Governance/Ridge-daSilva-Khamitkhanova/p/book/9781041134947).
- [Routledge series catalogue: Private Philanthropy and Education in the Global South](https://www.routledge.com/routledge-research-in-international-and-comparative-education/book-series/rrice).
- [Al Qasimi Foundation institutional publication record](https://publications.alqasimifoundation.com/en/private-philanthropy-and-education-in-the-global-south-from-service-delivery-to-governance?hsLang=en).

### 038 — Conclusion: Philanthropy, Governance, and Education Policy Spaces

Confirmados Rui da Silva e Natasha Ridge, DOI específico 10.4324/9781003670056-11 e pp. 180–183. A Crossref regista somente «Conclusion», mas o índice da editora sustenta o subtítulo completo. Completados título do volume e editores. Mantido 2026, com a mesma distinção de datas do registo 037. Removido o aviso antigo de validação pendente.

**Fontes consultadas:**

- [Crossref publisher-deposited record: 10.4324/9781003670056-11](https://api.crossref.org/works/10.4324/9781003670056-11).
- [Routledge parent volume: title, editors, copyright and complete table of contents](https://www.routledge.com/Private-Philanthropy-and-Education-in-the-Global-South-From-Service-Delivery-to-Governance/Ridge-daSilva-Khamitkhanova/p/book/9781041134947).
- [Routledge series catalogue: Private Philanthropy and Education in the Global South](https://www.routledge.com/routledge-research-in-international-and-comparative-education/book-series/rrice).
- [Al Qasimi Foundation institutional publication record](https://publications.alqasimifoundation.com/en/private-philanthropy-and-education-in-the-global-south-from-service-delivery-to-governance?hsLang=en).

### 040 — Amílcar Cabral: Memory and Legacy in the Language Policy of Guinea-Bissau’s Education System

Confirmados Rui da Silva, Miguel Filipe Silva e Rui Jorge Semedo; DOI 10.4324/9781003204831-13; pp. 193–211. O título do volume foi atualizado para o título publicado: Amílcar Cabral and the PAIGC’s Binational Struggle for the Independence of Guinea-Bissau and Cabo Verde. Mantido 2025; a data registada do capítulo é 15 de novembro de 2025, o lançamento do volume é 8 de dezembro de 2025 e o copyright é 2026. O DOI terminado em -14 pertence a outro capítulo, por Paulo Cunha e Catarina Laranjeiro, embora ambos tenham «Amílcar Cabral» como título abreviado. O DOI sem sufixo identifica o livro inteiro.

**Fontes consultadas:**

- [Crossref publisher-deposited record: 10.4324/9781003204831-13](https://api.crossref.org/works/10.4324/9781003204831-13).
- [Routledge parent volume: published title, editors, copyright and chapter table of contents](https://www.routledge.com/amilcar-cabral-and-independence-in-africa-a-binational-struggle/barros-almadaesantos/p/book/9781003204831).
- [Routledge series catalogue: parent release 8 December 2025](https://www.routledge.com/the-routledge-global-1960s-and-1970s-series/book-series/globalsixties).
- [NOVA institutional record for the parent edited volume](https://novaresearch.unl.pt/en/publications/am%C3%ADlcar-cabral-and-the-paigcs-binational-struggle-for-the-indepen/).
- [CiênciaVitae: Miguel Filipe Silva chapter record](https://www.cienciavitae.pt/921C-933F-063D).

### 043 — Políticas de cooperação para o desenvolvimento de Portugal no contexto educacional. Reflexões sobre a Guiné-Bissau

O livro oficial confirma Rui da Silva, Júlio Gonçalves dos Santos e José Augusto Pacheco; ano 2017; capítulo pp. 75–97; quatro organizadores do volume; coedição Universidade Federal do Pará / Edições Uni-CV. A página 98 está em branco e não é incluída. Foram identificados quatro ISBN de edições do livro, com país e formato explícitos. O ISBN principal da exportação identifica a edição eletrónica de Cabo Verde; os outros ficam como alternativos. Nenhum desses ISBN é apresentado como identificador exclusivo do capítulo. DOI do capítulo não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [UFPA official full book PDF: title, imprint and chapter pp. 75–97](https://livroaberto.ufpa.br/bitstreams/6f28bd9a-b981-4f93-93e4-686d4651a468/download).
- [UFPA Livro Aberto institutional record](https://livroaberto.ufpa.br/items/5682f526-abcd-44fe-ac30-0c238cce03d0).
- [UFPA Livro Aberto complete metadata](https://livroaberto.ufpa.br/items/5682f526-abcd-44fe-ac30-0c238cce03d0/full).

### 044 — Multistakeholderism in global education governance: losses for democracy, profits for business

A ficha técnica confirma Rui da Silva, Camilla Croso e Giovanna Modé Magalhães como autores, por esta ordem; Transnational Institute, Amesterdão, setembro de 2023. Gonzalo Berrón surge como editor e não foi acrescentado à autoria. Foram adicionados nomes completos, mês e ligações primárias. Não se identificaram DOI ou ISBN na ficha consultada.

**Fontes consultadas:**

- [TNI report: cover and publication credits](https://www.tni.org/files/2023-09/%20Multistakeholderism%20in%20global%20education%20governance%20TNI.pdf).

### 045 — Perfil do Estudante dos PALOP nas Instituições do Ensino Superior em Portugal: caracterização, expetativas, constrangimentos (2015–2021)

A ficha técnica do relatório final PEPIP apresenta cinco autores: Clara Carvalho; Filipe Santos; Isaiete Jabula; Maria Antónia Barreto; Rui da Silva. O pacote tinha quatro nomes e outra ordem. Foi acrescentada Isaiete Jabula, corrigida a ordem e completadas as iniciais de Maria Antónia Barreto. Mantidos 2023 e CEI-Iscte. Não se confundiu esta autoria com a ordem de autores de artigos posteriores do mesmo projeto. Não se identificaram DOI ou ISBN na ficha consultada.

**Fontes consultadas:**

- [PEPIP final report: title page and AUTORES/imprint page](https://cei.iscte-iul.pt/wp-content/uploads/2023/11/pepip_final16112023.pdf).

### 046 — Literature search protocol: Mapping African-led Foundational Literacy and Numeracy publications in English, French and Portuguese

A citação sugerida confirma Hélène Binesse, Pauline Rose e Rui da Silva, por esta ordem; REAL Centre, University of Cambridge; primeira edição, novembro de 2023. A participação de parceiros ou financiadores não altera a autoria nem o editor indicado na citação. Não se identificaram DOI ou ISBN nos créditos consultados.

**Fontes consultadas:**

- [REAL Centre literature search protocol: cover, author roles, imprint and suggested citation](https://www.educ.cam.ac.uk/centres/real/researchprojects/ongoing/mapping-education-sub-saharan-africa/Literature-search-protocol-mapping-FLN-research-in-languages.pdf).

### 047 — Portugal’s Process for Incorporating the SDGs in Education

Confirmados Rui da Silva, título, NORRAG News, n.º 54, p. 93. A capa indica dezembro de 2016 e a ficha técnica distingue a disponibilização online em janeiro de 2017. Mantido 2016 para a citação e o agrupamento como contributo para relatório/análise de políticas. 54 é o número da publicação; as páginas 94–95 não fazem parte deste texto. Não se identificaram DOI ou ISBN nos créditos consultados.

**Fontes consultadas:**

- [NORRAG News 54: contents and Rui da Silva contribution, p. 93](https://pure.au.dk/ws/files/108443910/NORRAG_News_54.pdf#page=93).
- [NORRAG News 54: cover and imprint](https://pure.au.dk/ws/files/108443910/NORRAG_News_54.pdf).

### 049 — Global Learning and International Development in the Age of Neoliberalism

O título formal da recensão é Global Learning and International Development in the Age of Neoliberalism. O prefixo «Stephen McCloskey.» foi retirado do título: esse é o autor do livro recenseado. Os autores da recensão são Rui da Silva e La Salete Coelho; Sinergias, n.º 14, julho de 2022, pp. 139–142. Mantida a categoria review, acrescentando o subtipo bookreview. As 188 páginas e os identificadores do livro não são atribuídos à recensão. DOI próprio não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [Sinergias official review article](https://sinergiased.org/global-learning-and-international-development-in-the-age-of-neoliberalism/).
- [Sinergias review PDF, issue 14, pp. 139–142](https://sinergiased.org/wp-content/uploads/2022/07/Global-Learning-and-International-Development-in-the-Age-of-Neoliberalism.pdf).

### 050 — Sónia Vaz Borges. Militant Education, Liberation Struggle, Consciousness: The PAIGC education in Guinea Bissau 1963–1978

A página oficial inclui «Sónia Vaz Borges.» no título publicado da recensão; esse prefixo foi conservado. Rui da Silva é o único autor da recensão. Confirmados Africana Studia, n.º 34, 2020, pp. 207–208; a data online de 1 de junho de 2021 fica separada. Mantida a categoria review, acrescentando o subtipo bookreview. As 268 páginas indicadas no cabeçalho são do livro recenseado. DOI próprio não encontrado nas fontes consultadas.

**Fontes consultadas:**

- [Africana Studia official review record](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/view/10517).
- [Africana Studia review PDF, pp. 207–208](https://ojs.letras.up.pt/index.php/AfricanaStudia/article/download/10517/9608/35467).

## ISBN do volume do capítulo 043

Todos pertencem ao livro Educação Superior, Desenvolvimento e Cooperação Sul-Sul. O PDF oficial identifica país e suporte; a exportação usa a edição eletrónica de Cabo Verde como ISBN principal e conserva as restantes alternativas no JSON.

| ISBN | Edição do livro | Representação |
|---|---|---|
| 978-989-8707-41-3 | Eletrónica, Cabo Verde | Principal neste registo |
| 978-85-63728-50-0 | Eletrónica, Brasil | Alternativo |
| 978-989-8707-40-6 | Impressa, Cabo Verde | Alternativo |
| 978-85-63728-48-7 | Impressa, Brasil | Alternativo |

O dígito de controlo de cada ISBN foi validado. Esta verificação aritmética confirma a coerência da transcrição; a associação à edição vem da ficha técnica, não do cálculo.

## Limitações que permanecem

- Nos registos **003** e **048**, já revistos na etapa anterior, não foi confirmado volume/número final. Os metadados disponíveis de publicação online e as respetivas notas foram preservados.
- No capítulo **035**, também revisto anteriormente, não foi confirmado um intervalo de páginas; o capítulo integra um handbook online em desenvolvimento.
- No registo **026**, a equivalência bibliográfica dos dois DOI é sustentada, mas não existe relação formal de substituição declarada na Crossref.
- Para **030**, a paginação depende da bibliografia institucional do coautor, porque o exemplar integral indicado pelo editor não ficou acessível. A limitação está indicada no registo.
- A pendência sobre existência de DOI nos 11 registos identificados na adenda foi encerrada por confirmação expressa do autor em 6 de dezembro de 2026. As pesquisas anteriores permanecem documentadas como histórico. Nenhum identificador de livro recenseado foi atribuído à recensão.
- A cobertura do currículo e a atualidade da biografia, afiliações, projetos e restantes secções académicas não foram reavaliadas nesta etapa bibliográfica.

## Implementação no pacote

metadata/publications.json é a fonte das quatro vistas bibliográficas: academic/publications.md, metadata/publications.bib, llms-full.txt e a secção Publications de index.html. O gerador Python foi atualizado para contar registos verificados por fontes, preservar artigo e páginas simultaneamente, identificar o ISBN do livro que contém um capítulo e representar o subtipo das recensões. As restantes secções do HTML e os seis outros textos académicos mantêm-se.

Os documentos validation/doi-review.md e validation/doi-review.json conservam o resultado histórico da etapa v1.3. Este relatório conserva a auditoria v1.4, com a adenda v1.5 sobre a confirmação do autor; o mesmo estado está registado em validation/remaining-review.json e metadata/publications.json. Na etapa v1.4, as notas antigas sobre capítulos por verificar foram substituídas nos registos então revistos.

## Verificação histórica do pacote v1.4

Os resultados seguintes pertencem à verificação do pacote v1.4. Documentam esse ponto de controlo anterior; a presente adenda não os apresenta como uma nova verificação do pacote v1.5.

- 50 registos e 50 IDs únicos; 38 DOI principais preenchidos e distintos.
- Exatamente os 19 registos desta etapa alterados no JSON; os 31 anteriores conservados integralmente.
- 50 entradas BibTeX importadas por Pandoc para CSL JSON, sem avisos; títulos e DOI coincidem com a fonte JSON.
- Artigo 013 conserva número 36 e páginas 1–18; PEPIP conserva cinco autores na ordem correta; livro 033 conserva quatro editores.
- Registo 026 único, com DOI preferido e alternativo separados; recensões 049/050 sem identificadores indevidamente herdados dos livros.
- 12 ISBN-13 distintos com dígito de controlo válido, incluindo os alternativos de edições.
- As quatro vistas bibliográficas são consistentes; uma segunda execução do gerador não altera os ficheiros.
- 19 referências locais do HTML verificadas; os seis restantes documentos académicos e o HTML fora da bibliografia permanecem iguais à v1.3.
- Ficheiros públicos revistos para excluir caminhos de trabalho e identificadores internos de ferramentas.
- ZIP final com 23 ficheiros, .nojekyll incluído, integridade CRC validada e conteúdos comparados com a pasta preparada.

## Utilização

O ZIP contém o pacote completo atualizado, com a estrutura de pastas e .nojekyll. Para uma publicação futura, devem ser usados os conteúdos extraídos do ZIP. Esta entrega disponibiliza os ficheiros revistos; não constitui confirmação de publicação no site em produção.

Na conclusão da auditoria v1.4, o passo seguinte recomendado foi verificar profile.md e person.jsonld: nome público, afiliação atual, ORCID, áreas de investigação e ligações institucionais devem ser coerentes e sustentados por fontes.
