---
name: skill_extração
description: Coleta das notas do Ministério das Relações Exteriores da China (MFA) sobre o Brasil, publicadas EM INGLÊS na seção Activities da página do Brasil do site do MFA, um governo brasileiro por vez (IC FAPESP 2026). Percorre, página a página, todas as páginas da listagem que trazem notas do período (da primeira página do período, conferida, até a primeira página inteira anterior a ele), entra em cada nota e extrai de forma integral página, posição, título, link, data, hora e parágrafos, registrando "(não encontrado)" quando um item não existe. O conteúdo é coletado, gravado e analisado em inglês, sem nenhuma tradução, correção ou padronização; nomes de países, blocos e termos aparecem em inglês também nas tabelas e figuras. Repete a cada 3 s, em looping, os acessos que falham; a nota que não carrega em 2 minutos é pulada e buscada de novo numa segunda passagem, e o banco só é dado como concluído quando não falta nenhuma nota do período. Abastece o banco nota_mfa(AAAA-AAAA).json, um por governo, e exige no mesmo notebook uma análise prévia feita exclusivamente a partir do .json gravado. Registra como ocorreram as extrações já feitas (Lula III e Bolsonaro). Não produz relatório.
etapa: 01
versao: 1.1
data: 2026-12-15
---

# Skill de Extração — Notas do MFA da China sobre o Brasil (Etapa 01)

> **Do que trata esta pasta.** As análises feitas na pasta `notebooks/A_IC FAPESP 2026/Ministry of Foreign Affairs of China/` dizem respeito à **coleta das notas do Ministério das Relações Exteriores da República Popular da China (*Ministry of Foreign Affairs*, MFA) sobre o Brasil**, publicadas em inglês em <https://www.fmprc.gov.cn/eng/gjhdq_665435/3447_665449/3473_665008/3475_665012/index.html> (*Countries and Regions › South America › Brazil › Activities*), e à análise desses dados, um governo brasileiro por vez.

> **Aplicação obrigatória.** Toda coleta de notas do MFA feita nesta pasta **deve** passar por esta skill. Nenhuma coleta pode ser feita fora deste protocolo, de forma parcial ou por atalho. Sempre que for pedido um comando de coleta, de análise prévia ou de criação de notebook nesta pasta, o agente lê esta skill antes de começar e a cumpre por inteiro.

> ⚠️ **A DECISÃO DO PESQUISADOR É A ÚLTIMA E ESTÁ ACIMA DE TUDO.** Ela prevalece sobre qualquer regra desta skill, sobre o que já foi feito nos notebooks e sobre qualquer julgamento do agente. Os comandos já dados estão na seção 2 e são obrigatórios; um comando novo prevalece inclusive sobre eles. O agente não reinterpreta, não "melhora" e não deixa de cumprir um comando por achar outra solução mais adequada. Se enxergar um risco para o método, cumpre e menciona o risco em uma linha. Se o comando for ambíguo, pergunta; não escolhe pelo pesquisador.

> ⚠️ **AS NOTAS ESTÃO EM INGLÊS, O CONTEÚDO USADO É O INGLÊS E A ANÁLISE DOS DADOS É FEITA EM INGLÊS, SEM TRADUÇÃO.** O texto em inglês publicado pelo MFA é o dado da pesquisa. Ele é coletado, gravado, buscado, contado, classificado e citado em inglês. **Nenhuma tradução é feita por iniciativa do agente**, nem de um título numa tabela, nem do nome de um país numa figura, nem de uma expressão diplomática numa explicação. Traduzir é escolher um sentido, e uma escolha não registrada enfraquece o método: quem lê deixa de saber se a palavra analisada é do MFA ou do agente. As regras estão na seção 1.6 e valem para todas as etapas (comando do pesquisador de 2026-12-14).

> ⚠️ **INTEGRALIDADE.** A coleta **percorre todas as páginas** da listagem que trazem notas do período, da primeira até a primeira página inteira de notas anteriores a ele (seção 4.2), **entra em todas as notas** do período e extrai o corpo de cada uma **de maneira integral**. Nenhuma página da listagem é pulada, nenhuma nota do período fica de fora e nenhum parágrafo é resumido, cortado ou omitido. Quando o site cai, a página é pedida de novo a cada 3 s, em looping; só a nota que não carrega em 2 minutos fica para a segunda passagem, e o banco só é dado como concluído quando não falta nenhuma nota do período (seção 4.6).

> ⚠️ **A ANÁLISE PRÉVIA PARTE DO BANCO DE DADOS `.JSON` GRAVADO.** Em todos os notebooks desta pasta, a análise prévia é feita **exclusivamente a partir do arquivo** `nota_mfa(AAAA-AAAA).json`, relido do disco no início da seção de análise. Ela **nunca** usa variáveis da coleta em memória, o site do MFA ou outra fonte. Assim, pode ser refeita a qualquer momento sem coletar de novo (`MODO_COLETA = "não coletar"`), e cada resultado corresponde a um arquivo identificado pelo SHA-256 (seções 6.2 e 6.3).

**Relação com a skill do MRE.** Esta skill adapta ao site do MFA a [`skill_extração.md`](<../Ministério das Relações Exteriores/Notas à Imprensa/skill_extração.md>) da pasta do MRE, versão 1.4, que serviu de protocolo às duas coletas de 2026-12-14. As seções têm a **mesma numeração**: as referências dos notebooks do MFA ao "protocolo, seção 4.6", por exemplo, valem também aqui. O que é diferente está reunido na seção 4.9. Nesta pasta, vale esta skill.

**Vocabulário.** *Nota* é cada publicação da seção *Activities* da página do Brasil (encontros, telefonemas, mensagens, discursos, comunicados). Os dois notebooks de coleta usam a palavra *notícia* para a mesma unidade, e o banco usa a chave `notas`.

---

## 1. Contexto

### 1.1. A pesquisa e o corpus

Esta skill integra o projeto de Iniciação Científica *"As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência Artificial"* (FAPESP, Processo nº 2026/04597-1). As notas do MFA são o contraponto chinês às Notas à Imprensa do Itamaraty: mostram como a chancelaria da China apresenta, para o público externo, a relação com o Brasil, os encontros entre autoridades, a atuação conjunta em foros como o BRICS e o G20 e, mais recentemente, a cooperação em inteligência artificial.

As notas estão **em inglês** e são coletadas e analisadas nesse idioma. O agente não traduz nada (seção 1.6).

**O que o corpus é e o que não é.** Ele reúne o que o próprio MFA classificou na página do Brasil, e não toda a produção do MFA. Disso decorrem dois cuidados:

- Uma nota pode estar na página do Brasil sem citar *Brazil* (12 das 71 notas de 2019–2022 e 11 das 84 de 2023–2026), em geral por tratar do BRICS ou do G20. Ela **entra** no banco: o critério é estar na listagem e ser do período, e não o tema.
- O corpus do MRE reúne todas as Notas à Imprensa, sobre qualquer país; o do MFA, só as da página do Brasil. Frequências dos dois corpora não são comparadas como se tivessem a mesma base. Se o pesquisador comandar a comparação, a diferença de recorte é declarada.

Os dados produzidos aqui sustentam análises e visualizações que entram em relatórios científicos. Por isso, **qualquer falha de coleta (nota faltando, parágrafo perdido, campo trocado, nota duplicada, palavra traduzida) passa para todas as etapas seguintes** e compromete a validade dos resultados.

### 1.2. Rigor acadêmico e metodológico

- Cada comando é executado conforme esta skill e o pedido do pesquisador, sem atalhos.
- O procedimento é **reprodutível**: outra pessoa que rode o mesmo notebook, com a mesma configuração, sobre o mesmo estado do site, chega ao mesmo banco de dados.
- O procedimento é **auditável**: cada nota guarda o link e a página da listagem em que foi encontrada, e o banco registra quando e em que condições foi coletado.
- Toda escolha (seletores, limites de repetição, dicionários de países e blocos, recortes) fica **visível no código** e **descrita em texto** no notebook.
- Se o **comando** do pesquisador for ambíguo, contraditório ou não estiver coberto por esta skill, o agente **para e pergunta**. Dúvidas técnicas sobre o **site** (um seletor que mudou, um formato novo de data) são resolvidas pelo agente, com registro no notebook e na mensagem final.

### 1.3. Restrição de ambiente e de fontes

- **Pasta de atuação exclusiva:** `notebooks/A_IC FAPESP 2026/Ministry of Foreign Affairs of China/`.
- **Fonte única:** o site em inglês do MFA, a partir da página de listagem indicada acima e das páginas das notas a que ela leva.
- **Referência antiga:** a pasta `notebooks/china` e o notebook `MFA_China.ipynb` serviram só de referência para entender o pedido. Podem ser **lidos**; não são alterados nem executados, e os seus dados (`notebooks/china/nota_mfa.json`) **não são insumo** do banco.
- **É PROIBIDO**, salvo pedido expresso do pesquisador:
  - usar as versões das notas em outros idiomas (chinês, francês, espanhol, russo), que o site oferece em links próprios, para completar, corrigir ou interpretar o texto em inglês;
  - completar, corrigir ou datar notas com outras fontes: Internet Archive (*Wayback Machine*), Xinhua ou outras agências, embaixadas, bancos de terceiros, o banco antigo, os bancos do MRE ou o conhecimento prévio do modelo;
  - abrir os arquivos anexos às notas, as imagens ou as páginas para as quais as notas apontam;
  - usar análises, resultados ou arquivos de outras pastas do repositório;
  - ler, criar, alterar ou apagar arquivos fora desta pasta, salvo a leitura da skill do MRE. Arquivos temporários ficam fora do repositório.

### 1.4. Posição desta skill no fluxo de trabalho

| Etapa | Função | Onde |
|---|---|---|
| **01** | **Coleta integral das notas de um governo para o banco `nota_mfa(AAAA-AAAA).json` + análise prévia, feita a partir do banco gravado** | **esta skill**, no notebook do governo |
| 02 (final) | Análise das notas, por governo e entre os dois governos, com visualizações por comando do pesquisador | [`skill_análise.md`](skill_análise.md) e os três notebooks `Análise_…` |

A análise prévia (seção 6.3) é **descritiva**: conhece o banco (quantas notas, quando, sobre quem) e confere a coleta. Não interpreta enquadramentos, não compara governos e não faz análise lexical; isso fica para as etapas seguintes, que herdam as regras de idioma da seção 1.6.

### 1.5. Autoridade do pesquisador e autonomia do agente

Ordem de precedência, da mais forte para a mais fraca:

1. **o comando atual do pesquisador;**
2. **os comandos registrados na seção 2;**
3. as demais regras desta skill;
4. o julgamento do agente, apenas no que os itens anteriores não definem.

Autonomia não é arbítrio: toda decisão do agente vale igualmente para todas as notas, fica registrada no notebook e é informada na mensagem final, para que o pesquisador possa mantê-la ou desfazê-la. São **sempre do pesquisador** as decisões que mudam o que a pesquisa mede: o período e as páginas, a inclusão ou a exclusão de notas, os dicionários e as suas variantes, a contagem de gentílicos, qualquer tradução e a comparação com outro corpus.

### 1.6. Idioma: conteúdo e análise em inglês, sem tradução (comando do pesquisador de 2026-12-14)

**Princípio.** O dado da pesquisa é a palavra que o MFA publicou em inglês. Tudo o que é **conteúdo da nota** ou **categoria com que ele é medido** fica em inglês. O português fica só no que é **fala da pesquisa** sobre esse conteúdo.

