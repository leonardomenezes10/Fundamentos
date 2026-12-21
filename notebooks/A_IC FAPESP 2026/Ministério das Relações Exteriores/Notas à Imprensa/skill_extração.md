---
name: skill_extração
description: Coleta das Notas à Imprensa do Ministério das Relações Exteriores (MRE), um governo por vez (IC FAPESP 2026). Percorre, página a página, TODAS as páginas da listagem de Notas à Imprensa do site do MRE que trazem notas do período (da primeira página do período, conferida, até a primeira página inteira anterior a ele), entra em cada nota do período e extrai de forma integral página, título, link, data, hora, número da nota e parágrafos, registrando "(não encontrado)" quando um item não existe na nota. Repete a cada 3 s, em looping, os acessos que falham por queda do site ou timeout; a nota que não carrega em 2 minutos é pulada e buscada de novo numa segunda passagem, que abre só as notas que não entraram no banco, e o banco só é dado como concluído quando não falta nenhuma nota do período. Mostra na tela, nota a nota, o que está sendo coletado. Abastece, à medida que extrai, o banco de dados do recorte: nota_mre(AAAA-AAAA).json, um por governo, ou nota_mre(AAAA).json, um por ano, quando o pesquisador divide a coleta por ano (Lula III; Bolsonaro, a começar por 2021 e 2022), e exige no mesmo notebook uma análise prévia do banco (volume, tempo, países, blocos e derivados), feita exclusivamente a partir do arquivo .json gravado. Não produz relatório.
etapa: 01
versao: 1.4
data: 2026-12-11
---

# Skill de Extração — Notas à Imprensa do MRE (Etapa 01)

> **Do que trata esta pasta.** As análises feitas na pasta `notebooks/A_IC FAPESP 2026/Ministério das Relações Exteriores/Notas à Imprensa/` dizem respeito à **coleta de dados das Notas à Imprensa do Ministério das Relações Exteriores (MRE)**, publicadas em <https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/notas-a-imprensa>, e à análise desses dados. Esta skill cuida da **extração** e da análise prévia de cada banco; a análise das notas, por governo e entre governos, segue a `skill_análise.md` (Etapa 02).

> **Aplicação obrigatória.** Toda coleta de Notas à Imprensa feita nesta pasta **deve** passar por esta skill. Nenhuma coleta pode ser feita fora deste protocolo, de forma parcial ou por atalho. Sempre que for pedido um comando de coleta ou de criação de notebook nesta pasta, o agente lê esta skill antes de começar e a cumpre por inteiro.

> ⚠️ **O COMANDO DO PESQUISADOR É A DECISÃO FINAL E É OBEDECIDO EM ÚLTIMA INSTÂNCIA.** Ele prevalece sobre qualquer regra desta skill e sobre qualquer julgamento do agente. Os comandos já dados estão na seção 2 e são obrigatórios; um comando novo prevalece inclusive sobre eles. O agente não reinterpreta, não "melhora" e não deixa de cumprir um comando por achar outra solução mais adequada. Se enxergar um risco, cumpre e menciona o risco em uma linha.

> ⚠️ **INTEGRALIDADE.** A coleta **percorre todas as páginas** da listagem que trazem notas do período, da primeira página que traz notas do período até a primeira página inteira de notas anteriores a ele (seção 4.2), **entra em todas as notas** do período e extrai o conteúdo de cada uma **de maneira integral**. Nenhuma página da listagem é pulada, nenhuma nota do período fica de fora e nenhum parágrafo é resumido, cortado ou omitido. Quando o site cai, a página é pedida de novo a cada 3 s, em looping, até ser lida; só a nota que não carrega em 2 minutos fica para a segunda passagem, que abre só as notas que não entraram no banco, e o banco só é dado como concluído quando não falta nenhuma nota do período (seção 4.6).

> ⚠️ **A ANÁLISE PRÉVIA PARTE DO BANCO DE DADOS `.JSON` GRAVADO.** Neste e em todos os notebooks desta pasta, a análise prévia é feita **exclusivamente a partir do arquivo `.json` do banco gravado em disco** (`nota_mre(AAAA-AAAA).json` ou, na coleta por ano, `nota_mre(AAAA).json`), relido no início da seção de análise. Ela **nunca** usa variáveis da coleta em memória, o site do MRE ou outra fonte. Assim, a análise pode ser refeita a qualquer momento sem coletar de novo (`MODO_COLETA = "não coletar"`, que não acessa o site), e cada resultado corresponde a um arquivo identificado: o notebook mostra o tamanho e o SHA-256 do arquivo analisado (comando do pesquisador de 2026-12-04; seções 6.2 e 6.3).

> **Organização da pasta (comando de 2026-12-15).** Os bancos e os notebooks de cada governo ficam em `Governo Lula III/` e `Governo Bolsonaro/`. A extração 2023–2026 inteira, o CSV, o `gerar_json.py` e o `relatorio_alteracoes.md` ficam em `Outros/`. As skills ficam na raiz. Desde 21/12/2026, por comando, tudo isso está em `Notas à Imprensa/`, dentro da pasta do MRE. Onde esta skill diz "nesta pasta" ou "pasta do MRE", vale essa organização.

---

## 1. Contexto

### 1.1. A pesquisa e o corpus

Esta skill integra o projeto de Iniciação Científica *"As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência Artificial"* (FAPESP, Processo nº 2026/04597-1). As Notas à Imprensa são a forma mais regular e pública com que o Itamaraty se manifesta sobre a política externa brasileira: visitas, acordos, eleições, conflitos, catástrofes, foros multilaterais. Reunidas por governo, elas permitem observar com quem o Brasil fala, sobre o quê e com que frequência, e situar nesse conjunto as relações com a China e a agenda de tecnologia e de inteligência artificial.

As notas estão **em português** e são coletadas e analisadas nesse idioma. O agente não traduz nada.

Os dados produzidos aqui sustentam análises e visualizações que entram em relatórios científicos. Por isso, **qualquer falha de coleta (nota faltando, parágrafo perdido, campo trocado, nota duplicada) passa para todas as etapas seguintes** e compromete a validade dos resultados.

### 1.2. Rigor acadêmico e metodológico

- Cada comando é executado conforme esta skill e o pedido do pesquisador, sem atalhos.
- O procedimento é **reprodutível**: outra pessoa que rode o mesmo notebook, com a mesma configuração, sobre o mesmo estado do site, chega ao mesmo banco de dados.
- O procedimento é **auditável**: cada nota guarda o link e a página da listagem em que foi encontrada, e o banco registra quando e em que condições foi coletado.
- Toda escolha (seletores, limites de repetição, dicionários de países e blocos, recortes) fica **visível no código** e **descrita em texto** no notebook.
- Se o **comando** do pesquisador for ambíguo, contraditório ou não estiver coberto por esta skill, o agente **para e pergunta**. Dúvidas técnicas sobre o **site** (um seletor que mudou, um formato novo de data) são resolvidas pelo agente, com registro no notebook e na mensagem final.

### 1.3. Restrição de ambiente e de fontes

- **Pasta de atuação exclusiva:** `notebooks/A_IC FAPESP 2026/Ministério das Relações Exteriores/Notas à Imprensa/`.
- **Fonte única:** o site oficial do MRE, a partir da página de listagem indicada acima e das páginas das notas a que ela leva. **Exceção por comando (2026-12-14):** as notas de 2019 e 2020 do governo Bolsonaro, que não estão públicas no site, vêm do CSV `notas_mre_2019_2020.csv`, reunido pelo pesquisador, e as 6 notas que o Excel cortou no meio do texto são complementadas pelas fontes indicadas por ele (seção 2.3).
- **Modelo de referência:** `notebooks/MRE/MRE_Notas.ipynb`, indicado pelo pesquisador. Ele mostra o que se quer obter, mas está defasado (seção 4.9). Pode ser **lido** para entender o pedido; não é alterado, não é executado e os seus dados (`notebooks/MRE/nota_mre.json`) **não são insumo** do banco novo.
- **É PROIBIDO**, salvo pedido expresso do pesquisador:
  - completar, corrigir ou datar notas com outras fontes: arquivos antigos do Itamaraty, Internet Archive (*Wayback Machine*), agências de notícias, bancos de terceiros, o banco antigo ou o conhecimento prévio do modelo;
  - abrir os arquivos anexos às notas (PDF e outros) ou as páginas para as quais elas apontam;
  - usar análises, resultados ou arquivos de outras pastas do repositório;
  - ler, criar, alterar ou apagar arquivos fora desta pasta. Arquivos temporários ficam fora do repositório.

### 1.4. Posição desta skill no fluxo de trabalho

| Etapa | Função | Onde |
|---|---|---|
| **01** | **Coleta integral das notas de um governo para o banco `nota_mre(AAAA-AAAA).json` (ou de um ano, para `nota_mre(AAAA).json`, quando o pesquisador divide a coleta por ano) + análise prévia, feita a partir do banco gravado** | **esta skill**, no notebook do governo (ou do ano) |
| 02 (final) | Análise das notas por governo e entre os dois governos, por comandos do pesquisador | `skill_análise.md`, nos notebooks `Análise_MRE_…` |

A análise prévia (seção 6.3) é **descritiva**: ela conhece o banco (quantas notas, quando, sobre quem) e confere a coleta. Não interpreta enquadramentos, não compara governos e não faz análise lexical; isso fica para a Etapa 02.

### 1.5. Autoridade do pesquisador e autonomia do agente

Ordem de precedência, da mais forte para a mais fraca:

1. **o comando atual do pesquisador;**
2. **os comandos registrados na seção 2;**
3. as demais regras desta skill;
4. o julgamento do agente, apenas no que os itens anteriores não definem.

Autonomia não é arbítrio: toda decisão do agente vale igualmente para todas as notas, fica registrada no notebook e é informada na mensagem final.

---

## 2. Comandos do pesquisador para este corpus

### 2.1. Governos registrados

Um governo, um banco de dados, um notebook; quando o pesquisador divide a coleta por ano, **um ano, um banco de dados, um notebook** (Lula III, comando de 2026-12-11). O **espaço amostral** é dado pelos anos indicados pelo pesquisador e decidido pela **data de publicação** que o site mostra para cada nota.

| Governo | Espaço amostral | Datas de publicação incluídas | Banco de dados | Notebook | Registro |
|---|---|---|---|---|---|
| Lula III | 2023–2026, **coletado por ano** (2023, 2024, 2025 e 2026) | 01/01/2023 a 31/12/2026; cada ano, de 01/01 a 31/12 | `nota_mre(2023).json`, `nota_mre(2024).json`, `nota_mre(2025).json`, `nota_mre(2026).json` | `Notas_MRE_Lula_III_(2023).ipynb`, `…(2024).ipynb`, `…(2025).ipynb`, `…(2026).ipynb` | Comando de 2026-12-04; notebook do governo inteiro criado em 2026-12-04, com coleta de teste nas 5 primeiras páginas e, no mesmo dia, ampliado ao governo inteiro; em 2026-12-10, banco apagado por comando, para a extração ser refeita pelo pesquisador; em 2026-12-11, por comando, coleta dividida por ano, com um notebook e um banco por ano, e banco `nota_mre(2023-2026).json` apagado (o notebook `Notas_MRE_Lula_III_(2023-2026).ipynb` ficou sem alteração e está em `Outros/`) (seção 2.3) |
| Bolsonaro | 2019–2022, **por ano** (comando de 2026-12-14): 2021 e 2022 coletados no site; 2019 e 2020 gerados do CSV do pesquisador | 01/01/2019 a 31/12/2022; cada ano, de 01/01 a 31/12 | `nota_mre(2021).json`, `nota_mre(2022).json`; `notas_mre_2019.json`, `notas_mre_2020.json` (nomes e formato dados pelo prompt do pesquisador) | `Notas_MRE_Bolsonaro_(2019).ipynb`, `Notas_MRE_Bolsonaro_(2020).ipynb`, `Notas_MRE_Bolsonaro_(2021).ipynb`, `Notas_MRE_Bolsonaro_(2022).ipynb` | Comando de 2026-12-04 (governo registrado, com banco e notebook únicos para 2019–2022, não criados); em 2026-12-14, por comando, coleta por ano, com os notebooks de 2021 e 2022 criados a partir dos notebooks do Lula III por ano; ainda em 2026-12-14, por comando, as notas de 2019 e 2020, que não estão públicas no site, passaram a vir do CSV `notas_mre_2019_2020.csv`, com o script `gerar_json.py` e os notebooks de 2019 e 2020 (seção 2.3) |

**Observações sobre os governos registrados**