| Fica em inglês, como no site | Fica em português |
|---|---|
| Título, parágrafos e data literal da nota (`October 27, 2026`), no banco, na tela, nas tabelas e nas amostras | Textos do notebook ("Como foi construído", "O que mostra"), comentários do código e mensagens da coleta |
| Termos de busca e variantes dos dicionários (`PAISES`, `BLOCOS`, `TERMOS_DE_INTERESSE`) | Nomes das chaves do JSON (`titulo`, `paragrafos`), iguais aos do MRE para que o mesmo código leia os dois bancos |
| Nomes de países, blocos, organismos e termos **exibidos** em tabelas, figuras e sínteses (*Brazil*, *UN*, *artificial intelligence*) | Marcador `(não encontrado)`, que é metadado da coleta, e não texto do MFA |
| Regiões e tipos de bloco com que os nomes são classificados | Títulos, subtítulos e eixos das figuras |
| Palavras mais frequentes, listas de palavras gramaticais, modelos e ferramentas de processamento de texto | Datas derivadas (`27/10/2026`) e números no padrão brasileiro, que mudam o formato, e não o valor |
| Trechos citados em qualquer texto da pesquisa | |

**É PROIBIDO, sem comando do pesquisador:**

| Proibido | Exemplo neste corpus |
|---|---|
| **Traduzir conteúdo** | Mostrar *Common Understandings Between China and Brazil on Political Settlement of the Ukraine Crisis* com o título em português numa tabela |
| **Traduzir expressões diplomáticas na explicação** | Trocar *community with a shared future* por um equivalente em português. A expressão é citada em inglês; qualquer equivalente é uma interpretação, que cabe ao pesquisador |
| **Traduzir rótulos** | Exibir *Greece* como "Grécia" ou *New Development Bank* como "Novo Banco de Desenvolvimento" num ranking |
| **Corrigir ou uniformizar o inglês do site** | *Luiz Inacio* e *Luiz Inácio* aparecem os dois nas notas, assim como *Säo Paulo* (com trema) e *Organisation*. Ficam como estão no banco; se uma análise precisar tratá-los como a mesma coisa, o agrupamento é uma regra explícita no código, e não uma correção do dado |
| **Montar busca por retrotradução** | Traduzir uma lista de termos em português e usar o resultado como dicionário. As variantes têm de ser formas usadas em inglês: nomes oficiais, siglas oficiais ou formas atestadas nas notas |
| **Usar recursos do português no texto em inglês** | Lista de palavras gramaticais, lematizador ou modelo de idioma em português (`pt_core_news_sm`). Nas etapas seguintes, os recursos são para o inglês (`en_core_web_sm`, por exemplo) |
| **Usar outro idioma do site como árbitro** | Consultar a versão em chinês para decidir o que a nota em inglês "quis dizer" |
| **Comparar palavras de idiomas diferentes** | Somar ou confrontar a frequência de palavras das notas do MFA (inglês) com a das notas do MRE (português), ou a extensão das notas em palavras |

**Regras de aplicação**

1. **Nome exibido = primeira variante em inglês do dicionário.** *Brazil*, *United States*, *Türkiye*, *Viet Nam*, *Mercosur*, *European Union*, *UN*, *SCO*, *New Development Bank*. Assim o rótulo não depende de escolha nova. Três nomes precisam de qualificação: *COP (Conference of the Parties)*, *Congo (unspecified)* e *Korea (unspecified)*.
2. **Regiões e tipos são classificação da pesquisa, e não conteúdo do MFA.** Os rótulos em inglês, editáveis pelo pesquisador, são: *South America*; *Central America, Mexico and the Caribbean*; *Northern America*; *Europe*; *Africa*; *Western Asia*; *Asia (excluding Western Asia)*; *Oceania*; e, para os blocos, *regional or economic bloc*, *forum*, *international organization*, *multilateral body or conference* e *bilateral mechanism*. Os agrupamentos são os mesmos da seção 6.3.
3. **Citação.** Todo trecho de nota citado num notebook, numa figura ou numa mensagem ao pesquisador aparece em inglês, entre aspas ou em itálico, com o `id` e o banco. O comentário sobre ele pode ser em português.
4. **Tradução por comando.** Se o pesquisador pedir a tradução de um trecho, ela aparece **ao lado** do original, identificada como tradução e com o autor dela. Nunca substitui o original e nunca entra no banco.
5. **Correspondência com o MRE.** Se o pesquisador comandar uma comparação, a equivalência entre categorias (*Brazil* ↔ *Brasil*) é feita por uma tabela explícita no notebook comparativo, aprovada por ele. Compara-se a categoria, e não a palavra.
6. **Limite a declarar.** O MFA publica as notas em mais de um idioma. Este corpus é a versão **em inglês**, dirigida ao público externo, e conclusões sobre vocabulário valem para ela, e não para o discurso do MFA em chinês.

**Situação dos dois notebooks existentes.** Os notebooks de 2026-12-14, anteriores a esta regra, **coletam, buscam e contam em inglês** (variantes em inglês sobre o texto original), mas **exibem em português** os nomes de países, regiões, blocos e termos, com os nomes dos notebooks do MRE. Os números não são afetados, porque a busca é feita no inglês; os rótulos, sim, contrariam a regra acima. Os próximos notebooks já nascem com os rótulos em inglês. Nos dois existentes, a troca é feita por comando do pesquisador: mudam as chaves de `PAISES`, `BLOCOS` e `TERMOS_DE_INTERESSE`, os nomes das regiões e dos tipos e as comparações do código com `"Brasil"` e `"Inteligência artificial"` (seções 6.D, 6.G e 7). Depois da troca, as contagens têm de ser idênticas às anteriores. Até lá, nenhuma tabela ou figura deles vai para relatório com rótulo traduzido.

---

## 2. Comandos do pesquisador para este corpus

### 2.1. Governos registrados

Um governo, uma pasta (`Governo Bolsonaro`, `Governo Lula III`), um banco de dados, um notebook de coleta. O banco e o notebook ficam na pasta do governo desde 2026-12-15, por comando do pesquisador. O **espaço amostral** é dado pelos anos indicados pelo pesquisador e decidido pela **data de publicação** que o site mostra para cada nota.

| Governo | Espaço amostral | Datas de publicação incluídas | Banco de dados | Notebook | Registro |
|---|---|---|---|---|---|
| Lula III | 2023–2026, governo completo | 01/01/2023 a 31/12/2026 | `nota_mfa(2023-2026).json` | `Notas_MFA_Lula_III_(2023-2026).ipynb` | Comando e coleta de 2026-12-14: 84 notas, cobertura parcial (ano em curso) |
| Bolsonaro | 2019–2022, governo completo | 01/01/2019 a 31/12/2022 | `nota_mfa(2019-2022).json` | `Notas_MFA_Bolsonaro_(2019-2022).ipynb` | Comando e coleta de 2026-12-14: 71 notas, cobertura completa |

**Páginas da listagem**, indicadas pelo pesquisador em 14/12/2026 e conferidas na coleta do mesmo dia. A página 1 é `index.html`; a página *k* é `index_{k-1}.html`.

| Governo | Páginas indicadas | Parâmetros | Onde as notas do período terminaram | Última página lida (só na listagem) |
|---|---|---|---|---|
| Lula III | `index.html` a `index_11.html` (páginas 1 a 12) | `INDEX_INICIAL = 0`, `INDEX_FINAL = 11`, `NOTA_FINAL_INDICADA = None` | página 12, nota 7, como indicado | `index_12.html` (página 13) |
| Bolsonaro | `index_12.html` (página 13) até a **primeira nota** de `index_22.html` (página 23) | `INDEX_INICIAL = 12`, `INDEX_FINAL = 22`, `NOTA_FINAL_INDICADA = 1` | página 23, nota 1, como indicado | `index_23.html` (página 24) |

**Observações sobre os governos registrados**

- **Lula III, ano em curso.** A coleta de 14/12/2026 cobre até a véspera e tem `cobertura = "parcial"`. Completar o ano depois é feito por comando, no modo `"atualizar"` (seção 4.7).
- **Lula III, fim do mandato.** O mandato iniciado em 2023 termina em 5/1/2027 (EC nº 111/2021). As notas de 1º a 4/1/2027 ficam fora do espaço amostral, como no MRE, salvo comando do pesquisador.
- **Bolsonaro.** As demais notas de `index_22.html` são de 2018 e ficam fora pela regra da data.

**Como acrescentar um governo.** Quando o pesquisador mandar, o agente acrescenta **uma linha** em cada tabela, com a data do comando, e não altera as demais. Os nomes seguem o padrão `nota_mfa(<ano inicial>-<ano final>).json` e `Notas_MFA_<Governo>_(<ano inicial>-<ano final>).ipynb`, com `<Governo>` sem espaços nem acentos (`Lula_III`, `Bolsonaro`, `Temer`, `Dilma_II`), e ficam numa pasta nova, `Governo <nome>`, com o mesmo texto do parâmetro `GOVERNO` (`Governo Dilma II`). O pesquisador escolhe também a cor do governo (seção 6.4). Se o pesquisador indicar datas exatas (governo que começa ou termina no meio do ano), elas substituem o ano civil, e os nomes dos arquivos continuam com os anos.

### 2.2. Comandos comuns a todos os governos

| Comando do pesquisador | Aplicação |
|---|---|
| Fazer no site do MFA a mesma extração das Notas à Imprensa do MRE, com a mesma estrutura de notebook: extração, acompanhamento na tela e análise prévia a partir do `.json` | Toda a skill |
| Percorrer a listagem **página a página** e extrair **todas as notas** | Seções 3.1 e 4.2 |
| Extrair de cada nota **título, data, link e todos os parágrafos**, de forma **integral**, sem omitir nada, e **somente o corpo da nota** | Seções 4.3 e 4.4 |
| Item que não existe na nota → **`(não encontrado)`** | Seção 4.3 |
| Um notebook e um banco para cada **governo completo** | Seções 2.1 e 6 |
| **As notas são em inglês, o conteúdo usado é o inglês e a análise dos dados é feita em inglês, sem tradução arbitrária nem nada que enfraqueça o método** (2026-12-14) | Seção 1.6 |
| **A decisão do pesquisador é a última e é levada em consideração acima de tudo** (2026-12-14) | Seção 1.5 |
| **Organizar a pasta por governo** (2026-12-15) | Seção 2.1 |
| **Cor dos governos nas figuras: azul para Bolsonaro, vermelho para Lula.** Cor dos países, quando a cor representar o país: verde para o Brasil, azul para os Estados Unidos, vermelho para a China e uma cor característica para os outros (2026-12-15) | Seção 6.4 |
| A pasta `notebooks/china` e o `MFA_China.ipynb` são só referência | Seção 1.3 |
| Comandos dados para o MRE e aplicados aqui pelo protocolo: repetir a cada **3 s**, em looping, quando o site cai; pular a nota que não carrega em **2 minutos** e buscá-la numa segunda passagem que abre só o que falta; mostrar na tela o que está sendo coletado; parar na primeira página inteira anterior ao período; analisar só a partir do `.json` gravado; não produzir relatório | Seções 4.2, 4.6, 4.10, 6.3 e 7.2 |

### 2.3. Comandos registrados por governo