- **Lula III, ano em curso.** Uma coleta feita antes de 31/12/2026 cobre só até a data da coleta e é registrada como `cobertura = "parcial"`. Completar o ano depois é feito por comando, no modo `"atualizar"` do notebook de 2026 (seção 4.7).
- **Lula III, fim do mandato.** O mandato iniciado em 2023 termina em 5/1/2027 (EC nº 111/2021). As notas de 1º a 4/1/2027 ficam fora do espaço amostral anual, salvo comando do pesquisador.
- **Bolsonaro.** Se a listagem do site não chegar a 01/01/2019, o banco registra a data mais antiga alcançada e `cobertura = "incompleta"`, e o agente informa o pesquisador. Notas ausentes do site não são buscadas em outras fontes sem comando dele.
- **Bolsonaro, 2019 e 2020** (comando de 2026-12-14). As notas desses anos não estão públicas no site: em 14/12/2026, as páginas das notas no gov.br redirecionavam para o login do portal. Os bancos `notas_mre_2019.json` (317 notas) e `notas_mre_2020.json` (172) são gerados do CSV `notas_mre_2019_2020.csv`, reunido pelo pesquisador, pelo script `gerar_json.py`, que segue as Regras 1 a 3 do prompt dele e registra em `relatorio_alteracoes.md` o que foi feito nas 8 notas alteradas. O formato desses bancos é o do prompt (lista de notas, na ordem do CSV, com `titulo`, `data` AAAA-MM-DD, `corpo` e `link`, e `observacao` só nas notas alteradas), e não o da seção 5. Os notebooks de 2019 e 2020 não coletam: conferem o banco contra o CSV e fazem a análise prévia a partir do banco gravado, sem hora, parágrafos e número da nota, que o banco não tem, e com a janela coberta por inteiro igual ao ano, pelo pressuposto de que o CSV reúne todas as notas do ano.

**Lula III por ano** (comando de 2026-12-11). Páginas da listagem indicadas pelo pesquisador para cada ano, em 11/12/2026 (`B_START_INICIAL` e `B_START_FINAL`; seção 4.2, item 8). A página em que um ano começa é a mesma em que termina o ano seguinte, porque ela tem notas dos dois anos.

| Ano | Banco de dados | Notebook | Páginas indicadas pelo pesquisador |
|---|---|---|---|
| 2026 | `nota_mre(2026).json` | `Notas_MRE_Lula_III_(2026).ipynb` | `b_start:int=0` a `b_start:int=360` (páginas 1 a 13) |
| 2025 | `nota_mre(2025).json` | `Notas_MRE_Lula_III_(2025).ipynb` | `b_start:int=360` a `b_start:int=930` (páginas 13 a 32) |
| 2024 | `nota_mre(2024).json` | `Notas_MRE_Lula_III_(2024).ipynb` | `b_start:int=930` a `b_start:int=1560` (páginas 32 a 53) |
| 2023 | `nota_mre(2023).json` | `Notas_MRE_Lula_III_(2023).ipynb` | `b_start:int=1560` a `b_start:int=2190` (páginas 53 a 74) |

**Bolsonaro por ano** (comando de 2026-12-14). Páginas da listagem indicadas pelo pesquisador para cada ano, em 14/12/2026, com o mesmo uso das do Lula III. Na coleta de 2023, concluída em 14/12/2026, a passagem parou em `b_start:int=2220`, a primeira página inteira de notas anteriores a 2023, e viu 31 notas de 2022: ao menos uma estava antes dessa página, e a conferência da página inicial do notebook de 2022 (seção 4.2, item 8) recua se ainda for assim.

| Ano | Banco de dados | Notebook | Páginas indicadas pelo pesquisador |
|---|---|---|---|
| 2022 | `nota_mre(2022).json` | `Notas_MRE_Bolsonaro_(2022).ipynb` | `b_start:int=2220` a `b_start:int=2400` (páginas 75 a 81) |
| 2021 | `nota_mre(2021).json` | `Notas_MRE_Bolsonaro_(2021).ipynb` | `b_start:int=2400` a `b_start:int=2580` (páginas 81 a 87) |
| 2020 | `notas_mre_2020.json` | `Notas_MRE_Bolsonaro_(2020).ipynb` | nenhuma: sem coleta no site; notas do CSV `notas_mre_2019_2020.csv` (comando de 2026-12-14) |
| 2019 | `notas_mre_2019.json` | `Notas_MRE_Bolsonaro_(2019).ipynb` | nenhuma: sem coleta no site; notas do CSV `notas_mre_2019_2020.csv` (comando de 2026-12-14) |

**Como acrescentar um governo.** Quando o pesquisador mandar, o agente acrescenta **uma linha** nesta tabela, com a data do comando, e não altera as demais. O banco e os notebooks ficam na subpasta `Governo <nome>/`. Os nomes seguem o padrão `nota_mre(<ano inicial>-<ano final>).json` e `Notas_MRE_<Governo>_(<ano inicial>-<ano final>).ipynb`, com `<Governo>` sem espaços nem acentos (`Lula_III`, `Bolsonaro`, `Temer`, `Dilma_II`). Na coleta por ano, por comando do pesquisador, `nota_mre(<ano>).json` e `Notas_MRE_<Governo>_(<ano>).ipynb`. Se o pesquisador indicar datas exatas (governo que começa ou termina no meio do ano), elas substituem o ano civil na coluna de datas, e os nomes dos arquivos continuam com os anos.

### 2.2. Comandos comuns a todos os governos

| Comando do pesquisador | Aplicação |
|---|---|
| Partir da página de listagem das Notas à Imprensa do MRE e percorrê-la **página a página, todas as páginas** | Seções 3.1 e 4.2 |
| Entrar em cada nota e extrair, nota a nota: **página, título, link, data, hora, número da nota e parágrafos** | Seção 4.3 |
| Item que não existe na nota → **`(não encontrado)`** | Seção 4.3 |
| Extrair o conteúdo de cada nota **de maneira integral** | Seção 4.4 |
| Se o site cair ou der *timeout*, **tentar de novo a cada 3 s, em looping**, até ler a página (comando de 2026-12-10); se a nota não carregar em **2 minutos** (comando de 2026-12-11; antes, 1 minuto), seguir para a próxima. A **segunda passagem abre só as notas que não entraram no banco** e as insere nele, sem percorrer de novo a listagem (comando de 2026-12-11) | Seções 4.2 e 4.6 |
| Mostrar na saída, enquanto a coleta roda, **o que está sendo coletado**: a página da listagem em que a coleta está e, nota a nota, título, link, número, data, hora e parágrafos, como no `MRE_Notas.ipynb`, com aviso quando o site cai ou um item não existe (comando de 2026-12-10) | Seção 4.10 |
| Abastecer, **à medida que as notas são extraídas**, o banco `nota_mre(AAAA-AAAA).json` (na coleta por ano, `nota_mre(AAAA).json`), com o espaço amostral no nome | Seções 4.7 e 5 |
| **Um `.ipynb` por governo**, com a coleta e a **análise prévia do banco**; quando o pesquisador divide a coleta por ano, **um `.ipynb` e um banco por ano**, com a mesma estrutura, a mesma extração e a mesma análise prévia, a partir das páginas da listagem indicadas por ele (comando de 2026-12-11) | Seções 2.1, 4.2 (item 8) e 6 |
| A análise prévia, neste e nos próximos notebooks, é feita **a partir do banco `.json` gravado** (2026-12-04) | Seções 6.2 e 6.3 |
| A coleta pode ser limitada às primeiras páginas, para teste, por comando (`LIMITE_PAGINAS`); depois, é ampliada no mesmo banco | Seção 4.2 |
| A passagem pela listagem termina na primeira página em que todas as notas são anteriores ao período (`PARAR_NO_INICIO_DO_PERIODO = True`; comando de 2026-12-04) | Seção 4.2, item 7 |
| O modelo `notebooks/MRE/MRE_Notas.ipynb` é só referência; o protocolo atual deve ser mais atualizado, funcional e de maior qualidade | Seção 4.9 |
| Novos governos entram por comando e são registrados na seção 2.1 | Seção 2.1 |
| Não produzir relatório | Seção 7.2 |

### 2.3. Comandos registrados por governo

| Data | Governo | Comando do pesquisador | Aplicação |
|---|---|---|---|
| 2026-12-04 | Lula III | Construir o notebook de extração com base no código do modelo, seguindo esta skill para os parâmetros. Por enquanto, coletar só as **5 primeiras páginas** da listagem (`b_start:int=0` a `b_start:int=120`); se funcionar bem, ampliar por novo comando | `LIMITE_PAGINAS = 5` |
| 2026-12-04 | Lula III | Informado de que o robots.txt traz `Disallow: /mre/*?`, ordenou a coleta dessas páginas paginadas (comando acima) | `DECISAO_ROBOTS_TXT`, copiada para `coleta.condicoes_de_acesso` |
| 2026-12-04 | Lula III | Depois do teste, extrair o governo Lula III **inteiro**: a listagem vai até `b_start:int=2190`, onde está a *Nota à Imprensa nº 1 — Concessão de agrément ao Embaixador designado do Chile no Brasil* (02/01/2023, 18h29); fazer as alterações necessárias para que o notebook cubra esse escopo | `LIMITE_PAGINAS = None`; `PARAR_NO_INICIO_DO_PERIODO = True` (seção 4.2, item 7); `DECISAO_ROBOTS_TXT` ampliada com o novo comando |
| 2026-12-10 | Lula III | Apagar o banco `nota_mre(2023-2026).json` e extrair tudo de novo, com só duas alterações no código e **o resto inalterado**: (1) como o site do MRE cai muito, tentar de novo **a cada 3 s** até a nota carregar e, depois de **1 minuto** na mesma nota sem carregar, ir para a próxima; (2) um bloco de código que mostre, na saída, **o que está sendo coletado** (título, data, número da nota, parágrafos, link da nota e página da listagem), como no `MRE_Notas.ipynb`, informando quando o site cai ou falta um item. A essência continua: extração de todo o conteúdo, dividido nos campos da seção 4.3, e abastecimento do banco JSON. **A execução fica com o pesquisador** | Banco apagado; `ESPERA_REPETICAO = 3` e `LIMITE_POR_NOTA = 60` (seção 4.6); célula 2.7, com `MOSTRAR_COLETA` e `CARACTERES_NA_TELA` (seção 4.10); notebook entregue sem saídas, testado contra o site simulado (Anexo A) |
| 2026-12-11 | Lula III | (1) Criar um `.ipynb` para cada ano, 2023, 2024, 2025 e 2026, com **a mesma estrutura, a mesma extração e a mesma análise prévia ao final**, cada um criando o banco de dados do seu ano, com as páginas da listagem: 2026 até `b_start:int=360`; 2025 de 360 até `b_start:int=930`; 2024 de 930 até `b_start:int=1560`; 2023 de 1560 até `b_start:int=2190`; (2) se uma nota não carregar, tentar por **120 s**, e não 60 s; se não abrir, fazer uma **segunda passagem apenas para as notas que não entraram no banco**, sem rodar todas as notas de novo, e inseri-las no banco; (3) apagar `nota_mre(2023-2026).json` e entregar os quatro notebooks prontos e funcionais, **deixando o pesquisador rodar as células** | Banco `nota_mre(2023-2026).json` e a sua trava órfã apagados; quatro notebooks `Notas_MRE_Lula_III_(AAAA).ipynb`, com `ANO`, `B_START_INICIAL`, `B_START_FINAL` e conferência da página inicial (seção 4.2, item 8); `LIMITE_POR_NOTA = 120` (seção 4.6); segunda passagem só das notas puladas que não estão no banco (seção 4.2, item 5); notebooks entregues sem saídas, testados contra o site simulado (Anexo A) |
| 2026-12-14 | Bolsonaro | Criar, nesta pasta, dois `.ipynb` para a extração das Notas à Imprensa do governo Bolsonaro, um para **2021** e um para **2022**, com a **estrutura idêntica à da extração do governo Lula III** (as células construídas da mesma forma), adaptados e modificados para o governo Bolsonaro, com as páginas da listagem: 2021 de `b_start:int=2580` a `b_start:int=2400`; 2022 de `b_start:int=2400` a `b_start:int=2220` (indicadas da página mais antiga para a mais recente) | Notebooks `Notas_MRE_Bolsonaro_(2021).ipynb` (`B_START_INICIAL = 2400`, `B_START_FINAL = 2580`) e `Notas_MRE_Bolsonaro_(2022).ipynb` (`B_START_INICIAL = 2220`, `B_START_FINAL = 2400`), gerados do `Notas_MRE_Lula_III_(2023).ipynb`: as mesmas 43 células e o mesmo código; mudam `GOVERNO`, `ANO`, `B_START_INICIAL`, `B_START_FINAL`, `DECISAO_ROBOTS_TXT` e os textos que citam o governo, o ano, as páginas e a data da indicação (inclusive na mensagem da seção 4 que compara a última página com notas do ano com a indicada); bancos `nota_mre(2021).json` e `nota_mre(2022).json`, criados na execução; notebooks entregues sem saídas, testados contra o site simulado (Anexo A), sem acesso ao site |
| 2026-12-14 | Bolsonaro | As notas de 2019 e 2020 não estão no site; usar as notas do CSV `notas_mre_2019_2020.csv`, reunido pelo pesquisador (489 notas: 317 de 2019 e 172 de 2020), para montar **um JSON por ano, um `.ipynb` por ano e a análise prévia ao final**, da mesma forma e no mesmo padrão das demais extrações da pasta, seguindo o prompt anexado à conversa: Regra 1, as 481 notas íntegras copiadas sem nenhuma alteração, com parada por erro se alguma sair diferente do CSV; Regra 2, em 2020-013 e 2020-073, retirar a tradução cortada pelo Excel e manter o português; Regra 3, em 2019-170, 2019-287, 2019-304, 2020-125, 2020-141 e 2020-148, preservar o corpo do CSV e acrescentar o texto que falta, baixado com código das fontes indicadas, na ordem, com `User-Agent` de navegador, sem ferramenta que resuma a página, sem tradução e sem texto de memória; gravar também `relatorio_alteracoes.md` e o script do processo | Script `gerar_json.py` (bancos `notas_mre_2019.json` e `notas_mre_2020.json`, gravados só depois das verificações finais do prompt, e relatório `relatorio_alteracoes.md`), executado em 2026-12-14 sem coleta em andamento na pasta: as páginas das notas no gov.br redirecionaram para o login do portal (não contornado); complementos em português, com junção direta, de 2020-125 (texto do Protocolo promulgado pelo Decreto nº 11.092/2022, no Planalto) e 2019-304 (PDFs oficiais do Mercosul, com a Declaração sobre o Caminho dos Jesuítas inteira no fim); em inglês, depois do marcador, de 2019-287, 2020-141 e 2020-148 (worldjpn.net); 2019-170 sem fonte utilizável (gov.br: login; MOFA: HTTP 403, não contornado), com o corpo do CSV mantido e a observação de corpo incompleto. Notebooks `Notas_MRE_Bolsonaro_(2019).ipynb` e `Notas_MRE_Bolsonaro_(2020).ipynb`, derivados do de 2021, sem coleta (`MODO_BANCO = "usar o banco gravado"`; `"gerar de novo"` roda o script), com conferência do CSV e do banco e análise prévia adaptada, entregues executados. Exceções por comando: fonte (seção 1.3), `User-Agent` de navegador no script (seção 3.3) e relatório (seção 7.2) |
| 2026-12-15 | Todos | Organizar os arquivos em pastas: `Governo Lula III`, `Governo Bolsonaro` e `Outros` (a extração 2023–2026 inteira, o CSV, o arquivo `.py` e o relatório de alterações) | Arquivos movidos sem mudança de conteúdo (SHA-256 igual antes e depois). Nos oito notebooks anuais e no `gerar_json.py`, mudaram só os caminhos. Os oito notebooks foram executados depois disso numa cópia, sem coleta e sem erro; o `gerar_json.py` não foi executado, porque acessa a Internet. O notebook `Notas_MRE_Lula_III_(2023-2026).ipynb` não foi alterado: como exige a pasta antiga, não roda de dentro de `Outros/` |
| 2026-12-21 | Todos | Criar duas pastas em `Ministério das Relações Exteriores/`: `Notas à Imprensa/`, com tudo o que se refere às notas (as pastas dos dois governos, `Outros/`, o notebook comparativo e as duas skills), e `Concórdia Itamaraty/` | Arquivos movidos sem mudança de conteúdo (SHA-256 igual antes e depois). Depois disso, mudaram só os caminhos, nos oito notebooks anuais, nos três de análise, nas duas cópias de `ferramentas.py`, nas skills e nos links. Esses 11 notebooks e os 10 da `Análise Brasil-China` foram executados numa cópia, sem coleta e sem erro. O `Notas_MRE_Lula_III_(2023-2026).ipynb` continua sem alteração e sem rodar de dentro de `Outros/` |