| Data | Governo | Comando do pesquisador | Aplicação |
|---|---|---|---|
| 2026-12-14 | Lula III | Extrair do site do MFA as notas da página do Brasil no governo Lula III completo, de `index.html` a `index_11.html`, com título, data, link e todos os parágrafos, e montar notebook e banco com a estrutura dos do MRE | Notebook derivado do `Notas_MRE_Lula_III_(2025).ipynb`, com 43 células e as adaptações da seção 4.9 |
| 2026-12-14 | Bolsonaro | O mesmo para o governo Bolsonaro completo, de `index_12.html` até a primeira nota de `index_22.html` | Mesmo código; mudam `GOVERNO`, os anos, `INDEX_INICIAL`, `INDEX_FINAL`, `NOTA_FINAL_INDICADA` e os textos que citam o governo e as páginas |
| 2026-12-14 | Todos | Criar esta skill, muito parecida com a do MRE e adaptada às notas do MFA, para orientar as extrações e registrar como ocorreram as já feitas, com destaque para o uso do inglês sem traduções arbitrárias e para a decisão final do pesquisador | Esta skill, versão 1.0 |
| 2026-12-15 | Todos | Organizar a pasta em `Governo Lula III` e `Governo Bolsonaro` | Bancos e notebooks movidos sem alteração do conteúdo dos bancos (SHA-256 iguais aos da seção 2.4); nos notebooks, mudaram a conferência da pasta, o link do protocolo e o destino das figuras |
| 2026-12-15 | Todos | Azul para Bolsonaro e vermelho para Lula | Cor das figuras dos dois notebooks (`COR_GOVERNO`, `ESCALA_GOVERNO`); nenhum número mudou |
| 2026-12-15 | Todos | Criar a skill de análise e três notebooks de análise | [`skill_análise.md`](skill_análise.md), que rege a etapa seguinte a esta |
| 2026-12-15 | Todos | Na análise: *Brazil* e *Brazilian* contam juntos, notas de conteúdo repetido são desconsideradas e palavras sem significado para a pesquisa são retiradas | Etapa 02 (`skill_análise.md`, seções 3.1, 3.3 e 3.4). Os bancos continuam integrais, e a análise prévia desta etapa, que descreve o banco, segue contando todas as notas e só *Brazil*: por isso os seus números diferem dos da Etapa 02 |

### 2.4. Como ocorreram as extrações de 2026-12-14

Os números vêm do bloco `coleta` de cada banco e foram conferidos contra as notas gravadas.

| Item | Lula III (2023–2026) | Bolsonaro (2019–2022) |
|---|---|---|
| Início e fim da coleta (horário de Brasília) | 22:30:37 a 22:34:51 | 22:33:02 a 22:36:42 |
| Execuções | 1 | 1 |
| Página inicial e motivo | 1, a primeira da listagem | 13; a página 12 só tinha notas de 14/04/2023 a 03/01/2023, posteriores ao período |
| Páginas percorridas | 13 (`index.html` a `index_12.html`) | 12 (`index_12.html` a `index_23.html`) |
| Motivo da parada | início do período alcançado | início do período alcançado |
| Notas vistas na listagem | 91 (84 do período e 7 de 2022) | 84 (71 do período e 13 de 2018) |
| **Notas extraídas** | **84** | **71** |
| Por ano | 2023: 17 · 2024: 29 · 2025: 29 · 2026: 9 | 2019: 31 · 2020: 9 · 2021: 10 · 2022: 21 |
| Primeira e última data | 03/01/2023 a 27/10/2026 | 04/01/2019 a 02/12/2022 |
| Parágrafos · palavras do corpo | 513 · 41.364 | 459 · 39.237 |
| Campos `(não encontrado)` | nenhum | nenhum |
| Integralidade conferida | 84 de 84 | 71 de 71 |
| Notas puladas · tentativas repetidas · bloqueios | 0 · 0 · 0 | 0 · 0 · 0 |
| Notas com imagem · com anexo | 52 · 0 | 48 · 0 |
| Ocorrências | 3 títulos diferentes entre a listagem e a página da nota | 2 títulos diferentes entre a listagem e a página da nota |
| Mesmo título e mesma data, com links diferentes | 1 par (ids 56 e 57), corpos idênticos | 1 par (ids 24 e 25), corpos idênticos |
| Pares vizinhos fora da ordem cronológica | 1 (2 dias) | 0 |
| Verificações da seção 7.1 | 9 de 9 OK | 9 de 9 OK |
| Status · cobertura | `concluída` · `parcial` (coleta anterior a 31/12/2026) | `concluída` · `completa` |
| SHA-256 do banco | `84d14a626e54f34ab819ea76ca4ae12345f2873659954ec8680fb85974966579` | `32cd837bd53f3eb8ea8907d8154490ce0e66a60d37b006a28bfd4dcb742828b2` |

**O que convém saber sobre essas extrações**

1. **As duas coletas se sobrepuseram por cerca de 2 minutos** (a do Bolsonaro acessou o site a partir de 22:32:47, e a do Lula III terminou às 22:34:51). Isso contraria a regra de um notebook de coleta por vez (seção 4.6). Não há sinal de efeito sobre os dados: os bancos e as travas são separados, não houve queda, bloqueio nem repetição, e as 9 verificações passaram nos dois. Nas próximas, um notebook só começa depois que o outro termina.
2. **Títulos diferentes.** Nas 5 ocorrências, a listagem traz um título descritivo (*Remarks by H.E. Wang Yi at the Session…*) e a página da nota, o título do discurso (*Making BRICS Contribution to the Reform and Improvement of Global Governance*). O banco fica com o da listagem, e o da página está em `coleta.ocorrencias`.
3. **Notas publicadas duas vezes.** Os dois pares ficam no banco, porque são dois registros do site. Contá-los como um ou como dois numa análise é decisão do pesquisador.
4. **O endereço não informa a data.** 47 das 71 notas de 2019–2022 têm endereço com `202406/t20240612_…`, embora publicadas de 2019 a 2021. A data vem sempre do que o site mostra, **nunca do endereço**.
5. **O banco cita o protocolo da época.** Os dois bancos registram `skill = "skill_extração (pasta do MRE), adaptada ao site do MFA"` e `skill_versao = "1.4"`, porque foram feitos antes desta skill. Isso é verdadeiro e não é reescrito.
6. **Os dois notebooks estão na pasta sem saídas gravadas.** O repositório retira as saídas no *commit* (filtro `nbstripout` do `.gitattributes`). As tabelas e figuras da análise prévia são refeitas a qualquer momento, sem acessar o site, com `MODO_COLETA = "não coletar"`. Foi assim que os dois foram conferidos em 15/12/2026, depois da mudança de pasta e de cor: 9 de 9 verificações OK em cada um, com os mesmos resultados. Os rótulos delas ainda estão em português (seção 1.6).

---

## 3. A fonte: o site do MFA

### 3.1. Listagem e paginação

- Página inicial da listagem: `https://www.fmprc.gov.cn/eng/gjhdq_665435/3447_665449/3473_665008/3475_665012/index.html`.
- Páginas seguintes: o mesmo endereço com `index_1.html`, `index_2.html`, … A página `k` (1 = primeira) é `index_{k-1}.html`, com 7 notas por página em 14/12/2026.
- O total de páginas vem da paginação do próprio site (`countPage`, no script da página): 53 em 14/12/2026.
- As notas aparecem **da mais recente para a mais antiga**. Cada nota nova empurra as demais, e a página em que um governo começa e termina **muda com o tempo**. Por isso as páginas indicadas são ponto de partida e referência, e o fim é detectado pela data (seção 4.2).

### 3.2. Estrutura de referência das páginas

Seletores usados com sucesso nas coletas de 14/12/2026. São **referência, e não garantia**: o notebook os confere a cada execução (seção 6.2, item 3) e, se o site mudar, o agente adapta o código, registra a mudança no notebook e na mensagem final e propõe a atualização desta tabela.

| Item | Página | Chave em `SELETORES` | Seletor | Exemplo |
|---|---|---|---|---|
| Bloco da listagem | listagem | `listagem` | `div.news_list` | — |
| Cada nota | listagem | `nota_na_listagem` | `:scope > div` | 7 por página |
| Título e link | listagem | `titulo` | `:scope > a[href]` | *Wang Yi Meets with Brazilian Foreign Minister Mauro Vieira* |
| Data | listagem | `data` | `:scope > div` | `October 27, 2026` |
| Título | nota | `titulo_nota` | `div.news_header_title` | — |
| Data e hora | nota | `data_hora_nota` | `span.xltime` | `October 27, 2026 19:45` |
| Data e hora, alternativa | nota | `cabecalho_data` | `div.news_header_time` | `Updated: October 27, 2026 19:45` |
| Corpo | nota | `corpo` | `div.news_content div.content_text` | parágrafos da nota |
| Corpo, alternativa | nota | `corpo_alternativo` | `div.TRS_UEDITOR, div.TRS_Editor` | — |

O título, a data, os links para as versões em outros idiomas (中文, Français, Español, Русский) e o rodapé ficam **fora** do corpo.

### 3.3. Condições de acesso (verificadas em 2026-12-14)

1. **robots.txt:** não existe. O endereço redireciona para a página de erro do site, e nenhuma regra restringe a coleta (RFC 9309). Não houve decisão a tomar, e `DECISAO_ROBOTS_TXT` ficou vazio.
2. **Sitemap:** não existe (também redireciona para a página de erro).
3. **Desafio anti-robô:** nenhum foi apresentado.
4. **Página inexistente:** o site não responde HTTP 404; redireciona (HTTP 302) para a sua página de erro (`/web/system/…`, no domínio `www.mfa.gov.cn`). O código trata esse redirecionamento como HTTP 404.

Regras que decorrem disso:

- **Nunca contornar bloqueio.** É **proibido** resolver ou burlar desafios anti-robô; usar navegador automatizado para passar por verificação; alternar ou falsificar User-Agent, cookies, IPs, proxies ou VPN; usar serviços de terceiros de raspagem; aumentar o ritmo das requisições. Diante de bloqueio persistente, a coleta **para**, grava o que já foi coletado e o agente informa o pesquisador (seção 4.6). A ordem de repetir em looping se refere a quedas e *timeouts*, e não a bloqueios.
- **robots.txt, se passar a existir.** Se ele proibir as páginas desta coleta, ela só começa com a **decisão expressa do pesquisador**, registrada em `DECISAO_ROBOTS_TXT` (texto e data) e copiada para o banco. A conferência segue a RFC 9309, com os curingas `*` e `$`, que o `urllib.robotparser` do Python ignora.
- **Conferência a cada execução.** O notebook refaz essas verificações sempre que coleta e mostra o resultado antes de começar.
- **Identificação honesta.** As requisições usam um User-Agent fixo, que identifica a pesquisa, sem dados pessoais: `Mozilla/5.0 (compatible; pesquisa academica IC-FAPESP 2026/04597-1; Activities do MFA da China sobre o Brasil)`. O cabeçalho `Accept-Language` é `en;q=0.9`.

---

## 4. Diretrizes para a coleta

### 4.1. Princípio geral: fidelidade integral

O banco reproduz o que o site publica, em inglês. Fica **PROIBIDO**:

| Proibido | Exemplo do que não pode acontecer |
|---|---|
| **Tradução** | Traduzir qualquer trecho, campo, título ou data; gravar no banco uma versão em português ao lado do original (seção 1.6) |
| **Omissão** | Pular uma página da listagem, deixar de abrir uma nota do período, perder um parágrafo, um item de lista ou um intertítulo |
| **Abreviação** | Resumir, truncar ou cortar com reticências qualquer título ou parágrafo. Um título que já vem com reticências do site fica como está |
| **Distorção e correção** | Alterar palavras, pontuação, maiúsculas ou acentos; corrigir erros de inglês ou a grafia de nomes brasileiros; trocar a grafia britânica pela americana |
| **Inferência** | Preencher um campo ausente por dedução: data pelo endereço ou pelas notas vizinhas, título pelo corpo. Ausente é `(não encontrado)` |
| **Confusão entre ausência e falha** | Gravar `(não encontrado)` porque a página não carregou. Falha de carregamento é repetida (seção 4.6), nunca registrada como ausência |
| **Duplicação** | Gravar a mesma nota (mesmo link) duas vezes, por exemplo quando uma nota nova empurra a listagem durante a coleta |
| **Seleção por relevância** | Coletar só as notas que citam *Brazil*, *AI* ou qualquer tema. Entram **todas** as notas do período |
| **Mistura de fontes** | Completar o banco com outra versão de idioma, o banco antigo, a Xinhua, o Internet Archive ou qualquer outra fonte |

### 4.2. Percorrer todas as páginas

1. A coleta começa na página indicada em `INDEX_INICIAL`, conferida antes (item 8), e avança página a página, **sem limite fixo no código**, até a primeira página em que todas as notas datadas são anteriores a `DATA_INICIAL` (item 7) ou até o fim da listagem, o que vier antes (salvo o recorte do item 6).
2. **Fim da listagem:** uma página que não existe ou que não tem notas, confirmada por uma segunda leitura. Se a página vazia estiver **dentro** da paginação do site (`countPage`), isso não é o fim: a coleta para por estrutura inesperada, porque o site pode estar em manutenção.
3. **Páginas com notas fora do período.** As páginas anteriores à inicial, que só têm notas posteriores ao período, não são percorridas, salvo a conferida no item 8. Depois do período, a passagem lê ainda a primeira página inteira de notas anteriores a ele. As notas fora do período são contadas no censo por ano, mas **não são abertas**. Com `PARAR_NO_INICIO_DO_PERIODO = False`, a passagem segue até o fim da listagem.
4. Uma página da listagem que não carrega é pedida de novo, a cada 3 s, até ser lida (seção 4.6). **Nunca se pula** para a página seguinte sem ter lido a atual. Só a página de uma **nota** que não carrega em 2 minutos fica para a segunda passagem, sem nada gravado no lugar dela.
5. **Segunda passagem só das notas que não entraram no banco.** Ela **não percorre a listagem de novo**: abre só as notas puladas na primeira passagem que não estão no banco, com o mesmo limite e o mesmo acompanhamento na tela, e as insere com a página e a posição em que estavam. Se nenhuma foi pulada, não há o que buscar (foi o caso das duas coletas de 14/12/2026). A nota que de novo não carregar continua fora do banco: a verificação 2 falha, e o notebook é executado outra vez com `MODO_COLETA = "retomar"`, que percorre a listagem e abre só as notas que faltam. As notas do banco que não aparecerem mais na listagem são **informadas**, e não apagadas.
6. **Recorte de páginas por comando.** O pesquisador pode limitar a coleta a N páginas a partir da inicial (`LIMITE_PAGINAS = N`), por exemplo para teste. O banco fica com `status = "parcial (limite de páginas)"` e `cobertura = "parcial"`, e a ampliação posterior retoma **o mesmo banco**. Sem comando, `LIMITE_PAGINAS = None`.
7. **Parada no início do período** (`PARAR_NO_INICIO_DO_PERIODO = True`). A listagem tem pequenas inversões entre notas próximas (em 14/12/2026, um par vizinho, com 2 dias de diferença). Por isso a passagem não para na primeira nota antiga, e sim **na primeira página em que todas as notas datadas são anteriores a `DATA_INICIAL`**, com `parada = "início do período alcançado"`. Essa página é lida só na listagem. As páginas finais indicadas pelo pesquisador (`INDEX_FINAL`, `NOTA_FINAL_INDICADA`) são referência: ao fim da passagem, o notebook compara com elas a página e a posição da última nota do período e avisa se a listagem se deslocou.
8. **Conferência da página inicial.** Antes da coleta (seção 3 do notebook), a página **anterior** à indicada é lida só na listagem, e todas as suas notas datadas têm de ser posteriores a `DATA_FINAL`. Se alguma não for, a passagem recua uma página, e a conferência se repete (Anexo A.3). A primeira página da listagem não precisa de conferência. A página inicial e o motivo ficam no banco (`pagina_inicial`, `passagens[].inicio_confirmado` e `condicoes_de_acesso.pagina_inicial`).

### 4.3. Campos de cada nota e o marcador `(não encontrado)`

| Campo | Origem | Regra | Se não existir |
|---|---|---|---|
| `pagina` | listagem | Número da página da listagem em que a nota foi encontrada (1 = `index.html`), na data da coleta | Sempre existe |
| `url_pagina` | listagem | Endereço dessa página | Sempre existe |
| `posicao` | listagem | Posição da nota na página (1 a 7) | Sempre existe |
| `titulo` | listagem; se faltar, título da página da nota | Texto literal, em inglês | `"(não encontrado)"` |
| `link` | listagem | Endereço absoluto da nota | `"(não encontrado)"`, e a nota não pode ser aberta: `paragrafos` também fica `["(não encontrado)"]` |
| `data` | listagem; se faltar, página da nota | Literal, em inglês, como no site (`October 27, 2026`), identificada por padrão, e não pela posição do elemento | `"(não encontrado)"` |
| `hora` | página da nota (a listagem não mostra hora) | Literal (`19:45`), lida de *Updated: October 27, 2026 19:45* | `"(não encontrado)"` |
| `paragrafos` | página da nota | Lista com o conteúdo integral do corpo, em inglês (seção 4.4) | `["(não encontrado)"]` |
| `anexos` | página da nota | Número de links do corpo que levam a arquivos, que não são abertos | `0` |
| `imagens` | página da nota | Número de imagens do corpo, que não são texto e não são extraídas | `0` |
| `campos_nao_encontrados` | — | Nomes dos campos marcados como ausentes, para conferência | `[]` |
| `coletada_em` | — | Data e hora da coleta da nota (ISO 8601, horário de Brasília) | Sempre existe |

- O marcador é exatamente **`(não encontrado)`**, com os parênteses, definido uma única vez na configuração (`NAO_ENCONTRADO`). Ele é o mesmo do MRE e não é traduzido para o inglês, porque é metadado, e não conteúdo.
- Um campo só recebe o marcador quando a página **foi lida** e o item **de fato não existe** nela.
- **Hora.** O site mostra a hora com o rótulo *Updated* e não informa o fuso horário. Ela é gravada como está, sem conversão, e não é apresentada como hora de Pequim ou de Brasília.
- **Listagem e página da nota com valores diferentes.** O banco fica com o valor da listagem, e a diferença de título ou de data vai para `coleta.ocorrencias`, com os dois valores. Nada é corrigido.
- **O MFA não numera as notas.** Os campos `rotulo_numero` e `numero_nota` do MRE não existem neste banco, e nenhum número é criado no lugar deles.
- Toda nota sem parágrafos tem o motivo em `coleta.ocorrencias`: link ausente na listagem, link para arquivo ou para fora do site do MFA, nota indisponível ou corpo não encontrado na página lida.

### 4.4. Conteúdo integral da nota

O campo `paragrafos` contém **todo o texto do corpo da nota**, em inglês, na ordem do site, uma unidade por bloco de texto:

- **Entram:** parágrafos, itens de lista, intertítulos, citações, legendas, células de tabela e texto solto entre blocos. Elementos dentro do texto (links, negrito, itálico) entram com o texto visível. Uma quebra de linha (`<br>`) dentro de um bloco vira `\n` na mesma unidade.
- **Não entram:** o título e a data (têm campo próprio), os links para as versões em outros idiomas, botões, menus, navegação e rodapé do site; os endereços dos links; scripts, estilos e comentários do HTML; blocos vazios.
- **Imagens, anexos e mídias** (vídeo, áudio, quadro externo) não são texto: imagens e anexos são contados, e as mídias incorporadas vão para `coleta.ocorrencias`. Nada disso é aberto, descrito ou transcrito.

**Conferência de integralidade, nota a nota.** Retirados os espaços em branco, o texto do corpo da página tem de ser **idêntico** à concatenação dos parágrafos extraídos. Se não for, a coleta para e o código é corrigido antes de continuar. Nenhuma nota é gravada com perda de texto. O código de referência está no Anexo A.2.

### 4.5. Recorte pelo período

- Entra a nota cuja data de publicação está entre a data inicial e a data final do governo (seção 2.1), inclusive.
- Se a listagem não trouxer a data, a nota é aberta para ler a data da página. Se nem ela tiver data, a nota **entra** quando as notas datadas imediatamente antes e depois dela na listagem estiverem ambas no período, com `data = "(não encontrado)"` e um registro em `coleta.ocorrencias`; nos demais casos, é registrada em `coleta.ocorrencias` e levada ao pesquisador.
- **Cobertura:** `"completa"` quando a listagem alcança notas anteriores à data inicial e a coleta terminou depois da data final; `"parcial"` quando a coleta é anterior à data final (ano em curso) ou quando o recorte de páginas não chega à data inicial; `"incompleta"` quando a listagem acaba antes da data inicial. O texto de `cobertura_detalhe` diz qual é o caso.
- **Janela coberta por inteiro:** dias em que todas as notas publicadas estão no banco. Vai do dia seguinte ao da nota mais antiga vista na primeira passagem até a véspera do fim dela (o dia da coleta ainda pode receber notas), sem sair do período. Nas coletas de 14/12/2026: 01/01/2023 a 13/12/2026 (Lula III) e 01/01/2019 a 31/12/2022 (Bolsonaro). Só os meses e os dias dessa janela entram em médias e comparações (seção 6.3).

### 4.6. Quedas do site e repetição em looping

Toda requisição passa por uma única função de acesso (Anexo A.1), que só devolve a página quando ela foi **de fato lida**, isto é, quando tem a estrutura esperada (`div.news_list` na listagem; o título ou o corpo na nota).

| Situação | Tratamento |
|---|---|
| *Timeout*, conexão recusada ou interrompida, HTTP 5xx, HTTP 429 | **Nova tentativa a cada 3 s, em looping** (`ESPERA_REPETICAO = 3`). Se o servidor indicar `Retry-After`, espera-se pelo menos esse tempo. Na **listagem**, as tentativas seguem sem limite, até a página ser lida. Na página de uma **nota**, nenhuma tentativa começa depois de 2 minutos da primeira (`LIMITE_POR_NOTA = 120`): a nota é **pulada** nessa passagem, com aviso na tela e registro em `passagens[].notas_puladas`, e fica para a segunda passagem |
| Nota pulada também na segunda passagem | A verificação 2 (completude) falha, o banco fica com `status = "em andamento (verificação com falha)"` e o notebook para na seção 5.2, com a instrução de executá-lo de novo com `MODO_COLETA = "retomar"` |
| HTTP 404 ou 410, ou redirecionamento para a página de erro do site | Três tentativas ao todo. Persistindo, a nota é gravada com `paragrafos = ["(não encontrado)"]` e um registro em `coleta.ocorrencias` ("notícia indisponível") |
| HTTP 403 ou página de verificação anti-robô (`MARCAS_DESAFIO`) | Conta como bloqueio. Depois de 5 bloqueios seguidos, a coleta **para**, grava o banco com `status = "interrompida (bloqueio)"` e o agente informa o pesquisador. **Nunca se contorna** (seção 3.3) |
| Página carregada, mas sem a estrutura esperada | Três tentativas ao todo; persistindo, a coleta **para** com `status = "interrompida (estrutura)"`, e o agente confere e adapta os seletores (seção 3.2) |
| Interrupção manual (parar o kernel) | O banco é gravado antes de sair; a próxima execução retoma de onde parou |
| Outra execução coletando para o mesmo banco, ou banco alterado por outra execução | A coleta **para sem gravar nada**, para não sobrescrever o trabalho da outra (seção 4.7) |

Regras de cortesia com o servidor: **uma requisição por vez**, sem paralelismo, e **um notebook de coleta por vez**, pausa de 2 s depois de cada página lida, um único cliente HTTP com conexão persistente e *timeouts* explícitos (20 s para conectar, 60 s para ler). A trava da seção 4.7 protege cada banco, mas **não impede** que os notebooks de dois governos rodem juntos: essa verificação cabe a quem executa (seção 2.4, item 1). Cada tentativa repetida aparece na saída do notebook e é somada em `coleta.tentativas_repetidas`.

### 4.7. Abastecimento incremental do banco e retomada

- O banco é gravado **à medida que as notas são extraídas**: ao fim de cada página da listagem, a cada nota recuperada na segunda passagem, ao fim de cada passagem e em qualquer interrupção.
- A gravação é **atômica**: o JSON é escrito num arquivo temporário da mesma pasta e só então substitui o anterior (`os.replace`).
- **Uma coleta por vez em cada banco.** A coleta cria a trava `nota_mfa(AAAA-AAAA).json.trava`, com processo, máquina e horário, antes de ler o banco, e só começa se nenhuma outra execução ativa a tiver. A trava é liberada ao fim e em qualquer interrupção, e a de um processo encerrado é descartada. Antes de cada gravação, a coleta confere se o banco mudou desde a sua última leitura; se mudou, **para sem gravar**.
- **Chave única:** o `link` da nota, sem barra final (sem link, título + data). Antes de abrir uma nota, o código confere se ela já está no banco; se estiver, não a coleta de novo.
- **Modos de coleta** (parâmetro `MODO_COLETA`):

| Modo | Quando | O que faz |
|---|---|---|
| `"retomar"` (padrão) | Banco inexistente ou com `status` diferente de `"concluída"` | Cria o banco ou continua a coleta de onde parou |
| `"atualizar"` | Só por comando do pesquisador (por exemplo, completar 2026 no Lula III) | Percorre de novo a listagem e acrescenta as notas novas do período, sem reescrever as existentes |
| `"não coletar"` | Banco já gravado; para refazer só a análise | **Não acessa o site**; roda a conferência e a análise prévia do banco gravado, sem alterá-lo |

- Com o banco `"concluída"` e `MODO_COLETA = "retomar"`, a célula de coleta **não altera nada** e avisa. Reextrair notas existentes, apagar ou substituir o banco só por comando do pesquisador.
- Ao final, as notas ficam na **ordem da listagem** (da mais recente para a mais antiga), com `id` sequencial a partir de 1. Numa atualização, as notas novas entram no alto, e os `id` mudam: para citar uma nota de forma permanente, usa-se o `link`.

### 4.8. Normalizações permitidas

Apenas estas, aplicadas a títulos e parágrafos:

1. normalização Unicode NFC;
2. retirada de caracteres de largura zero (U+200B, U+200C, U+200D, U+2060, U+FEFF);
3. **todos os espaços tipográficos → espaço comum**, e não só o espaço não separável, porque o site usa o U+2002 (*en space*) entre as palavras;
4. espaços e tabulações repetidos → um espaço; retirada dos espaços nas pontas de cada linha;
5. descarte de blocos vazios;
6. links relativos → endereço absoluto.

Nenhuma letra, palavra ou sinal de pontuação muda. Qualquer outra intervenção é **proibida**: o texto não é traduzido, não vai para minúsculas, não perde acentos, não tem aspas curvas (`’`, `“`) trocadas por retas nem sinais de largura chinesa (`．`) trocados pelos ocidentais, e os erros do original ficam.

### 4.9. O que muda em relação à skill do MRE

| Ponto | Notas à Imprensa do MRE | Notas do MFA (esta skill) |
|---|---|---|
| **Idioma** | português | **inglês, do site à análise, sem tradução (seção 1.6)** |
| Conteúdo da listagem | todas as Notas à Imprensa | só as notas da página do Brasil |
| Recorte | um notebook e um banco por ano (comando de 2026-12-11) | um notebook e um banco por governo (comando de 2026-12-14) |
| Paginação | 30 notas por página, `?b_start:int=0`, `30`, … | 7 notas por página, `index.html`, `index_1.html`, …; `countPage` dá o total |
| Data | `dd/mm/aaaa`, da listagem | `October 27, 2026`, da listagem, gravada literalmente; datas derivadas em `dd/mm/aaaa` |
| Hora | da listagem (`16h30`) | da página da nota (`19:45`, em *Updated*), sem fuso informado |
| Número da nota, rótulo e linha fina | existem | não existem e não fazem parte do banco |
| Imagens | — | contadas no campo `imagens`, não extraídas |
| Espaços | o espaço não separável vira espaço comum | todos os espaços tipográficos viram espaço comum |
| Página inexistente | HTTP 404 ou 410 | redirecionamento (HTTP 302) para a página de erro do site, tratado como 404 |
| robots.txt | `Disallow: /mre/*?` (decisão do pesquisador) | não existe |
| Valores diferentes na listagem e na página | — | o banco fica com o da listagem; a diferença vai para as ocorrências |
| Duplicatas | pares (ano, número) repetidos | mesmo título e mesma data, com links diferentes: listados, nunca apagados |
| Emissor, contado à parte | Brasil | *China*; *Brazil*, tema da página, entra no ranking de países |
| Termos de interesse | China e inteligência artificial | *Brazil* e *artificial intelligence* |
| Palavras dos títulos | palavras gramaticais e meses em português | em inglês; o possessivo *'s* sai da palavra (*Brazil's* → *brazil*) |

### 4.10. Acompanhamento da coleta na tela

Enquanto a coleta roda, a saída das células de coleta (seções 4 e 5 do notebook) mostra o que está sendo coletado. As funções ficam na célula 2.7 e só escrevem na tela: o banco não muda.

- **Cabeçalho de cada página da listagem:** a passagem, o número da página, o arquivo (`index_N.html`) e o endereço.
- **Cada nota coletada:** página e posição, título, link, data (como no site e em `dd/mm/aaaa`), hora, número de parágrafos, de palavras, de anexos e de imagens, conferência de integralidade, cada parágrafo numerado, **em inglês**, e a confirmação `→ Incluída no banco`.
- **Itens ausentes e diferenças** entre a listagem e a página da nota, com o aviso `⚠` e o motivo.
- **Quedas do site:** uma linha `⚠` por tentativa repetida; a nota pulada aparece em destaque, e a lista das puladas é repetida ao fim da passagem.
- **Notas não abertas:** uma linha para cada nota fora do período ou já gravada no banco.
- **Resumo de cada página** e, ao fim da primeira passagem, a página e a posição da última nota do período, comparadas com as indicadas pelo pesquisador.

Parâmetros: `MOSTRAR_COLETA = True` (com `False`, ficam só os resumos e os avisos) e `CARACTERES_NA_TELA = None` (parágrafos inteiros; com N, só os N primeiros caracteres na tela, sem efeito sobre o banco).

---

## 5. Estrutura do banco de dados

Arquivo `nota_mfa(AAAA-AAAA).json`, na pasta do governo, em **UTF-8**, sem escapar caracteres especiais (`ensure_ascii=False`), com indentação de 2 espaços.

```json
{
  "coleta": {
    "fonte": "Ministério das Relações Exteriores da República Popular da China (MFA) — site em inglês, Countries and Regions › South America › Brazil › Activities",
    "url_listagem": "https://www.fmprc.gov.cn/eng/gjhdq_665435/3447_665449/3473_665008/3475_665012/index.html",
    "idioma": "inglês (nada é traduzido)",
    "governo": "Lula III",
    "espaco_amostral": "2023-2026",
    "data_inicial": "2023-01-01",
    "data_final": "2026-12-31",
    "skill": "skill_extração (pasta do MFA)",
    "skill_versao": "1.0",
    "notebook": "Notas_MFA_Lula_III_(2023-2026).ipynb",
    "marcador_ausencia": "(não encontrado)",
    "formato_data": "'data' é a data literal do site, em inglês ('October 27, 2026'); …",
    "status": "concluída",
    "cobertura": "parcial",
    "cobertura_detalhe": "Coleta feita em 14/12/2026, antes do fim do período; …",
    "inicio": "2026-12-14T22:30:37-03:00",
    "ultima_gravacao": "2026-12-14T22:34:51-03:00",
    "fim": "2026-12-14T22:34:51-03:00",
    "execucoes": 1,
    "condicoes_de_acesso": {
      "verificadas_em": "…", "user_agent": "…", "decisao_robots_txt": "", "robots_txt": "não há robots.txt: …",
      "sitemap": "não existe (…)", "desafio_anti_robo": "não detectado (a listagem foi lida)", "pagina_inicial": "página 1 (index.html): …"
    },
    "itens_por_pagina": 7,
    "limite_de_paginas": null,
    "paginas_indicadas": {"inicial": "index.html", "final": "index_11.html", "nota_final": null},
    "pagina_inicial": 1,
    "ultima_pagina_lida": 13,
    "paginas_na_listagem": 53,
    "paginas_percorridas": 13,
    "notas_na_listagem": 91,
    "notas_na_listagem_por_ano": {"2026": 9, "2025": 29, "2024": 29, "2023": 17, "2022": 7},
    "notas_do_periodo_na_listagem": 84,
    "notas_extraidas": 84,
    "nota_mais_recente": "27/10/2026",
    "nota_mais_antiga": "03/01/2023",
    "campos_nao_encontrados": {"titulo": 0, "link": 0, "data": 0, "hora": 0, "paragrafos": 0},
    "notas_com_anexo": 0,
    "notas_com_imagem": 52,
    "notas_com_integralidade_conferida": 84,
    "alternativas_usadas": {"titulo": 0, "data": 0, "corpo_alternativo": 0},
    "tentativas_repetidas": 0,
    "bloqueios": 0,
    "passagens": ["resumo da primeira passagem", "resumo da segunda passagem"],
    "verificacoes": {"1. Todas as páginas percorridas": true, "2. Completude": true},
    "ocorrencias": [
      {"quando": "2026-12-14T22:31:54-03:00", "tipo": "título diferente na página da notícia", "link": "https://…", "pagina": 4, "detalhe": "listagem: … · página da notícia: …"}
    ]
  },
  "notas": [
    {
      "id": 1,
      "pagina": 1,
      "url_pagina": "https://www.fmprc.gov.cn/eng/gjhdq_665435/3447_665449/3473_665008/3475_665012/index.html",
      "posicao": 1,
      "titulo": "Xi Jinping Sends Congratulatory Message to Luiz Inácio Lula da Silva on His Reelection as President of the Federative Republic of Brazil",
      "link": "https://www.fmprc.gov.cn/eng/gjhdq_665435/3447_665449/3473_665008/3475_665012/202610/t20261028_12048166.html",
      "data": "October 27, 2026",
      "hora": "19:45",
      "paragrafos": ["On October 27, 2026, President Xi Jinping sent a congratulatory message to Luiz Inácio Lula da Silva on his reelection as President of the Federative Republic of Brazil."],
      "anexos": 0,
      "imagens": 0,
      "campos_nao_encontrados": [],
      "coletada_em": "2026-12-14T22:30:43-03:00"
    }
  ]
}
```