---

## 3. A fonte: o site do MRE

### 3.1. Listagem e paginação

- Página inicial da listagem: `https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/notas-a-imprensa`.
- Páginas seguintes: o mesmo endereço com `?b_start:int=N`, em que `N = 0, 30, 60, …` (30 notas por página). A página `k` (1 = primeira) corresponde a `N = 30 × (k − 1)`.
- As notas aparecem **da mais recente para a mais antiga**. Como o MRE publica notas novas todos os dias, o número de páginas **muda com o tempo** (no modelo, a última página em 10/02/2026 era `b_start:int=6210`). Por isso o número de páginas **nunca é fixado no código**: a passagem termina quando alcança o início do período ou o fim da listagem, ambos detectados (seção 4.2). Em 04/12/2026, a paginação indicava 201 páginas, e a primeira nota do governo Lula III (Nota nº 1, 02/01/2023) estava em `b_start:int=2190` (página 74). Em 11/12/2026, segundo os links indicados pelo pesquisador, as notas de 2026 iam até `b_start:int=360`, as de 2025 de 360 a 930, as de 2024 de 930 a 1560 e as de 2023 de 1560 a 2190 (seção 2.1).

### 3.2. Estrutura de referência das páginas

Seletores usados com sucesso no modelo (coleta de 13/07/2026). São **referência, e não garantia**: o notebook os confere a cada execução (seção 6.2, item 3) e, se o site mudar, o agente adapta o código, registra a mudança no notebook e na mensagem final e propõe a atualização desta tabela.

| Item | Página | Seletor de referência | Exemplo |
|---|---|---|---|
| Notas da página | listagem | `div#content-core` → `article` | 30 por página |
| Título | listagem | `h2.tileHeadline` | *Retorno do Brasil ao Pacto Global para Migração…* |
| Link | listagem | `a[href]` do título | `https://www.gov.br/mre/pt-br/…/notas-a-imprensa/<identificador>` |
| Rótulo com o número | listagem | `span.subtitle` | `NOTA À IMPRENSA Nº 199` |
| Data e hora | listagem | `span.summary-view-icon` | `15/06/2026` e `19h30` |
| Corpo da nota | nota | `div[property="rnews:articleBody"]` | parágrafos da nota |

Na página da nota, a busca fica restrita à área principal (`#content`), para não ler o rótulo de outras notas que apareçam em colunas laterais. Alternativas, conferidas na verificação da estrutura: título em `h1.documentFirstHeading`; rótulo em `.nitfSubtitle` (um `p.nitfSubtitle` dentro de `#content > article`, conferido no site em 04/12/2026); data e hora em "Publicado em" (`.documentPublished`); linha fina em `.documentDescription` (presente, mas vazia, nas notas vistas em 04/12/2026); corpo em `div#parent-fieldname-text`.

O rótulo com o número **varia** no site (`Nota à Imprensa nº 4`, `NOTA À IMPRENSA N° 590`, `NOTA À IMPRENSA N. 7`, `NOTA  Nº 12`, entre outras grafias), e a numeração **recomeça a cada ano**. Por isso o número é identificado por padrão (seção 4.3), e o rótulo é guardado literalmente.

### 3.3. Condições de acesso (verificadas em 2026-12-04)

Na redação desta skill, foram verificados três pontos que afetam a coleta:

1. **Desafio anti-robô.** Requisições automatizadas à listagem receberam, com HTTP 200, uma página de desafio em JavaScript (marcas `TSPD` e `bobcmn` no HTML), e não a listagem.
2. **robots.txt.** O arquivo `https://www.gov.br/robots.txt` traz, para todos os robôs (`User-Agent: *`), a regra `Disallow: /mre/*?`, que abrange as **páginas paginadas da listagem** (`?b_start:int=N`). A página inicial da listagem e as páginas das notas (sem `?`) não são abrangidas. O mesmo arquivo também traz `Disallow: /mre/*.pdf$`. Atenção: o `urllib.robotparser` do Python **ignora curingas** e responde, erradamente, que a paginação é permitida; a conferência tem de seguir a RFC 9309, que aceita `*` e `$`.
3. **Sitemap.** O sitemap indicado no robots.txt (`https://www.gov.br/sitemap.xml.gz`) respondeu HTTP 403.

Na execução do notebook do Lula III (04/12/2026), com o User-Agent da pesquisa e o `httpx`, **o desafio anti-robô não foi apresentado**: a listagem e as notas foram lidas normalmente. O site derrubou conexões algumas vezes (`ReadError`, *connection reset*), e a repetição em looping da seção 4.6 recuperou todas.

Regras que decorrem disso:

- **Nunca contornar bloqueio.** É **proibido** resolver ou burlar desafios anti-robô; usar navegador automatizado para passar por verificação; alternar ou falsificar User-Agent, cookies, IPs, proxies ou VPN; usar serviços de terceiros de raspagem; aumentar o ritmo das requisições. Diante de bloqueio persistente, a coleta **para**, grava o que já foi coletado e o agente informa o pesquisador (seção 4.6). Isso vale mesmo contra a ordem de repetir em looping, que se refere a quedas e *timeouts*, e não a bloqueios.
- **Decisão do pesquisador sobre o robots.txt.** Antes da primeira coleta de cada governo, o agente informa o pesquisador sobre a regra `Disallow: /mre/*?`. A coleta das páginas paginadas só é executada com a **decisão expressa dele**, registrada no parâmetro `DECISAO_ROBOTS_TXT` (texto e data) e copiada para o banco. O agente pode mencionar, em uma linha, as vias formais disponíveis: pedido das notas pela Lei de Acesso à Informação (plataforma Fala.BR) ou pedido de autorização ao MRE.
- **Conferência a cada execução.** O notebook refaz essas três verificações sempre que roda, porque elas podem mudar, e mostra o resultado antes de coletar.
- **Identificação honesta.** As requisições usam um User-Agent fixo, que identifica a pesquisa, sem dados pessoais (por exemplo, `Mozilla/5.0 (compatible; pesquisa academica IC-FAPESP 2026/04597-1; Notas a Imprensa do MRE)`). **Exceção por comando (2026-12-14):** o script `gerar_json.py`, que baixa as fontes das 6 notas cortadas de 2019 e 2020, usa `User-Agent` de navegador, como pede o prompt do pesquisador (seção 2.3).

---

## 4. Diretrizes para a coleta

### 4.1. Princípio geral: fidelidade integral

O banco reproduz o que o site publica. Fica **PROIBIDO**:

| Proibido | Exemplo do que não pode acontecer |
|---|---|
| **Omissão** | Pular uma página da listagem, deixar de abrir uma nota do período, perder um parágrafo, um item de lista ou um intertítulo |
| **Abreviação** | Resumir, truncar ou cortar com reticências qualquer título ou parágrafo |
| **Distorção e correção** | Alterar palavras, pontuação, maiúsculas ou acentos; corrigir erros do original; padronizar a grafia do rótulo do número |
| **Inferência** | Preencher um campo ausente por dedução: número pela sequência, data pelas notas vizinhas, título pelo endereço da página. Ausente é `(não encontrado)` |
| **Confusão entre ausência e falha** | Gravar `(não encontrado)` porque a página não carregou. Falha de carregamento é repetida (seção 4.6), nunca registrada como ausência |
| **Duplicação** | Gravar a mesma nota duas vezes (por exemplo, quando uma nota nova empurra a listagem durante a coleta) |
| **Seleção por relevância** | Coletar só as notas sobre China, IA ou qualquer tema. Entram **todas** as notas do período |
| **Mistura de fontes** | Completar o banco com o banco antigo, o Internet Archive ou qualquer outra fonte |
| **Tradução** | Traduzir qualquer trecho, inclusive os termos em outra língua que a nota usa |

### 4.2. Percorrer todas as páginas