*(O exemplo mostra a forma dos campos: traz só o primeiro dos três parágrafos da nota e encurta, com "…", os textos longos dos metadados. No banco, tudo é integral.)*

**Regras do banco**

- `status`: `"em andamento"`, `"em andamento (verificação com falha)"`, `"interrompida (bloqueio)"`, `"interrompida (estrutura)"`, `"parcial (limite de páginas)"` ou `"concluída"`. Só fica `"parcial (limite de páginas)"` ou `"concluída"` depois das duas passagens e de todas as verificações da seção 7.1.
- `skill` e `skill_versao`: o protocolo seguido. Nos próximos bancos, `"skill_extração (pasta do MFA)"` e a versão desta skill. Os dois bancos existentes citam a skill do MRE, versão 1.4 (seção 2.4, item 5). Numa atualização deles, os dois campos passam juntos para esta skill, e a mudança é informada ao pesquisador.
- `passagens`: a **primeira** registra a execução, a página inicial e o motivo, as páginas percorridas, o motivo da parada, o censo por ano, as datas extremas vistas, a página e a posição da última nota do período e as notas puladas. A **segunda** registra as notas a buscar, as incluídas, as que de novo não carregaram e a conferência final das notas do período com o banco, por ano.
- `ocorrencias`: só os eventos que afetam o conteúdo (nota sem parágrafos e o motivo, título ou data diferentes entre a listagem e a página, mídia incorporada, nota incluída por posição, nota que saiu da listagem, interrupção).
- Os contadores do bloco `coleta` devem corresponder exatamente ao conteúdo de `notas`.
- **Nenhum campo traduzido.** O banco não ganha campos como `titulo_pt` ou `paragrafos_traduzidos`.
- **Um único banco por governo.** Não se criam `_v2`, `_v3`. Se o banco existir, o agente não o substitui por conta própria.

---

## 6. O notebook do governo

### 6.1. Nome e princípio

Um notebook de coleta por governo, na pasta do governo, com o nome da seção 2.1. **O código é o mesmo em todos os notebooks**; muda apenas a configuração (célula 1.1) e os textos que citam o governo, os anos e as páginas. O texto explicativo é em português, em linguagem acadêmica, objetiva e clara; o conteúdo das notas e as categorias de análise ficam em inglês (seção 1.6). Os dois notebooks de 2026-12-14 são o modelo dos próximos, com uma correção: os rótulos passam para o inglês.

### 6.2. Estrutura obrigatória

0. **Apresentação** (Markdown): título, projeto e processo FAPESP, comando do pesquisador, governo e espaço amostral, fonte, vínculo com esta skill, **a regra de idioma** (conteúdo e análise em inglês, sem tradução) e um resumo do método em tabela.
1. **Configuração**, em duas células comentadas; nenhum parâmetro fica espalhado pelo código:
   - **1.1 Parâmetros da coleta:** `GOVERNO`, `ANO_INICIAL`, `ANO_FINAL`, `DATA_INICIAL`, `DATA_FINAL`, `ARQUIVO_JSON`, `NOTEBOOK`, `VERSAO_SKILL` (versão desta skill), `URL_LISTAGEM`, `ITENS_POR_PAGINA = 7`, `INDEX_INICIAL`, `INDEX_FINAL`, `NOTA_FINAL_INDICADA`, `LIMITE_PAGINAS = None`, `PARAR_NO_INICIO_DO_PERIODO = True`, `NAO_ENCONTRADO = "(não encontrado)"`, `MODO_COLETA = "retomar"`, `DECISAO_ROBOTS_TXT`, `USER_AGENT`, `PAUSA_ENTRE_REQUISICOES = 2.0`, `TIMEOUT_CONEXAO = 20`, `TIMEOUT_LEITURA = 60`, `ESPERA_REPETICAO = 3`, `LIMITE_POR_NOTA = 120`, `LIMITE_BLOQUEIOS_SEGUIDOS = 5`, `TENTATIVAS_INDISPONIVEL = 3`, `TENTATIVAS_ESTRUTURA = 3`, `MARCAS_DESAFIO`, `PAGINA_DE_ERRO`, `MOSTRAR_COLETA = True`, `CARACTERES_NA_TELA = None`, `SELETORES` (seção 3.2).
   - **1.2 Parâmetros e dicionários da análise prévia:** `TOP_N = 15`, `TOP_PALAVRAS = 20`, `TAMANHO_AMOSTRA = 5`, `SEMENTE_AMOSTRA = 42`, `SALVAR_FIGURAS = False`, `PASTA_FIGURAS`, e os dicionários `PAISES`, `CHINA`, `EXPRESSOES_MASCARADAS`, `NOMES_NAO_CONTADOS`, `BLOCOS`, `TERMOS_DE_INTERESSE`, `PADRAO_DOCUMENTOS_CONJUNTOS`, `STOPWORDS_TITULOS` e `PALAVRAS_DE_DATA`, **com nomes e variantes em inglês**.
2. **Ambiente e funções:** restrição de pasta (o notebook só roda de dentro da pasta do seu governo), bibliotecas (`httpx`, `beautifulsoup4` com `lxml`, `pandas`, `numpy`, `matplotlib`), leitura das datas em inglês por tabela própria, e não pelo idioma do sistema (Anexo A.4), função de acesso com repetição, conferência do robots.txt, leitura da listagem e da nota, extração e conferência dos parágrafos, gravação atômica, passagens, verificações e acompanhamento na tela (célula 2.7).
3. **Condições de acesso e estrutura do site:** robots.txt, sitemap, desafio anti-robô, conferência da página inicial (seção 4.2, item 8) e leitura dessa página e da primeira nota do período, com os campos extraídos exibidos ao lado do trecho do HTML. Se algo falhar, **a coleta não começa**.
4. **Coleta:** primeira passagem, com o acompanhamento da seção 4.10 e a gravação ao fim de cada página.
5. **Segunda passagem e conferência da coleta:** as notas que não entraram no banco; as verificações da seção 7.1, feitas sobre o banco **relido do disco**; e uma **amostra aleatória de 5 notas** (semente fixa) com título, data, hora, primeiro e último parágrafo, em inglês, e link, para conferência manual do pesquisador no site.
6. **Análise prévia do banco** (seção 6.3), feita **exclusivamente a partir do arquivo JSON gravado**: a primeira célula relê o arquivo do disco e mostra o nome, o tamanho, o SHA-256, o status e a cobertura.
7. **Síntese:** tabela final com os números principais do banco e da análise prévia.

### 6.3. Análise prévia do banco (obrigatória)

Regras gerais:

- **Fonte única: o banco `.json` gravado**, identificado pelo SHA-256 exibido no início da seção.
- **Análise em inglês.** A busca é feita no texto original, com variantes em inglês, e os resultados são exibidos com os nomes em inglês. A explicação em português não traduz o que cita (seção 1.6).
- O marcador `(não encontrado)` vira valor ausente, e cada tabela informa quantas notas ficaram fora por isso.
- A unidade de contagem é a **nota**. "Notas que citam X" conta cada nota uma vez, por mais que o nome se repita nela. Toda porcentagem diz qual é o denominador.
- **O corpus é pequeno** (71 e 84 notas). Cada nota vale mais de 1 ponto percentual, e por isso o número absoluto acompanha sempre a porcentagem.
- **Só os meses e os dias cobertos por inteiro** (seção 4.5) entram em médias mensais, rankings de meses, distribuição por mês do ano e porcentagem de dias com nota. **Anos incompletos** são identificados nas tabelas.
- Rankings com `TOP_N` incluem **todos os empatados** com o último colocado.
- Depois de cada tabela ou figura, dois textos curtos: **Como foi construído** (dados, filtros, critério de contagem, parâmetros) e **O que mostra** (descrição objetiva, sem interpretação além do que os números sustentam).

Conteúdo mínimo:

**A. Visão geral e qualidade do banco**
1. Total de notas; primeira e última data; cobertura; notas da listagem do período × notas do banco.
2. Campos `(não encontrado)` por campo, em número e porcentagem; lista das notas afetadas.
3. Duplicatas por link (deve ser zero).
4. Notas com o mesmo título e a mesma data e links diferentes, com a indicação de se os corpos são idênticos; pares de notas vizinhas fora da ordem cronológica.
5. Documentos conjuntos: títulos com *Joint Statement*, *Joint Declaration*, *Joint Communiqué*, *Joint Press Communiqué*, *Joint Action Plan* ou *Common Understanding* (`PADRAO_DOCUMENTOS_CONJUNTOS`, editável).
6. Notas com anexo, notas com imagem e ocorrências por tipo.

**B. Volume no tempo**
1. Notas por ano: total, porcentagem, meses cobertos e média mensal.
2. Série mensal, com a média dos meses cobertos por inteiro.
3. Os 10 meses com mais notas e os 10 com menos.
4. Distribuição por mês do ano, em total e em média por ano.
5. Dia da semana e faixa de horário, pela hora mostrada na página da nota, com a ressalva de que o site não informa o fuso.
6. Dias com mais notas e porcentagem dos dias da janela com pelo menos uma nota.

**C. Extensão das notas**
1. Parágrafos e palavras por nota: média, mediana, mínimo, máximo e distribuição.
2. Média de palavras por ano.
3. As 5 notas mais longas e as 5 mais curtas. A extensão em palavras **não é comparável** à das notas do MRE, porque os idiomas são diferentes.

**D. Países citados nos títulos**
1. Ranking dos países mais citados (`TOP_N`), em número e porcentagem de notas.
2. Derivados: notas que citam ao menos um país; ao menos um além de *Brazil* e *China*; dois ou mais; média por título; pares de países no mesmo título.
3. Países mais citados por ano (tabela e mapa de calor).
4. Agregação por região, segundo as **regiões M49 da Divisão de Estatística da ONU**, com os nomes da seção 1.6. *Western Asia* inclui Turquia, Chipre, Armênia, Azerbaijão e Geórgia; *Asia (excluding Western Asia)* reúne Ásia Central, Meridional e Oriental e Sudeste Asiático, e inclui o Irã; o Egito fica em *Africa*.
5. ***China*** é contada à parte, por ser a emissora. ***Brazil*** entra no ranking, por ser o tema da página, e as tabelas mostram também o país mais citado além dele. Territórios, nomes ambíguos e nomes não contados aparecem em separado.

**E. Blocos, foros e organismos citados nos títulos**
1. Ranking (`TOP_N`), com o tipo de cada um.
2. Derivados: notas que citam ao menos um; ranking por ano; blocos que aparecem com cada um dos 5 países mais citados.

**F. Títulos × corpo das notas**
1. Para os `TOP_N` países e blocos, porcentagem de notas que os citam no título e no corpo, lado a lado.

**G. Termos de interesse da pesquisa**
1. Notas que citam ***Brazil*** e ***artificial intelligence*** (incluindo a sigla *AI*), no título e no corpo, por ano, e notas que citam os dois no corpo. Lista das notas que citam *artificial intelligence* e das que não citam *Brazil*.

**H. Palavras mais frequentes nos títulos**
1. As 20 palavras mais frequentes nos títulos, em inglês, sem lematização e sem as palavras gramaticais do inglês (`STOPWORDS_TITULOS`) nem os nomes dos meses (`PALAVRAS_DE_DATA`).

**Dicionários de países e de blocos.** Ficam na célula 1.2, **visíveis e editáveis** pelo pesquisador:

- `PAISES`: nome → (região, categoria, variantes em inglês). Cobre os 192 Estados-membros da ONU além da China (o notebook confere que, com a China, são 193), os 2 observadores (*Palestine*, *Holy See*), 11 territórios (*Taiwan*, *Hong Kong*, *Macao*, entre outros) e 2 nomes ambíguos (*Korea* e *Congo* sem especificação), cada grupo em categoria própria. As categorias servem só à contagem.
- `BLOCOS`: nome → (tipo, variantes em inglês), com 50 blocos, foros, organismos e mecanismos. Aos do MRE foram acrescentados os próprios da diplomacia chinesa (*SCO*, *FOCAC*, *China-CELAC Forum*, *AIIB*, *G77*) e o mecanismo bilateral (*COSBAN*, *China-Brazil High-Level Coordination and Cooperation Committee*).
- `EXPRESSOES_MASCARADAS`: expressões que contêm nome de país sem se referir a ele (*South China Sea*, *Gulf of Mexico*, *US$ 10*), retiradas antes da busca.
- `NOMES_NAO_CONTADOS`: os gentílicos *Brazilian* e *Chinese*, que não são contados, mas são listados.

**Regras de busca.** Palavra inteira, e o hífen separa palavras (*China-Brazil* cita *Brazil*). Nos países, a variante mais longa é buscada primeiro e o trecho encontrado é retirado antes das mais curtas (assim, *South Sudan* não conta também como *Sudan*, nem *Papua New Guinea* como *Guinea*). **Nomes próprios** exigem a inicial maiúscula e não distinguem caixa no restante. **Siglas** têm caixa exata, o que em inglês é indispensável: *US* (país) não é *us* (pronome), e *WHO* (organização) não é *who*. **Termos comuns** (*artificial intelligence*) não distinguem caixa. Blocos são buscados separadamente: *UN Security Council* conta para *Security Council* e para *UN*.

**Gentílicos: decisão do pesquisador.** *Brazilian* e *Chinese* **não** são contados por padrão, pela mesma regra do MRE. Em inglês o efeito é grande, porque os títulos usam muito o adjetivo (*Wang Yi Meets with Brazilian Foreign Minister…*): em 2019–2022, 25 títulos citam *Brazil* e outros 10 trazem só *Brazilian*; em 2023–2026, são 30 e 32. Contar ou não o adjetivo, portanto, muda o resultado. O notebook lista esses casos e informa os dois números, e a escolha cabe ao pesquisador.

### 6.4. Figuras

- Padrão acadêmico: **título** que diga do que se trata e **subtítulo** que explique o que é medido e o critério; sem nota de base ou de método dentro da imagem; fontes de pelo menos 9 pt; largura de impressão (cerca de 25 cm); paleta segura para daltonismo, sem rosa; em gráficos de pontos, só círculos; eixos com rótulos e unidades.
- **Nomes de países, blocos, regiões, termos e palavras em inglês**, como nas notas; título, subtítulo, eixos e legenda em português. Se a figura for para uma publicação em inglês, o pesquisador comanda a versão em inglês desses textos.
- Quando valores extremos tornam uma figura ilegível, ela mostra os casos até o percentil 95 e diz no subtítulo quantos ficaram fora e entre que valores; as estatísticas e as tabelas usam todos os casos.
- Nas tabelas, o texto é sempre exibido como texto (HTML escapado).
- Por padrão, as figuras **só são exibidas** no notebook (`SALVAR_FIGURAS = False`). Gravação só por comando do pesquisador, em `resultados/<Governo>_(<AAAA>-<AAAA>)/`, na pasta do MFA, em PNG (300 dpi) e PDF, sem sobrescrever resultados anteriores.
- **Cor (comando de 2026-12-15).** As figuras da análise prévia usam a cor do governo: **azul** (`#2171B5`) para Bolsonaro e **vermelho** (`#D7301F`) para Lula III, com o roxo (`#6E2C8F`) na segunda série, a do corpo das notas. Se uma figura usar a cor para representar **países**, valem o verde para o Brasil (`#2E9E4F`), o azul-escuro para os Estados Unidos (`#1F3F8F`), o vermelho-escuro para a China (`#B2182B`) e uma cor característica, escolhida na hora, para os outros. A mesma figura não usa a cor para governo e país ao mesmo tempo (regras completas na `skill_análise.md`, seção 3.8).

### 6.5. Execução

- O agente cria o notebook e o **executa por inteiro**: coleta, conferência e análise prévia, e o entrega **com as saídas**. **Exceção por comando:** quando o pesquisador decide executar ele mesmo, o agente não acessa o site e entrega o notebook sem saídas. Cada coleta de 14/12/2026 levou cerca de 4 minutos.
- **Um notebook de coleta por vez** (seções 2.4, 4.6 e 4.7): antes de começar, o agente confere se há alguma trava `.trava` nas pastas dos governos e avisa o pesquisador, e o notebook não deve ser executado ao mesmo tempo em outro editor. Depois que o agente grava o notebook executado, o pesquisador o recarrega do disco antes de salvar qualquer coisa no editor.
- Mudanças pedidas depois em tabelas ou figuras viram **seções novas** acrescentadas ao notebook (ou logo abaixo da figura, se o pesquisador pedir assim), sem alterar as existentes, salvo comando em contrário.

---

## 7. Verificação e entrega

### 7.1. Verificação obrigatória antes da entrega

1. **Todas as páginas percorridas:** na primeira passagem, da página inicial conferida (seção 4.2, item 8) até a primeira página inteira de notas anteriores ao período (ou até o fim da listagem, ou até `LIMITE_PAGINAS`), sem nenhuma pulada.
2. **Completude:** toda nota do período encontrada na listagem está no banco, inclusive as puladas na primeira passagem; por ano, o número de notas da listagem é igual ao do banco.
3. **Integralidade:** a conferência da seção 4.4 passou em 100% das notas com corpo.
4. **Ausências legítimas:** nenhum `(não encontrado)` decorre de falha de carregamento; as ausências por campo batem com `coleta.campos_nao_encontrados`; nenhum campo de texto vazio (`""`).
5. **Unicidade:** nenhum link repetido; notas com o mesmo título e a mesma data listadas, sem apagar nada.
6. **Período:** todas as datas presentes estão entre a data inicial e a data final.
7. **Amostra conferida:** as 5 notas sorteadas estão exibidas com o link, para conferência manual.
8. **Consistência:** os contadores do bloco `coleta` batem com o conteúdo de `notas`.
9. **Validade técnica:** o JSON abre sem erro, em UTF-8, e o notebook roda do início ao fim sem erro.

As nove são feitas pelo notebook. Antes de entregar, o agente confere ainda, por leitura:

10. **Idioma:** nenhum título, parágrafo, rótulo de país, de bloco, de termo ou de palavra foi traduzido, corrigido ou uniformizado, no banco, nas tabelas, nas figuras e nos textos (seção 1.6).

Se uma verificação falhar, o agente corrige antes de entregar. Se não conseguir, **informa a falha** em vez de entregar um resultado incorreto, e o banco fica com o `status` correspondente.

### 7.2. Entregáveis e mensagem final (sem relatório)

São gravados **apenas** o banco `nota_mfa(AAAA-AAAA).json` e o notebook correspondente. Não há relatório em Markdown, CSV ou qualquer outro formato, salvo comando. No lugar dele, o agente escreve na conversa uma mensagem **curta**, em português, com:

- os arquivos gravados, o período, a cobertura e os totais (páginas percorridas, notas na listagem, notas do período, notas extraídas);
- as ausências por campo e as ocorrências (títulos ou datas diferentes, notas indisponíveis, incluídas por posição, que saíram da listagem);
- as tentativas repetidas e os bloqueios, se houve;
- os números centrais da análise prévia, com os nomes em inglês;
- o que depende da decisão do pesquisador: seletores que mudaram, notas publicadas duas vezes, gentílicos, nomes ambíguos, qualquer dúvida de idioma, cobertura, condições de acesso.

---

## 8. Regras de qualidade e rigor acadêmico

1. **Primazia do pesquisador:** a decisão dele é a última, está acima de qualquer regra desta skill e é levada em consideração acima de tudo.
2. **Inglês do começo ao fim:** as notas são coletadas, gravadas, buscadas, contadas, exibidas e citadas em inglês. Nenhuma tradução arbitrária, em nenhuma etapa.
3. **Todas as páginas, todas as notas:** toda nota do período que está na listagem é aberta e extraída.
4. **Integralidade e literalidade:** o conteúdo de cada nota é integral e idêntico ao do site, com apenas as normalizações da seção 4.8.
5. **Ausência não é falha:** `(não encontrado)` registra só o que de fato não existe na nota; falha de carregamento é repetida, sem nada gravado no lugar da nota.
6. **Sem inferência:** nenhuma data, hora ou título é deduzido, estimado ou completado, nem pelo endereço da página.
7. **Fonte única:** só a versão em inglês do site do MFA. Nada vem de outras fontes ou de outros idiomas sem comando do pesquisador.
8. **Acesso responsável:** uma requisição por vez, um notebook de coleta por vez, com pausa e identificação honesta; bloqueios nunca são contornados.
9. **Neutralidade:** nenhuma nota é incluída ou excluída por tema ou relevância presumida. O vocabulário do MFA é citado como dele, sem suavizar, reforçar ou adotar como descrição da pesquisa.
10. **Um banco por governo:** substituição, reextração ou atualização só por comando do pesquisador.
11. **Transparência:** toda escolha fica no código e no texto do notebook, e toda limitação é informada.
12. **Preservação do material existente:** os notebooks e os bancos das pastas dos governos, a pasta `notebooks/china` e a pasta do MRE não são alterados sem comando.

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** esta pesquisa é financiada pela FAPESP e segue o *Código de Boas Práticas Científicas* da instituição. Uma coleta incompleta, com notas faltando, parágrafos perdidos, palavras traduzidas sem registro ou dados de outras fontes, compromete todas as etapas seguintes e a validade dos resultados publicados. O padrão exigido é o máximo, e **a decisão final é sempre do pesquisador**.

---

## Anexo A — Código de referência

O código abaixo é o dos dois notebooks desta pasta, copiado sem alteração (só os caracteres de `LARGURA_ZERO`, invisíveis no notebook, aparecem aqui pelos seus códigos), e fez as coletas de 14/12/2026 (155 notas, 9 verificações OK em cada banco). Como não houve queda, nota pulada nem bloqueio nessas coletas, **os caminhos de falha (repetição, segunda passagem com notas a buscar, interrupção por bloqueio) ainda não foram exercitados no site do MFA**. Eles vêm do código do MRE, cujos testes estão no Anexo A da skill de lá; não há registro de teste equivalente da versão do MFA. Os próximos notebooks usam este código, ajustando apenas o que a verificação da estrutura exigir.

### A.1. Acesso com repetição em looping