1. A coleta começa em `b_start:int=0` (na coleta por ano, na página inicial do ano, conferida antes da coleta: item 8) e avança de 30 em 30, **sem limite fixo no código**, até a primeira página em que todas as notas datadas são anteriores a `DATA_INICIAL` (item 7) ou até o fim da listagem, o que vier antes (salvo o recorte de páginas do item 6, por comando do pesquisador).
2. **Fim da listagem:** uma página **lida com sucesso** (com `div#content-core`) e **sem nenhuma nota**. Quando o site mostrar a paginação, o agente confere que a última página indicada por ela foi alcançada.
3. **Páginas com notas fora do período.** As primeiras páginas da listagem, que só têm notas posteriores ao período (caso dos governos anteriores ao atual), são **todas percorridas**, salvo na coleta por ano, que começa na página inicial do ano, conferida (item 8). Depois do período, a passagem lê ainda a primeira página inteira de notas anteriores a ele (item 7). As notas fora do período são contadas no censo por ano, que permite conferir a completude do banco, mas **não são abertas**. Com `PARAR_NO_INICIO_DO_PERIODO = False`, a passagem segue até o fim da listagem, o que conta as notas de todos os anos e confere a ordem cronológica da listagem inteira.
4. Uma página da listagem que não carrega é pedida de novo, a cada 3 s, até ser lida (seção 4.6). **Nunca se pula** para a página seguinte da listagem sem ter lido a atual. Só a página de uma **nota** que não carrega em 2 minutos (comando de 2026-12-11; antes, 1 minuto) fica para a segunda passagem (item 5), sem nada gravado no lugar dela.
5. **Segunda passagem só das notas que não entraram no banco** (comando do pesquisador de 2026-12-11). Depois da primeira passagem, a segunda **não percorre a listagem de novo**: abre só as notas que a primeira pulou por não carregarem em 2 minutos e que não estão no banco, com o mesmo limite e o mesmo acompanhamento na tela (seção 4.10), e as insere no banco com a página e a posição em que estavam na listagem. Se nenhuma nota foi pulada, não há o que buscar. A nota sem data na listagem é decidida pela data da sua página ou, se nem ela tiver data, pelas notas datadas vizinhas na listagem (seção 4.5). A nota que de novo não carregar continua fora do banco: a verificação 2 falha, e o notebook é executado outra vez com `MODO_COLETA = "retomar"`, que percorre a listagem do ano e abre só as notas que faltam. A completude é conferida contra o censo da primeira passagem; as notas do banco que não aparecerem nas páginas percorridas são **informadas**, e não apagadas. O deslocamento da listagem durante a passagem (notas que o MRE publica ou retira enquanto a coleta roda) é tratado na própria passagem: a chave única impede gravar duas vezes a nota empurrada para a página seguinte, e a parada (item 7) acompanha o deslocamento. **Limite:** a nota que sobe de uma página ainda não lida para a última posição de uma página já lida, porque outra foi retirada durante a coleta, não é vista; sem a releitura da listagem, a falta só aparece na numeração por ano da análise prévia (seção 6.3, A.4), que mostra os números que faltam.
6. **Recorte de páginas por comando.** O pesquisador pode limitar a coleta às N primeiras páginas (`LIMITE_PAGINAS = N`), por exemplo para testar o notebook. Nesse caso, a primeira passagem percorre só N páginas, contadas da página inicial (na coleta por ano, a do ano); o banco fica com `status = "parcial (limite de páginas)"` e `cobertura = "parcial"`; e as verificações da seção 7.1 valem para as páginas percorridas. Para ampliar, aumenta-se o limite (ou `None`, sem limite): a coleta retoma **o mesmo banco**, sem coletar de novo as notas já gravadas, e nenhum arquivo novo é criado. Sem comando, `LIMITE_PAGINAS = None`.
7. **Parada no início do período** (comando do pesquisador de 2026-12-04). A listagem vai da nota mais recente para a mais antiga, com pequenas inversões entre notas próximas: no banco completo de 04/12/2026 (2.209 notas), 55 pares de notas vizinhas estavam fora de ordem, 10 deles entre dias diferentes, 4 com mais de 24 h de diferença e o maior com 3 dias e 20 h (nas 150 notas da coleta de teste, nenhuma inversão de dia). Por isso, com `PARAR_NO_INICIO_DO_PERIODO = True` (padrão), a passagem termina **na primeira página em que todas as notas datadas são anteriores a `DATA_INICIAL`**, e o motivo é registrado como `parada = "início do período alcançado"`. Essa página é lida só na listagem (nenhuma nota dela é aberta) e confirma que nenhuma nota do período ficou depois da primeira nota do governo; se a listagem se deslocar durante a coleta, a parada acompanha o deslocamento. Com `False`, a passagem vai até o fim da listagem (item 3). Na coleta por ano, a página final indicada pelo pesquisador (`B_START_FINAL`) é só referência: ao fim da primeira passagem, o notebook compara com ela a última página com notas do ano e avisa se a listagem se deslocou.
8. **Coleta por ano** (comando do pesquisador de 2026-12-11). Cada notebook coleta um ano (`ANO`), a partir das páginas indicadas pelo pesquisador (`B_START_INICIAL` e `B_START_FINAL`; seção 2.1). Como as notas publicadas depois da indicação empurram as demais para as páginas seguintes, e as retiradas as fazem subir, a página inicial é **conferida antes da coleta** (seção 3 do notebook): a página anterior a ela é lida só na listagem, e todas as suas notas datadas têm de ser posteriores a `DATA_FINAL`; se alguma não for, a passagem recua uma página, e a conferência se repete (Anexo A.3). A primeira página da listagem (2026) não precisa de conferência. As páginas anteriores à inicial, que só têm notas de anos posteriores, não são percorridas. A página inicial e o motivo ficam no banco (`pagina_inicial`, `passagens[].inicio_confirmado` e `condicoes_de_acesso.pagina_inicial`). O fim segue a regra do item 7, e não a página indicada. **Um notebook de coleta por vez:** os notebooks por ano (do Lula III e do Bolsonaro) não são executados ao mesmo tempo, porque juntos fariam requisições em paralelo ao site (seção 4.6).

### 4.3. Campos de cada nota e o marcador `(não encontrado)`

| Campo | Origem | Regra | Se não existir |
|---|---|---|---|
| `pagina` | listagem | Número da página da listagem em que a nota foi encontrada (1 = primeira), na data da coleta | Sempre existe |
| `url_pagina` | listagem | Endereço dessa página | Sempre existe |
| `posicao` | listagem | Posição da nota na página (1 a 30) | Sempre existe |
| `titulo` | listagem; se faltar, título da página da nota | Texto literal | `"(não encontrado)"` |
| `link` | listagem | Endereço absoluto da nota | `"(não encontrado)"`, e a nota não pode ser aberta: `paragrafos` também fica `["(não encontrado)"]` |
| `data` | listagem; se faltar, "Publicado em" da página da nota | Literal, no formato do site (`dd/mm/aaaa`), identificada por padrão, e não pela posição do elemento | `"(não encontrado)"` |
| `hora` | idem | Literal, no formato do site (`19h30`), identificada por padrão | `"(não encontrado)"` |
| `rotulo_numero` | listagem; se faltar, o rótulo na página da nota | Texto literal do rótulo (`NOTA À IMPRENSA Nº 199`) | `"(não encontrado)"` |
| `numero_nota` | `rotulo_numero` | Primeiro número inteiro do rótulo, como texto (`"199"`) | `"(não encontrado)"`, inclusive quando o rótulo existe mas não traz número |
| `paragrafos` | página da nota | Lista com o conteúdo integral do corpo (seção 4.4) | `["(não encontrado)"]` |
| `anexos` | página da nota | Número de links do corpo que levam a arquivos (PDF e outros), que não são abertos | `0` |
| `campos_nao_encontrados` | — | Nomes dos campos marcados como ausentes, para conferência | `[]` |
| `coletada_em` | — | Data e hora da coleta da nota (ISO 8601, horário de Brasília) | Sempre existe |

- O marcador é exatamente **`(não encontrado)`**, com os parênteses, definido uma única vez na configuração (`NAO_ENCONTRADO`).
- Um campo só recebe o marcador quando a página **foi lida** e o item **de fato não existe** nela. Se a página não carregou, não há marcador: há repetição e, para a nota que não carrega em 2 minutos, nova busca na segunda passagem, sem nada gravado no lugar dela.
- As notas sem número (por exemplo, notas conjuntas com outro ministério) são normais no site: ficam com `numero_nota = "(não encontrado)"` e o rótulo literal, se houver.
- Toda nota sem parágrafos tem o motivo registrado em `coleta.ocorrencias`: link ausente na listagem, link para arquivo ou para fora do site do MRE, nota indisponível (HTTP 404/410) ou corpo não encontrado na página lida.

### 4.4. Conteúdo integral da nota

O campo `paragrafos` contém **todo o texto do corpo da nota**, na ordem do site, uma unidade por bloco de texto:

- **Entram:** parágrafos, itens de lista, intertítulos, citações, legendas, células de tabela e texto solto entre blocos. Elementos dentro do texto (links, negrito, itálico) entram com o texto visível. Uma quebra de linha (`<br>`) dentro de um bloco vira `\n` na mesma unidade.
- **Não entram:** o título (tem campo próprio), "Publicado em" e "Atualizado em", botões de compartilhamento, marcadores e assuntos, notas relacionadas, menus, migalhas de navegação e rodapé do portal; os endereços dos links (só o texto visível fica, como `[link]` quando o site escreve assim); scripts, estilos e comentários do HTML; blocos vazios (só espaços).
- **Anexos:** arquivos ligados à nota (PDF e outros) não são abertos (seção 1.3). A mensagem final informa quantas notas remetem a anexos.
- **Linha fina:** se a página da nota tiver um texto de descrição que não seja apenas o rótulo do número, ele não entra em `paragrafos`; o agente conta esses casos e os informa ao pesquisador, que decide.

**Conferência de integralidade, nota a nota.** Retirados os espaços em branco, o texto do corpo da nota tem de ser **idêntico** à concatenação dos parágrafos extraídos. Se não for, a coleta para e o código é corrigido antes de continuar. Nenhuma nota é gravada com perda de texto. O código de referência está no Anexo A.

### 4.5. Recorte pelo período

- Entra a nota cuja data de publicação está entre a data inicial e a data final do governo (seção 2.1), inclusive.
- Se a listagem não trouxer a data, a nota é aberta para ler o "Publicado em". Se nem a página da nota trouxer a data, a nota **entra** quando as notas datadas imediatamente antes e depois dela na listagem estiverem ambas no período, com `data = "(não encontrado)"` e um registro em `coleta.ocorrencias`; nos demais casos, é registrada em `coleta.ocorrencias` e levada ao pesquisador.
- **Cobertura:** `"completa"` quando a listagem alcança notas anteriores à data inicial e a coleta terminou depois da data final; `"parcial"` quando a coleta é anterior à data final (ano em curso) ou quando o recorte de páginas (seção 4.2, item 6) não chega à data inicial; `"incompleta"` quando a listagem acaba antes de chegar à data inicial. O texto de `coleta.cobertura_detalhe` diz qual é o caso.
- **Janela coberta por inteiro:** dias em que todas as notas publicadas estão no banco. Vai do dia seguinte ao da nota mais antiga vista na primeira passagem (esse dia pode continuar na página seguinte) até a véspera do fim dessa passagem (o dia da coleta ainda pode receber notas) ou até a data final, o que vier antes; quando a listagem é percorrida até o fim ou passa da data inicial, começa na data inicial. A análise prévia usa essa janela para decidir quais meses e dias entram em médias e comparações (seção 6.3).

### 4.6. Quedas do site e repetição em looping (comandos do pesquisador de 2026-12-04, 2026-12-10 e 2026-12-11)

O site do MRE cai com frequência. Toda requisição passa por uma única função de acesso, que só devolve a página quando ela foi **de fato lida**, isto é, quando tem a estrutura esperada (`div#content-core` na listagem; o título ou o corpo na nota).

| Situação | Tratamento |
|---|---|
| *Timeout*, conexão recusada ou interrompida, HTTP 5xx, HTTP 429 | **Nova tentativa a cada 3 s, em looping** (`ESPERA_REPETICAO = 3`; comando de 2026-12-10). Se o servidor indicar `Retry-After`, espera-se pelo menos esse tempo. Na **listagem**, as tentativas seguem sem limite, até a página ser lida. Na página de uma **nota**, nenhuma tentativa começa depois de 2 minutos da primeira (`LIMITE_POR_NOTA = 120`; comando de 2026-12-11; antes, 60 s): a nota é **pulada** nessa passagem, sem nada gravado no lugar dela, com aviso na tela e registro em `passagens[].notas_puladas`, e a coleta segue para a próxima nota depois da mesma pausa de 3 s. A segunda passagem abre de novo só as notas puladas que não estão no banco (seção 4.2, item 5). Lida a página, a coleta segue para a próxima |
| Nota pulada também na segunda passagem (o site não a carregou em 2 minutos nenhuma das vezes) | A verificação 2 (completude) falha, o banco fica com `status = "em andamento (verificação com falha)"` e o notebook para na seção 5.2, com a instrução de executá-lo de novo com `MODO_COLETA = "retomar"`: a nova execução percorre a listagem do ano e abre só as notas que faltam |
| HTTP 404 ou 410 na página de uma nota | Mais duas tentativas. Persistindo, a nota é gravada com `paragrafos = ["(não encontrado)"]` e um registro em `coleta.ocorrencias` ("nota indisponível, HTTP 404") |
| HTTP 403 ou página de desafio anti-robô | Conta como bloqueio. Depois de 5 bloqueios seguidos, a coleta **para**, grava o banco com `status = "interrompida (bloqueio)"` e o agente informa o pesquisador. **Nunca se contorna** (seção 3.3) |
| Página carregada, mas sem a estrutura esperada (site mudou, página de manutenção) | Mais duas tentativas; persistindo, a coleta **para** e o agente confere e adapta os seletores (seção 3.2) |
| Interrupção manual (parar o kernel) | O banco é gravado antes de sair; a próxima execução retoma de onde parou (seção 4.7) |
| Outra execução coletando para o mesmo banco (trava ocupada) ou banco alterado por outra execução durante a coleta | A coleta **para sem gravar nada**, para não sobrescrever o trabalho da outra execução (seção 4.7) |

Regras de cortesia com o servidor: **uma requisição por vez** (sem paralelismo; na coleta por ano, um notebook de coleta por vez), pausa de 2 s depois de cada página lida, um único cliente HTTP com conexão persistente e *timeouts* explícitos (20 s para conectar, 60 s para ler; na página de uma nota, nunca além do que falta para o limite de 2 minutos). Cada tentativa repetida aparece na saída do notebook (`⚠ [tentativa 3] o site não respondeu (ReadError) em <url> — nova tentativa em 3 s (7 s nesta nota; limite de 120 s)`) e é somada em `coleta.tentativas_repetidas`. Quando o site derruba a conexão (`ReadError`, 21 das 22 falhas da coleta de 2026-12-04), cabem cerca de 33 tentativas nos 2 minutos da nota; quando o site não responde nada, uma tentativa pode durar o *timeout* de leitura inteiro (60 s), e então cabem duas.

### 4.7. Abastecimento incremental do banco e retomada

- O banco é gravado **à medida que as notas são extraídas**: ao fim de cada página da listagem, ao fim de cada passagem e em qualquer interrupção. Assim, uma queda longa custa no máximo uma página de trabalho.
- A gravação é **atômica**: o JSON é escrito num arquivo temporário da mesma pasta e só então substitui o anterior (`os.replace`). Uma interrupção no meio da gravação não corrompe o banco.
- **Uma coleta por vez.** A gravação atômica não impede que duas execuções simultâneas sobrescrevam uma à outra: em 04/12/2026, o notebook do Lula III rodou ao mesmo tempo no editor e pelo agente, e a execução interrompida no editor gravou por cima do banco já concluído. Por isso: (a) a coleta cria a trava do banco (`nota_mre(AAAA-AAAA).json.trava`; na coleta por ano, `nota_mre(AAAA).json.trava`), com processo, máquina e horário, antes de ler o banco e só começa se nenhuma outra execução ativa a tiver; a trava é liberada ao fim da coleta e em qualquer interrupção, e uma trava de processo encerrado é descartada; (b) antes de cada gravação, a coleta confere se o banco mudou desde a sua última leitura ou gravação e, se mudou, **para sem gravar**. Enquanto o agente executa um notebook desta pasta, ele não é executado em outro editor, e vice-versa.
- **Chave única:** o `link` da nota (sem barra final; sem link, título + data + hora). Antes de abrir uma nota, o código confere se ela já está no banco; se estiver, não a coleta de novo.
- **Modos de coleta** (parâmetro `MODO_COLETA`):

| Modo | Quando | O que faz |
|---|---|---|
| `"retomar"` (padrão) | Banco inexistente ou com `status` diferente de `"concluída"` (inclusive `"parcial (limite de páginas)"` e `"interrompida"`) | Cria o banco ou continua a coleta de onde parou |
| `"atualizar"` | Só por comando do pesquisador (por exemplo, completar 2026, no notebook de 2026) | Percorre de novo a listagem (com a regra de parada da seção 4.2) e acrescenta as notas novas do período, sem reescrever as existentes |
| `"não coletar"` | Banco já gravado; para refazer só a análise | **Não acessa o site**; roda só a conferência e a análise prévia do banco gravado, sem alterá-lo |

- Com o banco `"concluída"` e `MODO_COLETA = "retomar"`, a célula de coleta **não altera nada** e avisa. Reextrair notas existentes, apagar ou substituir o banco só por comando do pesquisador.
- Ao final, as notas ficam na **ordem da listagem** na primeira passagem (da mais recente para a mais antiga; as incluídas na segunda passagem entram na posição em que estavam), com `id` sequencial a partir de 1.

### 4.8. Normalizações permitidas

Apenas estas, aplicadas a títulos, rótulos e parágrafos:

1. normalização Unicode NFC;
2. retirada de caracteres de largura zero (U+200B, U+200C, U+200D, U+2060, U+FEFF);
3. espaço não separável (`&nbsp;`) → espaço comum;
4. espaços e tabulações repetidos → um espaço; retirada dos espaços nas pontas de cada linha;
5. descarte de blocos vazios;
6. links relativos → endereço absoluto.

Qualquer outra intervenção é **proibida**: o texto não vai para minúsculas, não perde acentos, não tem erros corrigidos e o rótulo do número não é padronizado.

### 4.9. O que muda em relação ao modelo `MRE_Notas.ipynb`

| Modelo antigo | Protocolo atual |
|---|---|
| Intervalo fixo de páginas (`range(0, 1240, 30)`) | Todas as páginas, até o fim detectado, e recorte pela data de publicação; na coleta por ano, as páginas indicadas pelo pesquisador, com o início conferido e o fim pela data |
| Sem repetição: uma queda ou *timeout* interrompia a coleta | Repetição em looping a cada 3 s (a nota que não carrega em 2 minutos é buscada de novo na segunda passagem, que abre só as notas que não entraram no banco); bloqueio detectado e não contornado |
| `except` genérico gravava `""` também quando a página falhava | `(não encontrado)` só para item ausente em página lida; falha de carregamento é repetida |
| Data e hora pela posição dos ícones (`[0]`, `[1]`) | Data e hora por padrão (`dd/mm/aaaa`, `19h30`), com alternativa na página da nota |
| Número por troca de duas grafias do rótulo; demais grafias ficavam com o rótulo inteiro | Número pelo primeiro inteiro do rótulo, e rótulo literal guardado |
| Só elementos `<p>` do corpo: listas, intertítulos e texto solto se perdiam | Todo o texto do corpo, com conferência de integralidade nota a nota |
| Nova conexão a cada requisição | Um cliente HTTP com conexão persistente e pausa entre requisições |
| TinyDB (`{"_default": {...}}`), sem metadados | JSON com metadados da coleta, gravação atômica e retomada |
| Impressão de cada campo de cada nota | Também mostra cada nota coletada (comando de 2026-12-10), com a página da listagem, os parágrafos numerados, o aviso do que faltou e das quedas do site, e o resumo de cada página (seção 4.10) |
| Nenhuma conferência de completude | Censo da listagem por ano na primeira passagem, segunda passagem das notas puladas e verificações da seção 7.1 |

### 4.10. Acompanhamento da coleta na tela (comando do pesquisador de 2026-12-10)

Enquanto a coleta roda, a saída das células de coleta (seções 4 e 5 do notebook) mostra o que está sendo coletado, como no `MRE_Notas.ipynb`. As funções ficam numa célula própria (2.7) e só escrevem na tela: o banco não muda.

- **Cabeçalho de cada página da listagem:** a passagem, o número da página e o endereço (`PASSAGEM 1 · ESTAMOS NA PÁGINA 12 DA LISTAGEM (30 notas): …?b_start:int=330`).
- **Cada nota coletada:** página e posição na listagem, título, link, número da nota (com o rótulo literal), data, hora, número de parágrafos e de palavras, anexos, conferência de integralidade, cada parágrafo numerado (`[1] …`), a linha fina, se houver, e a confirmação `→ Incluída no banco`.
- **Itens ausentes:** `(não encontrado)`, com o aviso `⚠` e o motivo (rótulo sem número, nota indisponível, corpo não encontrado na página lida etc.).
- **Quedas do site:** uma linha `⚠` por tentativa repetida, com o tempo já gasto na nota; a nota pulada aparece em destaque (`⚠ NOTA PULADA`), e a lista das puladas é repetida ao fim da passagem.
- **Notas não abertas:** uma linha para cada nota fora do período ou já gravada no banco.
- **Resumo de cada página:** a linha da seção 6.2, item 4, com as notas puladas, as tentativas repetidas e o total gravado no banco.
- **Início e fim do ano** (coleta por ano): a página inicial confirmada e o motivo, com o aviso de recuo, se houver; ao fim da primeira passagem, o resumo dela e a última página com notas do ano, comparada com a indicada pelo pesquisador.
- **Segunda passagem:** o número de notas a buscar e, para cada uma, `Nota k de N · página P da listagem, nota Q: título (data) — link`, seguida do mesmo bloco de nota coletada; ao fim, quantas foram incluídas e quantas ainda faltam.

Parâmetros: `MOSTRAR_COLETA = True` (com `False`, ficam só o resumo por página, as tentativas repetidas e as notas puladas) e `CARACTERES_NA_TELA = None` (parágrafos inteiros na tela; com N, só os N primeiros caracteres de cada parágrafo, sem nenhum efeito sobre o banco). Com os parágrafos inteiros, a saída de uma coleta completa tem a ordem de grandeza do próprio banco (cerca de 10 milhões de caracteres no Lula III). No VS Code, a saída longa é vista com *View as a scrollable element* ou com a opção `notebook.output.scrolling`.

---

## 5. Estrutura do banco de dados

Arquivo `nota_mre(AAAA-AAAA).json`, na subpasta do governo, em **UTF-8**, sem escapar caracteres especiais (`ensure_ascii=False`), com indentação de 2 espaços.

```json
{
  "coleta": {
    "fonte": "Ministério das Relações Exteriores (MRE) — Notas à Imprensa",
    "url_listagem": "https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/notas-a-imprensa",
    "governo": "Lula III",
    "espaco_amostral": "2025",
    "data_inicial": "2025-01-01",
    "data_final": "2025-12-31",
    "skill": "skill_extração",
    "skill_versao": "1.4",
    "notebook": "Notas_MRE_Lula_III_(2025).ipynb",
    "marcador_ausencia": "(não encontrado)",
    "status": "concluída",
    "cobertura": "completa",
    "cobertura_detalhe": "Todo o período foi coberto; as páginas percorridas (13 a 33) trazem notas publicadas de …",
    "inicio": "2026-12-11T10:15:00-03:00",
    "ultima_gravacao": "2026-12-11T10:47:12-03:00",
    "fim": "2026-12-11T10:47:12-03:00",
    "execucoes": 1,
    "condicoes_de_acesso": {
      "verificadas_em": "2026-12-11T10:14:30-03:00",
      "user_agent": "Mozilla/5.0 (compatible; pesquisa academica IC-FAPESP 2026/04597-1; Notas a Imprensa do MRE)",
      "decisao_robots_txt": "Texto da decisão do pesquisador, com data",
      "robots_txt": "Disallow: /mre/*? (abrange a paginação da listagem)",
      "sitemap": "HTTP 403",
      "desafio_anti_robo": "não detectado (a listagem foi lida)",
      "pagina_inicial": "página 13 (b_start:int=360): a página anterior (12) não tem notas de 2025: …"
    },
    "itens_por_pagina": 30,
    "limite_de_paginas": null,
    "paginas_indicadas": {"b_start_inicial": 360, "b_start_final": 930},
    "pagina_inicial": 13,
    "ultima_pagina_lida": 33,
    "paginas_na_listagem": 0,
    "paginas_percorridas": 0,
    "notas_na_listagem": 0,
    "notas_na_listagem_por_ano": {"2026": 0, "2025": 0, "2024": 0},
    "notas_do_periodo_na_listagem": 0,
    "notas_extraidas": 0,
    "nota_mais_recente": "dd/mm/aaaa",
    "nota_mais_antiga": "dd/mm/aaaa",
    "campos_nao_encontrados": {"titulo": 0, "link": 0, "data": 0, "hora": 0, "rotulo_numero": 0, "numero_nota": 0, "paragrafos": 0},
    "notas_com_anexo": 0,
    "notas_com_linha_fina": 0,
    "notas_com_integralidade_conferida": 0,
    "alternativas_usadas": {"titulo": 0, "data": 0, "hora": 0, "rotulo_numero": 0, "corpo_alternativo": 0},
    "tentativas_repetidas": 0,
    "bloqueios": 0,
    "passagens": [
      {"execucao": 1, "passagem": 1, "inicio": "…", "fim": "…", "limite_de_paginas": null,
       "parar_no_inicio_do_periodo": true, "pagina_inicial": 13,
       "inicio_confirmado": "a página anterior (12) não tem notas de 2025: …", "pagina_final": 33,
       "paginas_percorridas": 21, "parada": "início do período alcançado", "paginas_na_listagem": 0,
       "notas_puladas": [], "notas_vistas": 0, "notas_vistas_por_ano": {}, "notas_do_periodo_vistas": 0,
       "notas_do_periodo_vistas_por_ano": {}, "notas_do_periodo_no_banco_por_ano": {}, "notas_novas": 0,
       "data_mais_recente_vista": "dd/mm/aaaa", "data_mais_antiga_vista": "dd/mm/aaaa",
       "ausentes_do_banco": [], "ultima_pagina_com_notas_do_periodo": 32},
      {"execucao": 1, "passagem": 2,
       "tipo": "só as notas que não entraram no banco na primeira passagem; a listagem não é percorrida",
       "inicio": "…", "fim": "…", "notas_a_buscar": 0, "notas_incluidas": 0, "notas_puladas": [],
       "notas_do_periodo_vistas": 0, "notas_do_periodo_vistas_por_ano": {},
       "notas_do_periodo_no_banco_por_ano": {}, "ausentes_do_banco": [],
       "notas_do_banco_nao_vistas": {"dentro_da_janela": 0, "fora_da_janela": 0}}
    ],
    "verificacoes": {"1. Todas as páginas percorridas": true, "2. Completude": true},
    "ocorrencias": [
      {"quando": "2026-12-04T10:30:05-03:00", "tipo": "nota indisponível", "link": "https://…", "pagina": 2, "detalhe": "HTTP 404/410 em 3 tentativas"}
    ]
  },
  "notas": [
    {
      "id": 1,
      "pagina": 13,
      "url_pagina": "https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/notas-a-imprensa?b_start:int=360",
      "posicao": 1,
      "titulo": "Título literal da nota",
      "link": "https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/identificador-da-nota",
      "data": "15/06/2025",
      "hora": "19h30",
      "rotulo_numero": "NOTA À IMPRENSA Nº 199",
      "numero_nota": "199",
      "paragrafos": ["Primeiro parágrafo, integral.", "Segundo parágrafo, integral."],
      "anexos": 0,
      "campos_nao_encontrados": [],
      "coletada_em": "2026-12-11T10:15:09-03:00"
    }
  ]
}
```