```python
class BloqueioDeAcesso(Exception):
    """HTTP 403 ou desafio anti-robô persistente. A coleta para; nunca se contorna (protocolo, seção 3.3)."""


class EstruturaInesperada(Exception):
    """A página carregou, mas sem a estrutura esperada: o site mudou (protocolo, seção 3.2)."""


class FalhaDeIntegralidade(Exception):
    """O texto extraído de uma notícia não confere com o corpo da página (protocolo, seção 4.4)."""


class NotaNaoCarregada(Exception):
    """A página de uma notícia não carregou em LIMITE_POR_NOTA segundos. A notícia é pulada nesta passagem, sem nada
    gravado no lugar dela, e buscada de novo na segunda passagem."""


REGISTRO_ACESSO = {"requisicoes": 0, "tentativas_repetidas": 0, "bloqueios": 0}
AVISO = "⚠"   # marca, na tela, as quedas do site, as notícias puladas e os itens ausentes


def criar_cliente():
    """Um único cliente HTTP, com conexão persistente, timeouts explícitos e identificação honesta."""
    return httpx.Client(
        headers={"User-Agent": USER_AGENT, "Accept-Language": "en;q=0.9"},
        timeout=httpx.Timeout(TIMEOUT_LEITURA, connect=TIMEOUT_CONEXAO),
        follow_redirects=True,
    )


def redirecionada_ao_erro(resposta):
    """True se o site redirecionou o endereço pedido para a sua página de erro. É assim, e não com HTTP 404, que o
    MFA responde a uma página inexistente (verificado em 14/12/2026)."""
    return bool(resposta.history) and PAGINA_DE_ERRO in resposta.url.path


def obter_html(cliente, url, pagina_valida, dormir=time.sleep, limite=None, tentativas_indisponivel=None):
    """Devolve o HTML somente quando a página foi de fato lida (pagina_valida(html) é True).
    Timeout, queda de conexão, HTTP 429 e 5xx: nova tentativa a cada ESPERA_REPETICAO segundos, em looping.
      Sem `limite` (páginas da listagem), até a página carregar. Com `limite` (páginas das notícias), nenhuma
      tentativa começa depois de `limite` segundos da primeira; esgotado o tempo, levanta NotaNaoCarregada.
    HTTP 404/410, ou redirecionamento para a página de erro do site (página inexistente): devolve None depois de
      TENTATIVAS_INDISPONIVEL tentativas (ou de `tentativas_indisponivel`).
    HTTP 403 ou desafio anti-robô: depois de LIMITE_BLOQUEIOS_SEGUIDOS, interrompe (nunca contorna).
    Página fora do padrão: depois de TENTATIVAS_ESTRUTURA, interrompe."""
    tentativas_indisponivel = tentativas_indisponivel or TENTATIVAS_INDISPONIVEL
    tentativa = indisponivel = bloqueios = fora_do_padrao = 0
    inicio = time.monotonic()
    while True:
        tentativa += 1
        REGISTRO_ACESSO["requisicoes"] += 1
        espera_servidor = None
        opcoes = {}
        if limite is not None:   # nenhuma tentativa vai muito além do limite da notícia
            restante = max(limite - (time.monotonic() - inicio), 1.0)
            opcoes["timeout"] = httpx.Timeout(min(TIMEOUT_LEITURA, restante), connect=min(TIMEOUT_CONEXAO, restante))
        try:
            resposta = cliente.get(url, **opcoes)
        except httpx.RequestError as erro:   # timeout, conexão recusada ou interrompida, redirecionamentos em excesso
            motivo = f"o site não respondeu ({type(erro).__name__})"
        else:
            codigo = resposta.status_code
            inexistente = codigo == 200 and redirecionada_ao_erro(resposta)
            if inexistente:   # o site responde à página inexistente com a sua página de erro
                codigo = 404
            if codigo == 200:
                html = BeautifulSoup(resposta.content, "lxml")   # a codificação vem da própria página (UTF-8)
                if pagina_valida(html):
                    dormir(PAUSA_ENTRE_REQUISICOES)
                    return html
            if not inexistente and any(marca in resposta.text for marca in MARCAS_DESAFIO):
                codigo = 403   # desafio anti-robô, com qualquer código HTTP (por exemplo, 521 com cookie de verificação)
            elif codigo == 200:
                fora_do_padrao += 1
                if fora_do_padrao >= TENTATIVAS_ESTRUTURA:
                    raise EstruturaInesperada(url)
                motivo = "página fora do padrão esperado"
            if codigo in (404, 410):
                indisponivel += 1
                if indisponivel >= tentativas_indisponivel:
                    dormir(PAUSA_ENTRE_REQUISICOES)
                    return None
                motivo = ("página inexistente (o site redirecionou o endereço para a sua página de erro)" if inexistente
                          else f"HTTP {codigo} (página não encontrada)")
            elif codigo == 403:
                bloqueios += 1
                REGISTRO_ACESSO["bloqueios"] += 1
                if bloqueios >= LIMITE_BLOQUEIOS_SEGUIDOS:
                    raise BloqueioDeAcesso(url)
                motivo = "bloqueio ou desafio anti-robô"
            elif codigo == 429 or codigo >= 500:
                motivo = f"o site caiu (HTTP {codigo})"
                espera_servidor = resposta.headers.get("Retry-After")
            elif codigo != 200:
                motivo = f"HTTP {codigo}"
        decorrido = time.monotonic() - inicio
        espera = ESPERA_REPETICAO
        if espera_servidor and espera_servidor.isdigit():   # o servidor pediu uma espera maior
            espera = max(espera, int(espera_servidor))
        if limite is not None and decorrido + espera >= limite:   # nenhuma tentativa começa depois do limite
            print(f"  {AVISO} [tentativa {tentativa}] {motivo} em {url} — {int(decorrido)} s nesta notícia: "
                  f"limite de {limite} s atingido, a notícia será pulada")
            dormir(espera)   # a mesma pausa depois da falha, antes de pedir a próxima notícia
            raise NotaNaoCarregada(f"{tentativa} tentativa(s), a cada {espera} s; última falha: {motivo}")
        REGISTRO_ACESSO["tentativas_repetidas"] += 1
        print(f"  {AVISO} [tentativa {tentativa}] {motivo} em {url} — nova tentativa em {espera} s"
              + (f" ({int(decorrido)} s nesta notícia; limite de {limite} s)" if limite is not None else ""))
        dormir(espera)
```

### A.2. Parágrafos integrais e conferência

```python
# Extração integral (Anexo A.2 do protocolo)
BLOCOS_HTML = {"address", "article", "aside", "blockquote", "caption", "dd", "div", "dl", "dt",
               "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header",
               "hr", "li", "ol", "p", "pre", "section", "table", "tbody", "td", "tfoot", "th",
               "thead", "tr", "ul"}
DESCARTADOS = {"script", "style", "noscript", "template"}
MIDIAS = ("video", "audio", "iframe", "embed", "object")   # mídias incorporadas ao corpo, que não são texto
LARGURA_ZERO = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"))


def normalizar(texto):
    """Só as normalizações da seção 4.8 do protocolo. A troca do espaço não separável pelo espaço comum vale aqui para
    todos os espaços tipográficos, porque o site do MFA usa o espaço U+2002 (EN SPACE) entre as palavras."""
    texto = unicodedata.normalize("NFC", texto).translate(LARGURA_ZERO)
    linhas = (re.sub(r"[^\S\n]+", " ", linha).strip() for linha in texto.split("\n"))
    return "\n".join(linha for linha in linhas if linha)


def texto_em_linha(elemento):
    """Texto de um elemento em uma única linha (títulos, datas); '' se não houver elemento."""
    if elemento is None:
        return ""
    return re.sub(r"\s+", " ", normalizar(elemento.get_text())).strip()


def extrair_paragrafos(corpo):
    """Uma unidade por bloco de texto do corpo, na ordem do site; <br> vira \n na mesma unidade."""
    unidades, atual = [], []

    def fechar():
        texto = normalizar("".join(atual))
        atual.clear()
        if texto:
            unidades.append(texto)

    def percorrer(no):
        for filho in no.children:
            if isinstance(filho, NavigableString):
                if not isinstance(filho, PreformattedString):  # comentários, CDATA
                    atual.append(str(filho).replace("\n", " "))
            elif filho.name in DESCARTADOS:
                continue
            elif filho.name == "br":
                atual.append("\n")
            elif filho.name in BLOCOS_HTML:
                fechar()
                percorrer(filho)
                fechar()
            else:
                percorrer(filho)

    percorrer(corpo)
    fechar()
    return unidades


def conferir_integralidade(corpo, paragrafos):
    """True se todo o texto do corpo, sem espaços, está nos parágrafos, na mesma ordem."""
    copia = copy(corpo)
    for elemento in copia.find_all(DESCARTADOS):
        elemento.decompose()

    def compacto(texto):
        return re.sub(r"\s+", "", unicodedata.normalize("NFC", texto).translate(LARGURA_ZERO))

    return compacto(copia.get_text()) == compacto("".join(paragrafos))
```

### A.3. Página inicial do governo

Usa as funções de leitura da listagem do notebook (`nome_da_pagina`, `url_da_pagina`, `ler_listagem`, `ler_item_da_listagem`, `data_de`) e `PAGINA_INDICADA_INICIAL = INDEX_INICIAL + 1`.

```python
def confirmar_pagina_inicial(cliente):
    """Página em que a primeira passagem começa: a indicada em INDEX_INICIAL, desde que nenhuma notícia do período
    fique antes dela. A listagem vai da notícia mais recente para a mais antiga, mas com pequenas inversões (em
    14/12/2026, um par de notícias vizinhas, com 2 dias de diferença); por isso, a página anterior à inicial é lida e não pode ter
    notícia do período: todas as suas notícias datadas têm de ser posteriores a DATA_FINAL. Se alguma não for (por
    exemplo, porque notícias retiradas do site fizeram as demais subirem), a passagem recua uma página, e a conferência
    se repete. A primeira página da listagem não tem página anterior. Devolve (número da página inicial, explicação)."""
    pagina = PAGINA_INDICADA_INICIAL
    while pagina > 1:
        anterior = pagina - 1
        html, artigos = ler_listagem(cliente, anterior)
        if html is None:
            raise EstruturaInesperada(f"a página {anterior} da listagem ({nome_da_pagina(anterior)}), anterior à "
                                      f"página inicial, não existe: {url_da_pagina(anterior)}")
        datas = [d for d in (data_de(ler_item_da_listagem(a)["data"]) for a in artigos) if d]
        if datas and min(datas) > D_FIM:
            return pagina, (f"a página anterior ({anterior}, {nome_da_pagina(anterior)}) não tem notícias do período: "
                            f"as suas notícias datadas vão de {max(datas):%d/%m/%Y} a {min(datas):%d/%m/%Y}, depois de "
                            f"{D_FIM:%d/%m/%Y}")
        situacao = (f"tem notícia de {min(datas):%d/%m/%Y}, que não é posterior a {D_FIM:%d/%m/%Y}" if datas
                    else "não tem notícias datadas")
        print(f"{AVISO} A página {anterior} ({nome_da_pagina(anterior)}), anterior à página inicial {pagina}, "
              f"{situacao}: notícias do período podem estar nela. A passagem recua uma página, e a conferência se repete.")
        pagina = anterior
    return 1, "primeira página da listagem (index.html), onde estão as notícias mais recentes"
```

### A.4. Leitura das datas em inglês

A data do banco é a literal do site. Esta função só a interpreta, para decidir o período e ordenar, com uma tabela própria de meses, para não depender do idioma do sistema.

```python
MESES_EN = {nome: numero for numero, nome in enumerate(
    ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
     "November", "December"), 1)}
RE_DATA = re.compile(r"(?<![A-Za-z])(" + "|".join(MESES_EN) + r")\s+(\d{1,2}),\s*(\d{4})(?!\d)")


def data_de(texto):
    """'October 27, 2026' (data do site) ou '27/10/2026' (data derivada) -> date(2026, 10, 27); None se ausente ou
    fora do formato."""
    if not isinstance(texto, str):
        return None
    texto = texto.strip()
    achado = RE_DATA.fullmatch(texto)
    try:
        if achado:
            return date(int(achado.group(3)), MESES_EN[achado.group(1)], int(achado.group(2)))
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        return None
```