*(O exemplo mostra só a forma dos campos; os valores reais vêm do site.)*

**Regras do banco**

- `status`: `"em andamento"`, `"em andamento (verificação com falha)"`, `"interrompida (bloqueio)"`, `"interrompida (estrutura)"`, `"parcial (limite de páginas)"` ou `"concluída"`. Só fica `"parcial (limite de páginas)"` (a primeira passagem parou pelo limite de páginas) ou `"concluída"` (parou no início do período ou no fim da listagem) depois das duas passagens e de todas as verificações da seção 7.1.
- `cobertura`: `"completa"`, `"parcial"` ou `"incompleta"`, e `cobertura_detalhe` explica o caso (seção 4.5).
- `skill_versao`: versão desta skill seguida na última execução da coleta (`VERSAO_SKILL`), atualizada a cada execução.
- `paginas_indicadas`, `pagina_inicial` e `ultima_pagina_lida` (coleta por ano): as páginas indicadas pelo pesquisador (`b_start:int`), a página em que a primeira passagem começou, depois da conferência da seção 4.2, item 8, e a última página da listagem lida.
- `notas_na_listagem_por_ano`: censo, pela data mostrada, de todas as notas das páginas percorridas na primeira passagem da última execução, de todos os anos (de toda a listagem só quando a passagem vai até o fim dela: `PARAR_NO_INICIO_DO_PERIODO = False` e `limite_de_paginas = null`); permite conferir a completude do período e situar o governo no conjunto.
- `passagens`: resumo de cada passagem concluída. A **primeira** (`passagem = 1`) registra a execução, a página inicial e o motivo (`inicio_confirmado`), as páginas percorridas, a última página lida e a última com notas do período, o motivo da parada (`"limite de páginas"`, `"início do período alcançado"` ou `"fim da listagem"`), o censo por ano, as datas extremas vistas, a conferência das notas do período com o banco e as notas puladas por não carregarem em 2 minutos (`notas_puladas`, com chave, link, título, data, hora, rótulo, página, posição, detalhe e, se a nota não tem data, as datas das notas vizinhas; seção 4.6). A **segunda** (`passagem = 2`) registra as notas a buscar, as incluídas, as que de novo não carregaram e a conferência final das notas do período com o banco, por ano (`ausentes_do_banco`, `notas_do_banco_nao_vistas`). As verificações da seção 7.1 são feitas a partir delas.
- `alternativas_usadas`: quantas vezes um campo veio da página da nota, e não da listagem (seção 4.3), e quantas vezes o corpo veio do seletor alternativo.
- `verificacoes`: resultado de cada verificação da seção 7.1 na última execução.
- `ocorrencias`: só os eventos que afetam o conteúdo (nota sem parágrafos e o motivo, nota incluída por posição, nota que saiu da listagem, nota com linha fina e o seu texto, interrupção). As tentativas repetidas e os bloqueios são apenas somados.
- Os contadores do bloco `coleta` devem corresponder exatamente ao conteúdo de `notas`.
- **Um único banco por governo** (ou por ano, na coleta por ano). Não se criam `_v2`, `_v3`. Se o banco existir, o agente não o substitui por conta própria.

---

## 6. O notebook do governo

### 6.1. Nome e princípio

Um notebook por governo, na subpasta do governo, com o nome da seção 2.1 (`Notas_MRE_<Governo>_(<AAAA>-<AAAA>).ipynb`), ou um por ano, quando o pesquisador divide a coleta por ano (`Notas_MRE_<Governo>_(<AAAA>).ipynb`). **O código é o mesmo em todos os notebooks**; muda apenas a configuração: nos quatro notebooks do Lula III por ano, só `ANO`, `B_START_INICIAL`, `B_START_FINAL` e o texto de `DECISAO_ROBOTS_TXT` (célula 1.1), além dos textos que citam o ano. Em português, com textos em linguagem acadêmica, objetivos e claros. Os notebooks do Lula III por ano (2026-12-11) são o modelo dos próximos; o notebook `Notas_MRE_Lula_III_(2023-2026).ipynb` fica em `Outros/`, sem alteração, como registro da coleta do governo inteiro. Os notebooks do Bolsonaro por ano (2021 e 2022, criados em 2026-12-14) seguem esse modelo: além do que muda nos do Lula III, mudam `GOVERNO` e a data em que o pesquisador indicou as páginas (nos textos e na mensagem da seção 4 que compara a última página com notas do ano com a indicada). Os notebooks do Bolsonaro de 2019 e 2020 (2026-12-14) não coletam: conferem o banco gerado do CSV do pesquisador e fazem a análise prévia, com as adaptações registradas na seção 2.1 (observações) e na seção 2.3.

### 6.2. Estrutura obrigatória

0. **Apresentação** (Markdown): título, projeto e processo FAPESP, governo e espaço amostral, fonte, vínculo com esta skill, e um resumo do método em tabela (coleta, campos, marcador de ausência, repetição em looping, conferências, análise prévia).
1. **Configuração**, em duas células comentadas; nenhum parâmetro fica espalhado pelo código:
   - **1.1 Parâmetros da coleta:** `GOVERNO`, `ANO_INICIAL`, `ANO_FINAL`, `DATA_INICIAL`, `DATA_FINAL`, `ARQUIVO_JSON = f"nota_mre({ANO_INICIAL}-{ANO_FINAL}).json"` (na coleta por ano: `ANO`, `ARQUIVO_JSON = f"nota_mre({ANO}).json"`, `NOTEBOOK`, `B_START_INICIAL` e `B_START_FINAL`), `VERSAO_SKILL` (versão desta skill seguida pelo notebook), `URL_LISTAGEM`, `ITENS_POR_PAGINA = 30`, `LIMITE_PAGINAS = None` (ou N, por comando), `PARAR_NO_INICIO_DO_PERIODO = True`, `NAO_ENCONTRADO = "(não encontrado)"`, `MODO_COLETA = "retomar"`, `DECISAO_ROBOTS_TXT`, `USER_AGENT`, `PAUSA_ENTRE_REQUISICOES = 2.0`, `TIMEOUT_CONEXAO = 20`, `TIMEOUT_LEITURA = 60`, `ESPERA_REPETICAO = 3`, `LIMITE_POR_NOTA = 120`, `LIMITE_BLOQUEIOS_SEGUIDOS = 5`, `TENTATIVAS_INDISPONIVEL = 3`, `TENTATIVAS_ESTRUTURA = 3`, `MARCAS_DESAFIO`, `MOSTRAR_COLETA = True`, `CARACTERES_NA_TELA = None`, `SELETORES` (dicionário da seção 3.2).
   - **1.2 Parâmetros e dicionários da análise prévia:** `TOP_N = 15`, `TOP_PALAVRAS = 20`, `TAMANHO_AMOSTRA = 5`, `SEMENTE_AMOSTRA = 42`, `SALVAR_FIGURAS = False`, `PASTA_FIGURAS`, e os dicionários `PAISES` (com região e categoria), `BRASIL`, `EXPRESSOES_MASCARADAS`, `NOMES_NAO_CONTADOS`, `BLOCOS` (com tipo), `TERMOS_DE_INTERESSE`, `STOPWORDS_TITULOS` e `PALAVRAS_DE_DATA`.
2. **Ambiente e funções:** restrição de pasta (o notebook só roda de dentro da subpasta do governo), bibliotecas (`httpx`, `beautifulsoup4` com `lxml`, `pandas`, `numpy`, `matplotlib`), estilo das figuras, função de acesso com repetição, conferência do robots.txt, leitura da listagem, leitura da nota, extração e conferência dos parágrafos, gravação atômica, conferência da página inicial (coleta por ano), primeira passagem pela listagem, segunda passagem (só as notas que não entraram no banco), verificações da seção 7.1 e acompanhamento da coleta na tela (célula 2.7, seção 4.10). Funções curtas, comentadas, idênticas em todos os notebooks.
3. **Condições de acesso e estrutura do site:** conferência do robots.txt com curingas (seção 3.3), checagem de `DECISAO_ROBOTS_TXT`, leitura da primeira página da listagem e da primeira nota (na coleta por ano, conferência da página inicial do ano, seção 4.2, item 8, e leitura dessa página e da primeira nota do ano que está nela), com os campos extraídos exibidos lado a lado com o trecho do HTML. Se algo falhar, **a coleta não começa**.
4. **Coleta:** primeira passagem pelas páginas da seção 4.2, com o acompanhamento nota a nota da seção 4.10, uma linha de resumo por página (`Passagem 1 · página 12 · 30 notas de 03/05/2026 a 17/04/2026 · 30 no período · 30 novas · 0 com campo ausente · 0 tentativas repetidas até aqui · banco gravado com 360 notas`) e gravação ao fim de cada página; na coleta por ano, ao fim, a última página com notas do ano comparada com a indicada pelo pesquisador.
5. **Segunda passagem e conferência da coleta:** a segunda passagem, que abre só as notas que não entraram no banco (seção 4.2, item 5); as verificações da seção 7.1, feitas sobre o banco **relido do disco** e exibidas em tabela, e uma **amostra aleatória de 5 notas** (semente fixa) com título, data, número, primeiro e último parágrafo e link, para conferência manual do pesquisador no site.
6. **Análise prévia do banco** (seção 6.3), feita **exclusivamente a partir do arquivo JSON gravado**: a primeira célula da seção relê o arquivo do disco e mostra o nome, o tamanho, o SHA-256, o status e a cobertura do banco analisado. Nenhuma célula da análise usa variáveis da coleta, o site ou outra fonte; com `MODO_COLETA = "não coletar"`, o notebook refaz a análise sem acessar o site e sem alterar o banco.
7. **Síntese:** tabela final com os números principais do banco e da análise prévia.

### 6.3. Análise prévia do banco (obrigatória)

Regras gerais:

- **Fonte única: o banco `.json` gravado.** A análise prévia, neste e em todos os notebooks desta pasta, parte só do arquivo do banco (`nota_mre(AAAA-AAAA).json` ou, na coleta por ano, `nota_mre(AAAA).json`) relido do disco (comando do pesquisador de 2026-12-04). Cada número da análise corresponde, portanto, ao arquivo identificado pelo SHA-256 exibido no início da seção.
- O marcador `(não encontrado)` vira valor ausente na análise, e cada tabela informa quantas notas ficaram fora por ausência do campo que ela usa.
- A unidade de contagem é a **nota**. "Notas que citam X" conta cada nota uma vez, por mais que o nome se repita nela. Toda porcentagem diz qual é o denominador.
- **Só os meses e os dias cobertos por inteiro** (janela da seção 4.5) entram em médias mensais, rankings de meses, distribuição por mês do ano e porcentagem de dias com nota. Os meses cortados pela janela aparecem destacados nas figuras. **Anos incompletos** são identificados nas tabelas.
- Rankings com `TOP_N` incluem **todos os empatados** com o último colocado.
- Uma tabela ou figura que dependa de mais de um ano (comparação por ano, mês do ano, mapa de calor) só é exibida quando o banco cobre mais de um ano; caso contrário, o notebook diz por que ela não aparece.
- Depois de cada tabela ou figura, dois textos curtos: **Como foi construído** (dados, filtros, critério de contagem, parâmetros) e **O que mostra** (descrição objetiva, sem interpretação além do que os números sustentam).

Conteúdo mínimo:

**A. Visão geral e qualidade do banco**
1. Total de notas extraídas; primeira e última data; cobertura; notas da listagem do período × notas do banco.
2. Campos `(não encontrado)` por campo, em número e porcentagem; lista das notas afetadas.
3. Duplicatas por link (deve ser zero) e por par (ano, número).
4. Numeração por ano: menor e maior número, notas numeradas, números que faltam **entre o menor e o maior número observados no ano** e números repetidos. Os números que faltam **não** são preenchidos: são descritos, porque podem corresponder a notas sem número no site, a notas retiradas ou a falhas de numeração do próprio MRE.
5. Notas sem número e notas conjuntas (título ou rótulo com *Nota Conjunta*, *Comunicado Conjunto* ou *Declaração Conjunta*), em número e porcentagem.
6. Notas que remetem a anexos e notas com linha fina (seção 4.4).

**B. Volume no tempo**
1. Notas por ano: total, porcentagem do total, meses cobertos e média mensal.
2. Série mensal (ano-mês), com a média dos meses cobertos por inteiro como referência.
3. Os 10 meses com mais notas e os 10 com menos (entre os meses cobertos por inteiro).
4. Distribuição por mês do ano (janeiro a dezembro, somando os anos), em total e em média por ano.
5. Dia da semana e faixa de horário de publicação.
6. Dias com mais notas e porcentagem dos dias do período com pelo menos uma nota.

**C. Extensão das notas**
1. Parágrafos e palavras por nota: média, mediana, mínimo, máximo e distribuição.
2. Média de palavras por ano.
3. As 5 notas mais longas e as 5 mais curtas (título, data, link).

**D. Países citados nos títulos**
1. Ranking dos países mais citados (`TOP_N`), em número de notas e em porcentagem do total.
2. Derivados: notas que citam pelo menos um país estrangeiro; média de países por título; notas que citam dois ou mais países; os pares de países que mais aparecem juntos no mesmo título.
3. Países mais citados por ano (tabela e mapa de calor dos `TOP_N`).
4. Agregação por região (América do Sul; América Central, México e Caribe; América do Norte; Europa; África; Oriente Médio; Ásia; Oceania), no total e por ano. As regiões seguem as **regiões M49 da Divisão de Estatística da ONU**, com esses nomes: "Oriente Médio" é a Ásia Ocidental da M49 (inclui Turquia, Chipre, Armênia, Azerbaijão e Geórgia); "Ásia" reúne Ásia Central, Meridional e Oriental e Sudeste Asiático (inclui o Irã); o Egito fica em África.
5. **Brasil** é contado à parte e não entra no ranking dos países estrangeiros, por ser o emissor. Territórios, nomes ambíguos e nomes não contados aparecem em tabela própria.

**E. Blocos, foros e organismos citados nos títulos**
1. Ranking (`TOP_N`), em número e porcentagem de notas, com o tipo de cada um (bloco regional ou econômico; foro de concertação, como G20 e BRICS; organização internacional, como ONU, OMC e OMS).
2. Derivados: notas que citam pelo menos um bloco ou organismo; ranking por ano; tipos por ano; blocos que mais aparecem com cada um dos 5 países mais citados.

**F. Títulos × corpo das notas**
1. Para os `TOP_N` países e blocos, porcentagem de notas que os citam no título e no corpo, lado a lado.

**G. Termos de interesse da pesquisa**
1. Notas que citam **China** e **inteligência artificial** (incluindo a sigla *IA*), no título e no corpo, por ano, e notas que citam as duas no corpo. Lista dos títulos das notas com China no título.

**H. Palavras mais frequentes nos títulos**
1. As 20 palavras mais frequentes nos títulos, sem lematização e sem as palavras gramaticais (lista editável `STOPWORDS_TITULOS`).

**Dicionários de países e de blocos.** Ficam na célula de configuração da análise (1.2), **visíveis e editáveis** pelo pesquisador:

- `PAISES`: nome canônico → (região, categoria, variantes), com a grafia usada pelo MRE (*Irã*, *Catar*, *Quênia*, *Singapura*, *Azerbaijão*) e as formas longas e siglas usuais (*Estados Unidos*, *Estados Unidos da América*, *EUA*; *China*, *República Popular da China*; *Rússia*, *Federação da Rússia*). Cobre os 192 Estados-membros da ONU além do Brasil (o notebook confere que, com o Brasil, são 193), os 2 observadores (*Palestina*; *Santa Sé*), territórios (*Taiwan*, *Hong Kong*, *Kosovo*, *Ilhas Malvinas*, entre outros) e os nomes ambíguos (*Coreia*, *Congo* sem especificação), cada grupo em categoria própria.
- `BLOCOS`: nome canônico → (tipo, variantes) (*BRICS*; *Mercosul*, *MERCOSUL*; *União Europeia*, *UE*; *G20*, *G-20*; *ONU*, *Nações Unidas*; *OEA*; *CELAC*; *CPLP*; *OMC*; *OMS*; *COP* seguida de número; entre outros).
- `BRASIL`, `EXPRESSOES_MASCARADAS` (expressões que contêm nome de país sem se referir a ele, como *Golfo da Guiné* e *Bacia do Congo*, retiradas antes da busca) e `NOMES_NAO_CONTADOS` (nomes isolados que também são prenomes, como *Maurício*: contam só as formas inequívocas, *Ilhas Maurício* e *República de Maurício*, e os casos isolados são listados).

**Regras de busca.** Palavra inteira, e o hífen separa palavras (*Brasil-China* cita a China). Nos países, a variante mais longa é buscada primeiro e o trecho encontrado é retirado antes das mais curtas (assim, *Guiné-Bissau* não conta também como *Guiné*, *Sudão do Sul* como *Sudão*, *República Dominicana* como *Dominica*, *Coreia do Sul* como *Coreia*). **Nomes próprios** exigem a inicial maiúscula e não distinguem caixa no restante: assim, *argentina* (gentílico) não conta como *Argentina* (país), nem *peru* (ave) como *Peru*. **Siglas** (*UE*, *EUA*, *IA*, *OEA*) têm caixa exata; **termos comuns** (*inteligência artificial*) não distinguem caixa. Blocos e organismos são buscados separadamente: *Conselho de Segurança das Nações Unidas* conta para o Conselho de Segurança e para a ONU. Nomes ambíguos ficam fora do ranking e são listados para o pesquisador decidir. **Gentílicos** (*chinês*, *argentino*) e **capitais** (*Pequim*, *Washington*) **não** são contados por padrão, porque mudariam a medida; incluí-los é decisão do pesquisador.

### 6.4. Figuras

- Padrão acadêmico: **título** que diga do que se trata e **subtítulo** que explique o que é medido e o critério; sem nota de base ou de método dentro da imagem (isso vai para o subtítulo ou para o texto); fontes de pelo menos 9 pt; largura de impressão (cerca de 25 cm); paleta segura para daltonismo, sem rosa; em gráficos de pontos, só círculos; eixos com rótulos e unidades.
- Quando valores extremos tornam uma figura ilegível (por exemplo, uma declaração de cúpula com milhares de palavras no histograma de extensão), a figura mostra os casos até o percentil 95 e diz no subtítulo quantos ficaram fora e entre que valores; as estatísticas e as tabelas usam todos os casos.
- Nas tabelas, o texto é sempre exibido como texto (HTML escapado), inclusive os trechos de HTML da verificação da estrutura.
- Por padrão, as figuras **só são exibidas** no notebook (`SALVAR_FIGURAS = False`). Gravação só por comando do pesquisador, em `resultados/<Governo>_(<AAAA>-<AAAA>)/` (na coleta por ano, `resultados/<Governo>_(<AAAA>)/`), na raiz de `Notas à Imprensa/`, em PNG (300 dpi) e PDF, sem sobrescrever resultados anteriores.

### 6.5. Execução

- O agente cria o notebook e o **executa por inteiro**: coleta, conferência e análise prévia. A coleta pode levar horas; ela roda em segundo plano, e o agente acompanha o registro e dá ao pesquisador atualizações curtas do andamento. **Exceção por comando:** quando o pesquisador decide executar ele mesmo a coleta (Lula III, 2026-12-10 e 2026-12-11), o agente não acessa o site e entrega o notebook sem saídas, testado contra o site simulado (Anexo A).
- O notebook é entregue **executado, com as saídas** (salvo a exceção acima). A saída da coleta mostra cada nota coletada (seção 4.10); se o arquivo ficar pesado, `CARACTERES_NA_TELA` encurta o texto na tela, sem mudar o banco.
- **Uma execução por vez** (seção 4.7) e, na coleta por ano, **um notebook de coleta por vez** (seção 4.2, item 8): o agente avisa o pesquisador quando vai executar a coleta, e o notebook não deve ser executado ao mesmo tempo em outro editor. Depois que o agente grava o notebook executado, o pesquisador o recarrega do disco antes de salvar qualquer coisa no editor, para não gravar por cima a versão antiga.
- Mudanças pedidas depois em tabelas ou figuras viram **seções novas** acrescentadas ao notebook (ou logo abaixo da figura, se o pesquisador pedir assim), sem alterar as existentes.

---

## 7. Verificação e entrega

### 7.1. Verificação obrigatória antes da entrega

1. **Todas as páginas percorridas:** na primeira passagem, da página inicial (a primeira da listagem ou, na coleta por ano, a página inicial conferida; seção 4.2, item 8) até a primeira página inteira de notas anteriores ao período (ou até a página vazia que marca o fim da listagem, ou até `LIMITE_PAGINAS`, quando houver recorte por comando), sem nenhuma pulada.
2. **Completude:** toda nota do período encontrada na listagem na primeira passagem está no banco, inclusive as puladas por não carregarem em 2 minutos (a nota pulada na primeira passagem e incluída na segunda não falta); por ano, o número de notas da listagem é igual ao do banco. Se faltar nota pulada, o notebook é executado de novo com `MODO_COLETA = "retomar"`, que busca só as notas que faltam.
3. **Integralidade:** a conferência da seção 4.4 passou em 100% das notas com corpo.
4. **Ausências legítimas:** nenhum `(não encontrado)` decorre de falha de carregamento; as ausências por campo batem com `coleta.campos_nao_encontrados`; nenhum campo de texto vazio (`""`).
5. **Unicidade:** nenhum link repetido; pares (ano, número) repetidos listados, sem apagar nada.
6. **Período:** todas as datas presentes estão entre a data inicial e a data final.
7. **Amostra conferida:** as 5 notas sorteadas estão exibidas com o link, para conferência manual.
8. **Consistência:** os contadores do bloco `coleta` batem com o conteúdo de `notas`.
9. **Validade técnica:** o JSON abre sem erro, em UTF-8, e o notebook roda do início ao fim sem erro.

Se uma verificação falhar, o agente corrige antes de entregar. Se não conseguir, **informa a falha** em vez de entregar um resultado incorreto, e o banco fica com o `status` correspondente.

### 7.2. Entregáveis e mensagem final (sem relatório)

São gravados **apenas** o banco (`nota_mre(AAAA-AAAA).json` ou, na coleta por ano, `nota_mre(AAAA).json`) e o notebook correspondente. Não há relatório em Markdown, CSV ou qualquer outro formato. **Exceção por comando (2026-12-14):** para 2019 e 2020 do governo Bolsonaro, o pesquisador pediu também o relatório `relatorio_alteracoes.md` e o script `gerar_json.py` (seção 2.3). No lugar dele, o agente escreve na conversa uma mensagem **curta**, com:

- os arquivos gravados, o período, a cobertura e os totais (páginas percorridas, notas na listagem, notas do período, notas extraídas);
- as ausências por campo e as ocorrências (notas indisponíveis, incluídas por posição, que saíram da listagem);
- as tentativas repetidas e os bloqueios, se houve;
- os números centrais da análise prévia (ano e meses com mais notas, países e blocos mais citados);
- o que depende da decisão do pesquisador: seletores que mudaram, linhas finas, nomes ambíguos, cobertura incompleta, condições de acesso.

---

## 8. Regras de qualidade e rigor acadêmico

1. **Primazia do pesquisador:** os comandos dele são a decisão final e são obedecidos em última instância.
2. **Todas as páginas, todas as notas:** a listagem é percorrida por inteiro, e toda nota do período é aberta e extraída.
3. **Integralidade e literalidade:** o conteúdo de cada nota é integral e idêntico ao do site, com apenas as normalizações da seção 4.8.
4. **Ausência não é falha:** `(não encontrado)` registra só o que de fato não existe na nota; falha de carregamento é repetida a cada 3 s, em looping, até a página ser lida, e a nota que não carrega em 2 minutos é buscada de novo na segunda passagem, que abre só as notas que não entraram no banco, sem nada gravado no lugar dela.
5. **Sem inferência:** nenhum número, data ou título é deduzido, estimado ou completado.
6. **Fonte única:** só o site do MRE. Nada vem de outras fontes sem comando do pesquisador.
7. **Acesso responsável:** uma requisição por vez (na coleta por ano, um notebook de coleta por vez), com pausa e identificação honesta; bloqueios nunca são contornados; o robots.txt é informado ao pesquisador, que decide.
8. **Neutralidade:** nenhuma nota é incluída ou excluída por tema ou relevância presumida; o critério é só a data de publicação.
9. **Um banco por governo** (ou por ano, por comando): substituição, reextração ou atualização só por comando do pesquisador.
10. **Transparência:** toda escolha fica no código e no texto do notebook, e toda limitação é informada.
11. **Preservação do material existente:** o modelo antigo e o seu banco, em `notebooks/MRE/`, não são alterados.

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** esta pesquisa é financiada pela FAPESP e segue o *Código de Boas Práticas Científicas* da instituição. Uma coleta incompleta, com notas faltando, parágrafos perdidos, ausências mal registradas ou dados de outras fontes, compromete todas as etapas seguintes e a validade dos resultados publicados. O padrão exigido é o máximo, e **a decisão final é sempre do pesquisador**.

---

## Anexo A — Código de referência

Testado em 2026-12-04 com HTML sintético e com um servidor simulado (quedas seguidas, HTTP 503 com `Retry-After`, HTTP 404, desafio anti-robô e página fora do padrão). No mesmo dia, o notebook do Lula III foi executado por inteiro contra um site simulado com a estrutura da seção 3.2, em seis cenários: coleta com limite de páginas; nota nova publicada entre as passagens; listagem percorrida até o fim; bloqueio no início e no meio da coleta; retomada do mesmo banco depois da interrupção; e `MODO_COLETA = "não coletar"` (nenhuma requisição ao site e banco intacto). Em 2026-12-10, depois das alterações da versão 1.3, o notebook foi executado de novo contra o site simulado, com **relógio virtual** (as esperas contam o tempo sem demorar): notas que caem por mais de 1 minuto na primeira passagem e são coletadas na segunda (inclusive uma nota sem data na listagem e uma em que o site não responde e a tentativa dura o *timeout* inteiro); nota que nunca carrega (verificação 2 com falha, notebook parado na seção 5.2 e nova execução com `"retomar"` que busca só a nota que faltava e conclui o banco); página da listagem fora do ar por mais de 1 minuto (não é pulada); e os cenários anteriores, com os mesmos resultados. O banco real de 2026-12-04 (2.209 notas) passou nas 9 verificações com o código novo, sem acesso ao site. Em 2026-12-11, depois das alterações da versão 1.4, os quatro notebooks por ano foram executados contra um site simulado montado com o banco real de 2026-12-04 (texto real das 2.209 notas, mais 40 notas sintéticas de 2022), com relógio virtual. Coleta normal: 2026, 375 notas (páginas 1 a 14; cobertura parcial, por ser o ano em curso); 2025, 575 (páginas 13 a 33); 2024, 632 (32 a 54); 2023, 627 (53 a 75); ao todo, 2.209, com as 9 verificações OK em cada ano. Cenários de falha: notas que não carregam em 2 minutos na primeira passagem e são incluídas na segunda (com a conexão derrubada, com o site sem resposta, sem data na listagem e sem data nem na página, esta incluída pela posição), mais uma nota com HTTP 404; nota que nunca carrega (verificação 2 com falha, notebook parado na seção 5.2 e nova execução com `"retomar"`, que abre só a nota que faltava e conclui o banco); notas retiradas do alto da listagem (a página inicial recua uma página) e notas novas no alto (o fim do ano passa para a página seguinte, com aviso); nota publicada durante a coleta; limite de 2 páginas; bloqueio na conferência do início e no meio da coleta; trava ocupada por outra execução; banco alterado por outra execução; página da listagem fora do ar por mais de 2 minutos (não é pulada); e `MODO_COLETA = "não coletar"` (nenhuma requisição ao site). Em 2026-12-14, os notebooks do Bolsonaro (2021 e 2022) foram executados contra um site simulado com as 2.209 notas reais de 2023 a 2026, notas de dezembro de 2026 no alto e notas sintéticas de 2022 (185), 2021 (185) e 2020 (120), dispostas como nas páginas indicadas pelo pesquisador, com uma inversão de datas entre 2022 e 2021 na mesma página, notas sem rótulo, uma nota conjunta sem número, uma linha fina, um link para PDF e um link para fora do site do MRE. Coleta normal: 185 notas em cada ano (2022, páginas 75 a 82; 2021, páginas 81 a 88), cobertura completa, 9 verificações OK. Cenários: recuo da página inicial (2022 para a página 74; 2021 para a 80), notas puladas e incluídas na segunda passagem (inclusive sem data, incluída pela posição, e HTTP 404), nota que nunca carrega e retomada, listagem deslocada (aviso de fim na página 88), nota publicada durante a coleta, limite de 2 páginas, bloqueio no início e no meio, trava ocupada, banco alterado por outra execução, página da listagem fora do ar por mais de 2 minutos e `"não coletar"` (sem requisições; também executado num kernel Jupyter, sem erros). O notebook usa este código, ajustando apenas o que a verificação da estrutura exigir.

### A.1. Acesso com repetição em looping

```python
import re, time, unicodedata
from copy import copy
import httpx
from bs4 import BeautifulSoup, NavigableString
from bs4.element import PreformattedString

MARCAS_DESAFIO = ("TSPD", "bobcmn")  # marcas da página de desafio vista em 2026-12-04


class BloqueioDeAcesso(Exception):
    """HTTP 403 ou desafio anti-robô persistente. A coleta para; nunca se contorna (skill, seção 3.3)."""


class EstruturaInesperada(Exception):
    """A página carregou, mas sem a estrutura esperada: o site mudou (skill, seção 3.2)."""


class FalhaDeIntegralidade(Exception):
    """O texto extraído de uma nota não confere com o corpo da página (skill, seção 4.4)."""


class NotaNaoCarregada(Exception):
    """A página de uma nota não carregou em LIMITE_POR_NOTA segundos (comando do pesquisador de 10/12/2026).
    A nota é pulada nesta passagem, sem nada gravado no lugar dela, e buscada de novo na passagem seguinte."""


REGISTRO_ACESSO = {"requisicoes": 0, "tentativas_repetidas": 0, "bloqueios": 0}
AVISO = "⚠"   # marca, na tela, as quedas do site, as notas puladas e os itens ausentes


def criar_cliente():
    """Um único cliente HTTP, com conexão persistente, timeouts explícitos e identificação honesta."""
    return httpx.Client(
        headers={"User-Agent": USER_AGENT, "Accept-Language": "pt-BR,pt;q=0.9"},
        timeout=httpx.Timeout(TIMEOUT_LEITURA, connect=TIMEOUT_CONEXAO),
        follow_redirects=True,
    )


def obter_html(cliente, url, pagina_valida, dormir=time.sleep, limite=None):
    """Devolve o HTML somente quando a página foi de fato lida (pagina_valida(html) é True).
    Timeout, queda de conexão, HTTP 429 e 5xx: nova tentativa a cada ESPERA_REPETICAO segundos, em looping.
      Sem `limite` (páginas da listagem), até a página carregar. Com `limite` (páginas das notas), nenhuma
      tentativa começa depois de `limite` segundos da primeira; esgotado o tempo, levanta NotaNaoCarregada.
    HTTP 404/410: devolve None depois de TENTATIVAS_INDISPONIVEL tentativas.
    HTTP 403 ou desafio anti-robô: depois de LIMITE_BLOQUEIOS_SEGUIDOS, interrompe (nunca contorna).
    Página fora do padrão: depois de TENTATIVAS_ESTRUTURA, interrompe."""
    tentativa = indisponivel = bloqueios = fora_do_padrao = 0
    inicio = time.monotonic()
    while True:
        tentativa += 1
        REGISTRO_ACESSO["requisicoes"] += 1
        espera_servidor = None
        opcoes = {}
        if limite is not None:   # nenhuma tentativa vai muito além do limite da nota
            restante = max(limite - (time.monotonic() - inicio), 1.0)
            opcoes["timeout"] = httpx.Timeout(min(TIMEOUT_LEITURA, restante), connect=min(TIMEOUT_CONEXAO, restante))
        try:
            resposta = cliente.get(url, **opcoes)
        except (httpx.TimeoutException, httpx.TransportError) as erro:
            motivo = f"o site não respondeu ({type(erro).__name__})"
        else:
            codigo = resposta.status_code
            if codigo == 200:
                html = BeautifulSoup(resposta.text, "lxml")
                if pagina_valida(html):
                    dormir(PAUSA_ENTRE_REQUISICOES)
                    return html
                if any(marca in resposta.text for marca in MARCAS_DESAFIO):
                    codigo = 403
                else:
                    fora_do_padrao += 1
                    if fora_do_padrao >= TENTATIVAS_ESTRUTURA:
                        raise EstruturaInesperada(url)
                    motivo = "página fora do padrão esperado"
            if codigo in (404, 410):
                indisponivel += 1
                if indisponivel >= TENTATIVAS_INDISPONIVEL:
                    return None
                motivo = f"HTTP {codigo} (página não encontrada)"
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
            print(f"  {AVISO} [tentativa {tentativa}] {motivo} em {url} — {int(decorrido)} s nesta nota: "
                  f"limite de {limite} s atingido, a nota será pulada")
            dormir(espera)   # a mesma pausa depois da falha, antes de pedir a próxima nota
            raise NotaNaoCarregada(f"{tentativa} tentativa(s), a cada {espera} s; última falha: {motivo}")
        REGISTRO_ACESSO["tentativas_repetidas"] += 1
        print(f"  {AVISO} [tentativa {tentativa}] {motivo} em {url} — nova tentativa em {espera} s"
              + (f" ({int(decorrido)} s nesta nota; limite de {limite} s)" if limite is not None else ""))
        dormir(espera)
```

### A.2. Parágrafos integrais e conferência

```python
BLOCOS_HTML = {"address", "article", "aside", "blockquote", "caption", "dd", "div", "dl", "dt",
               "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header",
               "hr", "li", "ol", "p", "pre", "section", "table", "tbody", "td", "tfoot", "th",
               "thead", "tr", "ul"}   # tags de bloco (não confundir com o dicionário BLOCOS da análise)
DESCARTADOS = {"script", "style", "noscript", "template"}
LARGURA_ZERO = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"))


def normalizar(texto):
    """Só as normalizações da seção 4.8 da skill."""
    texto = unicodedata.normalize("NFC", texto).translate(LARGURA_ZERO).replace("\xa0", " ")
    linhas = (re.sub(r"[ \t\r\f\v]+", " ", linha).strip() for linha in texto.split("\n"))
    return "\n".join(linha for linha in linhas if linha)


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

### A.3. Página inicial do ano (coleta por ano)

Usa as funções de leitura da listagem do notebook (`url_da_pagina`, `listagem_valida`, `ler_item_da_listagem`, `data_de`) e `PAGINA_INDICADA_INICIAL = B_START_INICIAL // ITENS_POR_PAGINA + 1`.

```python
def confirmar_pagina_inicial(cliente):
    """Página em que a primeira passagem começa (comando do pesquisador de 11/12/2026): a indicada em
    B_START_INICIAL, desde que nenhuma nota do ano fique antes dela. A listagem vai da nota mais recente para a mais
    antiga, mas com pequenas inversões (em 04/12/2026, de até 4 dias entre notas próximas); por isso, a página
    anterior à inicial é lida e não pode ter nota do ano: todas as suas notas datadas têm de ser posteriores a
    DATA_FINAL. Se alguma não for (por exemplo, porque notas retiradas do site fizeram as demais subirem), a
    passagem recua uma página, e a conferência se repete. A primeira página da listagem não tem página anterior.
    Devolve (número da página inicial, explicação)."""
    pagina = PAGINA_INDICADA_INICIAL
    while pagina > 1:
        anterior = pagina - 1
        html = obter_html(cliente, url_da_pagina(anterior), listagem_valida)
        artigos = html.select_one(SELETORES["listagem"]).select(SELETORES["nota_na_listagem"])
        datas = [d for d in (data_de(ler_item_da_listagem(a)["data"]) for a in artigos) if d]
        if datas and min(datas) > D_FIM:
            return pagina, (f"a página anterior ({anterior}) não tem notas de {ANO}: as suas notas datadas vão de "
                            f"{max(datas):%d/%m/%Y} a {min(datas):%d/%m/%Y}, depois de {D_FIM:%d/%m/%Y}")
        situacao = (f"tem nota de {min(datas):%d/%m/%Y}, que não é posterior a {D_FIM:%d/%m/%Y}" if datas
                    else "não tem notas datadas")
        print(f"{AVISO} A página {anterior}, anterior à página inicial {pagina}, {situacao}: notas de {ANO} podem "
              f"estar nela. A passagem recua uma página, e a conferência se repete.")
        pagina = anterior
    return 1, "primeira página da listagem, onde estão as notas mais recentes"
```
