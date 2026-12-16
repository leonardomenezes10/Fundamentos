---
name: skill_análise
description: Etapa 02 (final) do trabalho com as notas do Ministério das Relações Exteriores da China (MFA) sobre o Brasil (IC FAPESP 2026). Sucede a skill_extração.md e fundamenta três notebooks Jupyter, o do governo Bolsonaro, o do governo Lula III e o comparativo, que partem só dos bancos nota_mfa(AAAA-AAAA).json. Orienta a construção, sempre por comando do pesquisador, de visualizações e gráficos que ajudem a interpretar o conteúdo qualitativo das notas. A análise é feita em inglês, sem tradução. Define recorte, pré-processamento, medidas, critérios para afirmar uma diferença entre governos, cores, texto que acompanha cada figura e o modo de apontar inconsistências e falhas de método.
etapa: 02
versao: 1.1
data: 2026-12-15
---

# Skill de Análise — Notas do MFA da China sobre o Brasil (Etapa 02, final)

> **Aplicação obrigatória.** Toda análise das notas do MFA feita na pasta `notebooks/A_IC FAPESP 2026/Ministry of Foreign Affairs of China/` segue esta skill: a de um governo e a comparação entre os dois. Antes de criar, alterar ou executar um notebook de análise, o agente lê esta skill e a cumpre por inteiro. A coleta das notas é regida pela [`skill_extração.md`](skill_extração.md).

> ⚠️ **A DECISÃO DO PESQUISADOR É A PRIORIDADE.** Os comandos dele prevalecem sobre qualquer regra desta skill, e o trabalho existe para ajudá-lo a chegar ao seu objetivo. O agente executa, aponta os riscos e não substitui a decisão dele pela sua (seção 1.5).

> ⚠️ **NENHUMA VISUALIZAÇÃO É CONSTRUÍDA SEM COMANDO.** Os três notebooks foram entregues prontos, só com textos e células que preparam o ambiente. Cada gráfico nasce de um comando do pesquisador (seções 4.1 e 4.6), e nada vai para a pasta `resultados/` sem ordem expressa (seção 4.5).

> ⚠️ **ESTE É UM TRABALHO ACADÊMICO, E O ERRO NÃO É ACEITÁVEL.** Toda decisão serve para tornar a análise mais precisa, sem comprometer a fidelidade, a originalidade e a integralidade do conteúdo extraído. Não há distorção, aproximação indevida nem inconsistência silenciosa: o que estiver errado, frágil ou duvidoso é corrigido ou apontado (seção 3.7).

> ⚠️ **A ANÁLISE É FEITA EM INGLÊS.** As notas foram extraídas em inglês. Buscas, contagens, categorias, nomes exibidos e citações ficam em inglês, como o MFA publicou, sem tradução. A construção das células e os títulos, subtítulos e eixos dos gráficos ficam em português (seção 1.6).

---

## 1. Contexto

### 1.1. A pesquisa e o corpus

Esta skill integra o projeto de Iniciação Científica *"As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência Artificial"* (FAPESP, Processo nº 2026/04597-1). As notas do MFA mostram como a chancelaria chinesa apresenta, ao público externo, a relação com o Brasil, os encontros entre autoridades, a atuação em foros como o BRICS e o G20 e a cooperação em inteligência artificial.

**O que o corpus é**

- As notas em inglês que o MFA classificou na página do Brasil do seu site, reunidas por governo brasileiro: 71 no governo Bolsonaro (2019–2022) e 84 no governo Lula III (2023–2026). Sem os conteúdos repetidos, **70 e 83 entram na análise** (seção 3.1).
- O **discurso do MFA chinês durante dois governos brasileiros**. Não é o discurso desses governos. Quando uma nota traz a fala de uma autoridade brasileira, é o MFA que a relata, e o texto da análise diz isso.

**O que o corpus não é**

- Não é tudo o que o MFA publicou sobre o Brasil, nem um conjunto de notas *só* sobre o Brasil: 3 notas de cada período não trazem *Brazil* nem *Brazilian*, e muitas tratam sobretudo do BRICS ou do G20.
- Não é o discurso do MFA em chinês, que pode ser diferente.
- Não é uma amostra. São todas as notas da página no período. Os intervalos desta skill medem **o quanto um número depende de poucas notas**, e não uma margem de erro em relação a uma população maior.

### 1.2. Rigor acadêmico e metodológico

1. **Fidelidade.** O texto do banco nunca é alterado. O processamento cria tabelas à parte, e cada palavra e cada menção guardam a sua posição no original.
2. **Transparência.** Toda escolha (recorte, lista de palavras, limite, agrupamento, tipo de gráfico) fica visível no código e descrita no texto da visualização.
3. **Reprodutibilidade.** O mesmo banco, com os mesmos parâmetros, dá os mesmos números e as mesmas figuras. Os sorteios têm semente fixa.
4. **Clareza e objetividade.** O texto diz o que foi feito, o que se vê e o que não se pode concluir, em frases diretas.
5. **Coerência.** O mesmo termo é contado do mesmo modo nos três notebooks, nas figuras e nos textos. Dois números para a mesma coisa são um erro, a ser explicado ou corrigido antes da entrega.
6. **Perguntar em vez de presumir.** Se o comando for ambíguo num ponto que muda o resultado, o agente para e pergunta. Se a dúvida não mudar o resultado, segue o padrão desta skill e o informa.

### 1.3. Restrição de ambiente e de fontes

- **Pasta de atuação exclusiva:** `notebooks/A_IC FAPESP 2026/Ministry of Foreign Affairs of China/`. Os notebooks individuais rodam de dentro da pasta do governo, e o comparativo, da pasta do MFA; a célula 8.1 confere isso. Arquivos temporários ficam fora do repositório.
- **Insumos permitidos:** os dois bancos `nota_mfa(AAAA-AAAA).json`, gerados na Etapa 01, e as instruções do pesquisador.
- **Os bancos são somente leitura.** Se uma análise revelar um erro de coleta, ele é apontado; a correção é feita pela `skill_extração.md`, por comando.
- **É PROIBIDO**, salvo pedido expresso do pesquisador:
  - acessar o site do MFA ou usar outra fonte (agências, embaixadas, versões em outros idiomas) para completar ou interpretar as notas;
  - usar o conhecimento prévio do modelo como evidência. Um acontecimento conhecido pode ser sugerido como hipótese, marcado como tal e como externo ao corpus;
  - usar resultados de outras pastas, inclusive a do MRE, ou comparar palavras das notas do MFA (inglês) com as das notas do MRE (português);
  - ler, criar, alterar ou apagar arquivos fora da pasta.
- **Programa:** o Python do ambiente `.venv` do repositório, com spaCy e o modelo `en_core_web_sm`. As versões usadas ficam na seção 16 de cada notebook.

### 1.4. Os três notebooks e a posição no fluxo

| Etapa | Função | Onde |
|---|---|---|
| 01 | Coleta integral das notas e análise prévia descritiva | [`skill_extração.md`](skill_extração.md) e os notebooks `Notas_MFA_…` |
| **02** | **Análise final das notas, com visualizações por comando do pesquisador** | **esta skill** e os três notebooks abaixo |

```text
Ministry of Foreign Affairs of China/
├── skill_extração.md
├── skill_análise.md                                        ← esta skill
├── Análise_Comparativa_MFA_Bolsonaro_Lula_III.ipynb        ← os dois governos
├── Governo Bolsonaro/
│   ├── nota_mfa(2019-2022).json                            ← banco (Etapa 01)
│   ├── Notas_MFA_Bolsonaro_(2019-2022).ipynb               ← coleta (Etapa 01)
│   ├── Análise_MFA_Bolsonaro_(2019-2022).ipynb             ← análise do governo
│   └── Análise Brasil-China/                               ← blocos temáticos e análises, com skills próprias
├── Governo Lula III/
│   ├── nota_mfa(2023-2026).json
│   ├── Notas_MFA_Lula_III_(2023-2026).ipynb
│   ├── Análise_MFA_Lula_III_(2023-2026).ipynb
│   └── Análise Brasil-China/
└── resultados/                                             ← só existe depois de um comando
```

- **Cada notebook tem o seu objeto.** Os individuais descrevem um governo e não comparam; as funções de comparação param com aviso se forem chamadas neles. Toda comparação fica no comparativo.
- **Nenhum notebook lê o resultado de outro.** O comparativo refaz as contas a partir dos dois bancos, com as mesmas funções.
- **Um terceiro governo**, se o pesquisador mandar, ganha pasta e notebook próprios. O comparativo e os critérios da seção 3.6 foram feitos para dois governos e seriam revistos com ele.

### 1.5. Decisão do pesquisador e autonomia do agente

Ordem de precedência: **(1)** o comando atual do pesquisador; **(2)** os comandos registrados na seção 2.3; **(3)** as demais regras desta skill; **(4)** o julgamento do agente, só no que os itens anteriores não definem.

**São sempre do pesquisador** as decisões que mudam o que a pesquisa mede: a pergunta, os termos e as categorias, as notas incluídas ou excluídas, a contagem de gentílicos, as palavras retiradas, os limites de comparação, qualquer tradução e o que vai para `resultados/`.

**O que o agente faz com um comando:**

1. **Cumpre**, por inteiro e em consonância com o objetivo do pesquisador.
2. **Aponta**, antes de construir, o risco que mudaria a conclusão: diz qual é, mede o efeito e propõe uma alternativa, em poucas linhas. Se o pesquisador mantiver o comando, ele é cumprido, e o risco fica registrado nas fragilidades da figura.
3. **Sugere** análises que aprofundem a pergunta, sem construí-las até que sejam aprovadas.

**Ajudar o pesquisador a chegar ao objetivo é responder bem à pergunta dele, e não confirmar uma hipótese.** Se os dados contrariarem a expectativa, o agente diz isso com a mesma clareza com que diria o contrário. Um resultado nulo também é resultado.

### 1.6. Análise em inglês

**Regra (comando de 2026-12-15): em inglês, só o conteúdo dos gráficos e as palavras ou conteúdos extraídos das notas. Todo o resto fica em português.**

| Fica em inglês, como nas notas | Fica em português |
|---|---|
| Termos buscados, dicionários e variantes | Construção das células: textos, comentários do código e mensagens |
| Conteúdo dos gráficos: palavras, expressões, vizinhanças e concordâncias | **Títulos, subtítulos**, nomes dos eixos e legendas das figuras |
| Nomes de países, blocos e termos exibidos (*Brazil*, *UN*, *artificial intelligence*) | Nomes das colunas das tabelas |
| **Categorias temáticas e as expressões que as formam** | Datas (27/10/2026) e números no padrão brasileiro |
| Citações das notas, com id e data | |

- Expressões diplomáticas são citadas em inglês (*community with a shared future*, *win-win cooperation*). Dar um equivalente em português é interpretar, e isso cabe ao pesquisador.
- Categorias nascem de palavras usadas **nas notas**, e não da tradução de uma lista em português.
- Todos os recursos de processamento são para o inglês. Nada de listas ou modelos em português.
- O inglês do MFA não é corrigido. Grafias diferentes da mesma palavra são reunidas por uma regra explícita do código (seção 3.3), e o texto citado fica como está.
- Se o pesquisador pedir uma tradução, ela aparece ao lado do original, identificada como tradução.

---

## 2. Objetivos

### 2.1. Objetivo principal

Construir, por comando do pesquisador, **visualizações e gráficos que permitam interpretar melhor o conteúdo qualitativo das notas do MFA**. O gráfico organiza o texto e mostra onde olhar; a interpretação se apoia na leitura das notas.

### 2.2. Objetivos específicos

| Notebook | Pergunta geral | Exemplos |
|---|---|---|
| Governo Bolsonaro e governo Lula III | Como o MFA fala da relação com o Brasil neste período? | Assuntos, países e foros citados; expressões recorrentes; contexto de um termo; mudança de um ano para outro |
| Comparativo | O que muda e o que permanece entre os dois períodos? | Vocabulário que distingue cada período; presença de países, foros e temas; mesmas fórmulas com pesos diferentes |

Em todos: **(a)** medir com exatidão; **(b)** mostrar de forma legível; **(c)** voltar ao texto para dar sentido ao número; **(d)** declarar o que o dado não permite afirmar.

### 2.3. Comandos do pesquisador registrados

| Data | Comando | Aplicação |
|---|---|---|
| 2026-12-14 | Conteúdo e análise em inglês, sem tradução arbitrária; a decisão do pesquisador é a última | Seções 1.5 e 1.6 |
| 2026-12-15 | Organizar a pasta em `Governo Lula III` e `Governo Bolsonaro` | Seção 1.4 |
| 2026-12-15 | Criar esta skill, com rigor acadêmico, sem vieses nem distorções, apontando inconsistências, falhas e gafes metodológicas, e com prioridade para a decisão do pesquisador | Toda a skill; seções 3.7 e 3.9 |
| 2026-12-15 | Criar três notebooks (um por governo e um entre os dois) só com textos e células que preparam o ambiente, sem nenhum gráfico, à espera de comandos | Seções 1.4 e 4.2 |
| 2026-12-15 | Cor dos países: **verde para o Brasil, azul para os Estados Unidos, vermelho para a China** e uma cor característica para os outros, decidida na hora | Seção 3.8 |
| 2026-12-15 | Cor dos governos: **azul para Bolsonaro, vermelho para Lula** | Seção 3.8 |
| 2026-12-15 | Tratar ***Brazil* e *Brazilian*** como a mesma coisa e indicar **(Brazil/Brazilian)** sempre que usados | Seção 3.4; `EQUIVALENTES` e `ROTULOS` |
| 2026-12-15 | **Sem notas duplicadas:** as que repetem o conteúdo de outra são desconsideradas na análise | Seção 3.1; `NOTAS_REPETIDAS` |
| 2026-12-15 | **Retirar as palavras** que não significam nada para a pesquisa e só inflam ou atrapalham o resultado | Seção 3.3; `PALAVRAS_RETIRADAS` |
| 2026-12-15 | Construção das células, títulos e subtítulos dos gráficos **em português**; em inglês, só o conteúdo dos gráficos e o que foi extraído | Seção 1.6 |
| 2026-12-16 | Criar em cada governo a pasta `Análise Brasil-China`, para organizar as notas em blocos temáticos, cada etapa só sob comando. Nessa pasta, o agente define os blocos, e o pesquisador os revê | Seção 1.4 e skills da pasta; exceção à seção 3.5 |

Cada comando de análise é registrado na seção 15 do notebook em que foi cumprido. Nesta tabela entram só os que mudam o método ou valem para toda a pasta.

---

## 3. Diretrizes para a análise

### 3.1. Insumo e recorte

| | Bolsonaro (2019–2022) | Lula III (2023–2026) |
|---|---|---|
| Notas no banco | 71 | 84 |
| **Notas na análise** | **70** (a de id 25 repete a 24) | **83** (a de id 57 repete a 56) |
| Notas na análise, por ano | 2019: 31 · 2020: 9 · 2021: 9 · 2022: 21 | 2023: 17 · 2024: 28 · 2025: 29 · 2026: 9 |
| Dias cobertos por inteiro | 01/01/2019 a 31/12/2022 (completa) | 01/01/2023 a 13/12/2026 (parcial) |
| Palavras contadas no corpo | 38.417 | 40.401 |
| SHA-256 do banco (início) | `32cd837bd53f…` | `84d14a626e54…` |

Números de 15/12/2026, que os notebooks recalculam. Se um banco mudar, a seção 11 do notebook avisa, e esta tabela e os textos já escritos são revistos.

- **Unidade de análise: a nota.** Parágrafo e frase são usados para medir companhia entre palavras.
- **Corpo e título são separados.** As frequências usam o corpo, porque o primeiro parágrafo costuma repetir o título. Os títulos são analisados à parte.
- **Cada conteúdo conta uma vez** (comando de 2026-12-15). Duas notas com o mesmo corpo são a mesma nota para a análise, ainda que o título ou a data mudem: entra a primeira do banco, e a outra é desconsiderada. O banco não é alterado. Notas só **parecidas** não são duplicatas e contam; a seção 11 do notebook aponta as que têm trechos em comum, como as de id 44 e 45 do governo Bolsonaro, em que uma traz parte do discurso publicado na outra.
- **As demais notas entram todas.** Excluir outras é decisão do pesquisador, com motivo registrado em `NOTAS_EXCLUIDAS`. Para ver o efeito de uma exclusão sem mudar o recorte, usa-se `recorte_de_notas`.
- **Análise integral.** As contas percorrem todas as notas e todas as palavras do recorte. Se a figura mostra só os primeiros colocados, o texto informa quantos ficaram de fora, e a tabela completa fica disponível.

### 3.2. Mesmo procedimento nos três notebooks

As células marcadas `[CÉLULA COMUM n]` são **idênticas** nos três. Só a célula 7.1 muda: ela diz qual é o notebook e que governos ele analisa.

- Uma mudança em célula comum é feita **nos três**, no mesmo comando, e os três são executados de novo. A seção 11 aponta como erro qualquer divergência entre as versões salvas.
- Nenhum parâmetro, lista ou correção vale só para um governo.
- Se a mudança alterar números de figuras já feitas, o agente as refaz ou avisa quais ficaram desatualizadas, conforme a decisão do pesquisador.

### 3.3. Pré-processamento do inglês

| Etapa | Regra | Onde mudar |
|---|---|---|
| **Palavra** | Sequência de letras. Compostos com hífen contam como uma palavra (*win-win*). *G20*, *COVID-19*, *COP30* e *5G* contam. Números, ordinais e o possessivo não contam | `NOMES_ALFANUMERICOS` |
| **Lema** | Dado pelo spaCy (*countries* → *country*). Erros do modelo são corrigidos por lista explícita (*media* não vira *medium*) | `CORRECOES_DE_LEMA` |
| **Particípio que funciona como adjetivo** | Conta pela própria forma: em *developing countries* e *shared future*, *developing* e *shared* não se somam a *develop* e *share* | `PARTICIPIOS_COMO_ADJETIVO` |
| **Plurais em nomes** | *Ministers* e *minister* contam juntos, também em maiúscula | `PLURAIS_REUNIDOS` |
| **Grafias** | *UN* e *U.N.*, *multipolar* e *multi-polar* contam juntos. Sem isso, uma mudança de grafia pareceria diferença entre os governos | `GRAFIAS_REUNIDAS` |
| **Siglas** | *US* e *WHO* em maiúsculas não se confundem com *us* e *who* | — |
| **Brazil e Brazilian** | Contam num só lema, exibido como *Brazil (Brazil/Brazilian)* | `EQUIVALENTES`, `ROTULOS` |
| **Palavras de conteúdo** | Substantivos, nomes próprios, verbos, adjetivos e advérbios que informam do que a nota trata. As demais são retiradas, como se explica abaixo | `PALAVRAS_RETIRADAS`, `STOPWORDS_MANTIDAS` |
| **Compostos de países** | *China-Brazil* é uma palavra própria na lista de lemas. Nas buscas de países, o hífen separa os nomes, e as duas menções contam | `SEPARAR_COMPOSTOS_DE_NOMES` |

**Toda regra é geral e vale para os dois governos.** Uma correção nova só entra se o erro for verificado no texto, e entra na lista. A coluna `formas` das tabelas mostra o que foi reunido em cada lema.

**Palavras retiradas da análise (comando de 2026-12-15)**

Sai a palavra que, **sozinha, não diz do que a nota trata** e só infla a contagem ou atrapalha a leitura:

| Grupo | Exemplos |
|---|---|
| Palavras gramaticais (lista do spaCy) | *the*, *of*, *with*, *just*, *side*, *together*, *say*, *make* |
| Tempo e calendário | *year*, *today*, *current*, *November* |
| Números e ordinais | *second*, *fifth*, *percent* |
| Cargos, órgãos e tratamento | *president*, *minister*, *ambassador*; *Political Bureau of the CPC Central Committee*, *heads of state* |
| Nomes de pessoas | *Xi Jinping*, *Wang Yi*, *Luiz Inácio Lula da Silva*, *Jair Bolsonaro* |
| Cena do encontro | *meeting*, *attend*, *host*, *phone*, *airport* |
| Verbos de relato e cortesia | *express*, *stress*, *welcome*, *thank*, *hope* |
| Genéricas | *new*, *important*, *great*, *issue*, *role*, *level*, *continue* |

Regras da retirada:

1. **O critério é o tipo da palavra**, nunca o governo em que ela é mais comum nem o resultado que ela produz. A lista é a mesma para os dois. Fora as gramaticais, a retirada atinge 16,8% das palavras do governo Bolsonaro e 16,9% das do governo Lula III: o peso é quase igual, e ela não cria diferença entre eles.
2. **Na dúvida, a palavra fica.** Ficam, por exemplo, *visit*, *summit* e *dialogue*, que dizem que tipo de ato é; *support*, *oppose* e *safeguard*, que dizem posição; *common*, *mutual* e *comprehensive*, que fazem parte de fórmulas do MFA.
3. **Cargo e órgão saem como expressão inteira**, para não levar o assunto junto: *political* sai de *Political Bureau*, mas fica em *political settlement*.
4. **Nas expressões**, a genérica pode acompanhar uma palavra de conteúdo (*new development bank*, *new era*), mas não encerrar a expressão. As dos outros grupos não entram.
5. **Nada se perde.** As retiradas continuam no texto, no total de palavras (as taxas não mudam) e nas buscas. `palavras_retiradas()` mostra cada uma, e `concordancia("Xi Jinping")` encontra qualquer nome. Os verbos modais são medidos à parte (`modais`).
6. **A lista pode mudar por comando.** Uma palavra volta com `STOPWORDS_MANTIDAS` e sai pelo grupo "outras, por comando". Como a mudança altera rankings e testes, as figuras já feitas são revistas. O agente não retira nem devolve uma palavra depois de ver o resultado sem avisar.

### 3.4. Medidas

| Medida | O que diz | Cuidado |
|---|---|---|
| **Ocorrências** | Quantas vezes aparece | Depende do tamanho do corpus. Não serve sozinha para comparar |
| **Taxa por 1.000 palavras** | Peso no texto | Uma nota longa pode puxar a taxa |
| **Alcance** (notas e %) | Em quantas notas aparece | Notas longas têm mais chance de citar qualquer coisa |
| **Dispersão** (DP) | 0 = espalhado em proporção ao tamanho das notas; 1 = concentrado | Termos raros têm DP alto por natureza |
| **Maior fatia** | Parte das ocorrências que vem de uma só nota | Acima da metade, o termo é daquela nota, e o texto diz isso |
| **Intervalo de 95%** | Quanto o número muda quando as notas são reamostradas (*bootstrap*, 2.000 vezes) | Não é margem de erro de amostra (seção 1.1) |
| **Porcentagem de notas** | Com intervalo de Wilson; a diferença, com o de Newcombe e o teste de Fisher | Uma nota vale 1,43 ponto no governo Bolsonaro e 1,20 no governo Lula III |

- **Frequência e alcance aparecem juntos.** *Muitas vezes em poucas notas* e *poucas vezes em muitas notas* são fenômenos diferentes.
- ***Brazil* e *Brazilian* são a mesma coisa** (comando de 2026-12-15), em todas as buscas, listas e contagens. Sempre que aparecem, o rótulo diz isso: ***Brazil (Brazil/Brazilian)***, ou *(Brazil/Brazilian)* dentro de uma expressão. O efeito é grande nos títulos: 9 notas do governo Bolsonaro e 31 do governo Lula III trazem no título só *Brazilian*.
- **Cuidado num ranking de países.** Só o Brasil soma o adjetivo; os outros contam só pelo nome, e isso os deixa abaixo do que teriam pela mesma regra. No governo Bolsonaro, *Russia* iria de 15 para 23 notas com *Russian*, *India* de 15 para 22 e *South Africa* de 14 para 22. A figura que puser o Brasil ao lado de outros países diz isso no texto. Aplicar a regra a todos é decisão do pesquisador (seção 6).
- **Busca.** Sigla exige maiúsculas exatas; nome próprio exige a inicial maiúscula; expressão comum não distingue caixa; a variante mais longa prevalece (*South Sudan* não conta como *Sudan*).

### 3.5. Categorias temáticas

`CATEGORIAS` está **vazio de propósito**. Classificar palavras em temas é interpretar, e o passo é do pesquisador:

1. O agente propõe, em inglês, categorias e expressões **tiradas das notas dos dois governos**, e diz o que fica de fora e as expressões duvidosas.
2. O pesquisador aprova ou altera. Uma expressão pertence a uma só categoria.
3. `amostra_para_validacao` sorteia ocorrências com o contexto, e o pesquisador confere se o sentido é o da categoria. Expressões ambíguas saem ou ficam mais específicas.
4. Só então as categorias são contadas. O texto informa as expressões que pesam mais e o quanto a categoria depende da principal.

A lista é fechada **antes** de ver a contagem por governo. Se mudar depois, a mudança é declarada e o resultado anterior é informado.

### 3.6. Comparação entre governos

Uma diferença só é chamada de **sustentada** quando cumpre os seis critérios:

| Critério | Limite | O que evita |
|---|---|---|
| Frequência mínima | 5 ocorrências nos dois governos somados | Conclusão sobre palavra rara |
| G² (log-verossimilhança) | ≥ 6,63 (p < 0,01) | Diferença que o acaso explica |
| *Log Ratio* | ≥ 1 em módulo: taxa pelo menos 2 vezes maior | Diferença real, mas pequena |
| Intervalo da diferença | não inclui zero | Resultado que depende de quais notas entraram |
| Alcance | 3 notas ou mais no governo em que é mais frequente | Termo de um só documento |
| Retirada da nota que mais pesa | G² e *Log Ratio* continuam acima do limite | Efeito de um único discurso |

Se passar em G² e *Log Ratio* e falhar em outro, é **frágil**, e o texto diz qual critério falhou. Nos demais casos, **sem diferença sustentada**, o que não quer dizer "igual".

- **Varredura × pergunta.** Ao testar todo o vocabulário (846 lemas com a frequência mínima), alguns passam por acaso. Numa varredura, o texto só afirma as diferenças que têm também `bonferroni = True`. Para termos definidos **antes** pelo pesquisador, bastam os seis critérios. O texto sempre diz qual dos dois casos é.
- **Nomes próprios.** Pessoas e cargos já saíram das listas, porque mudam com o governo e isso não é mudança de vocabulário. Países, foros e iniciativas ficaram e são identificados na coluna `classe` (PROPN).
- **Explicações concorrentes.** Antes de atribuir uma diferença ao período de governo, o agente verifica: o **BRICS** (no título de 36 das 70 notas de 2019–2022 e de 13 das 83 de 2023–2026), o **tipo de texto** (encontro, telefonema, discurso, documento conjunto), a **pandemia** e o **ritmo de publicação**. O teste habitual é refazer a conta com `recorte_de_notas`, por exemplo sem as notas do BRICS, e informar se a diferença permanece.
- **Associação não é causa.** "A taxa é maior nas notas publicadas durante o governo X" é o que o dado permite dizer. "O governo X levou o MFA a…" não é.
- **Período incompleto.** 2026 não terminou. Comparam-se taxas e porcentagens, e não totais, e o ano vem marcado como incompleto.
- **Ordem e sinal.** Bolsonaro vem antes de Lula III por ordem cronológica, e o sinal positivo indica taxa maior em Lula III. É só convenção.

### 3.7. Inconsistências, falhas e gafes metodológicas

**Apontar é obrigação, também quando o problema está no comando, num resultado anterior ou no próprio trabalho do agente.** O apontamento tem quatro partes: **o que foi encontrado**, **onde** (notas, termos ou célula), **o efeito medido no resultado** e **o que se propõe**.

| Tipo | Quando | Conduta |
|---|---|---|
| **Erro** | O número ou o dado está errado | Parar, corrigir, refazer o que foi afetado e avisar |
| **Decisão do pesquisador** | Há mais de uma escolha defensável | Seguir o padrão, informá-lo e mostrar o que mudaria |
| **Cuidado** | O resultado está certo, mas pode ser mal lido | Escrever nas fragilidades da figura |
| **Limite** | É próprio do corpus e não tem correção | Declarar no texto |

A seção 11 de cada notebook já procura e mede os problemas conhecidos: conteúdos repetidos e trechos em comum entre notas, concentração em poucas notas, peso do BRICS, notas que não citam o Brasil, efeito de juntar *Brazilian* a *Brazil*, palavras retiradas, grafias, frases repetidas, cobertura parcial e diferença entre os notebooks. O que for descoberto depois entra com `apontar(...)`.

**Gafes frequentes nesse tipo de análise, e o que fazer**

| Gafe | Por que distorce | Conduta |
|---|---|---|
| Comparar totais de corpora de tamanhos diferentes | O maior quase sempre "ganha" | Taxas e porcentagens, com o total ao lado |
| Ler frequência como importância ou opinião | Fórmulas e cargos se repetem por protocolo | Ler os trechos e dizer quando é fórmula |
| Atribuir ao corpus o que é de uma nota | Um discurso longo domina a conta | Alcance, maior fatia e retirada da nota |
| Escolher termos depois de ver o resultado | Só aparece o que confirma | Definir antes; declarar o que veio depois |
| Testar centenas de palavras e mostrar as que passaram | Algumas passam por acaso | Correção de Bonferroni e número de testes no texto |
| Somar sentidos diferentes da mesma palavra | *heads of state* (país) e *Rio de Janeiro state* (unidade da federação) | Concordância antes da contagem |
| Dizer que algo "não aparece" | Pode estar em sigla, adjetivo, outra grafia ou entre as palavras retiradas | Buscar todas as formas com `concordancia` e conferir a seção 11 |
| Comparar porcentagens de 9 notas | Cada nota vale 11 pontos | Agrupar períodos ou mostrar o número absoluto |
| Ver causa no que é só coincidência no tempo | Muitas coisas mudaram entre 2019 e 2026 | Linguagem de associação e explicações concorrentes |
| Citar um trecho fora do contexto ou como se fosse do Brasil | Troca quem fala | Ler a nota inteira e indicar quem fala |

### 3.8. Cores e figuras

**Cores fixas (comando de 2026-12-15)**

| O que a cor representa | Cor | Código |
|---|---|---|
| **Brazil** (Brazil/Brazilian) | **verde** | `#2E9E4F` |
| **United States** | **azul** (escuro) | `#1F3F8F` |
| **China** | **vermelho** (escuro) | `#B2182B` |
| *European Union* | amarelo, como na pasta *Planos Nacionais de IA* | `#EDB120` |
| **Outros países** | uma cor característica, escolhida na hora | `CORES_PAISES` |
| **Governo Bolsonaro** | **azul** | `#2171B5` |
| **Governo Lula III** | **vermelho** | `#D7301F` |

São os mesmos tons da pasta do MRE, para que figuras das duas possam aparecer juntas num relatório.

**Uma figura usa a cor para uma coisa só: país ou governo.** O vermelho da China e o do governo Lula III são próximos, assim como o azul dos Estados Unidos e o do governo Bolsonaro, e misturados confundiriam o leitor.

- Figura sobre **governos**: cores dos governos. O nome do país vai no título, no eixo ou no rótulo.
- Figura sobre **países**: cores dos países. Se houver os dois governos, cada um ganha um painel.
- A legenda sempre diz o que a cor representa.

**Cor de outro país**

1. Propor um tom associado ao país (bandeira, uso corrente) que não seja lido como o verde, o azul ou o vermelho reservados.
2. Conferir com `conferir_cores`, junto com **todas** as cores da figura. Ela testa a distinção também para leitores com daltonismo.
3. Registrar em `CORES_PAISES`, nos três notebooks. Daí em diante, o país tem sempre essa cor.
4. Com mais de 6 países, não dar uma cor a cada um: os que interessam ficam com a sua, e os demais, em cinza, com o nome no eixo.

**Regras das figuras**

1. **O gráfico responde a uma pergunta.** A forma é a mais simples que a responde. Se um número ou uma tabela bastarem, o agente diz isso.
2. **Título, subtítulo, eixos e legenda em português;** conteúdo em inglês. O título diz o que a figura mostra. O subtítulo traz governo, período, parte da nota, medida e número de notas. Ano incompleto vem marcado.
3. Eixo de barras começa em zero. Não há dois eixos verticais, 3D, pizza com muitas fatias, nem escala cortada sem aviso.
4. Painéis comparados têm a **mesma escala**. Se não puderem ter, o texto avisa.
5. Nome exibido legível, sem sobreposição. Valores aparecem quando ajudam. Cor nunca é a única forma de identificar um item.
6. Escala contínua: do claro ao escuro, na cor do governo. Diferença entre governos: azul, cinza-claro no zero e vermelho.
7. Nuvem de palavras só por comando e nunca como única evidência, porque o tamanho da palavra depende do número de letras.
8. A figura é **olhada** depois de gerada, e os valores são conferidos com a tabela.

### 3.9. Vieses e distorções proibidos

1. **Confirmação:** escolher termo, período, limite ou trecho porque favorece uma tese. Os trechos citados mostram também o que destoa.
2. **Juízo sobre os governos:** a análise não avalia qual governo foi melhor. A linguagem é a mesma para os dois.
3. **Adesão ao discurso:** *win-win* ou *true multilateralism* são palavras do MFA, e não fatos. O texto escreve "o MFA afirma que…".
4. **Projeção:** atribuir intenção, sentimento ou estratégia que o texto não traz.
5. **Anacronismo:** ler notas de 2019 com o que se soube depois.
6. **Generalização:** passar destas notas para "a China" ou "a política externa chinesa".
7. **Silêncio sobre o que incomoda:** omitir resultado contrário, critério que falhou ou alternativa que mudaria a conclusão.
8. **Falsa precisão:** casas decimais que o tamanho do corpus não sustenta, ou "aumento de 200%" para dizer de 1 para 3.

---

## 4. Protocolo de operação

### 4.1. Passo a passo de um comando

1. **Entender a pergunta** e escolher o notebook: um governo ou a comparação. Se algo que muda o resultado estiver indefinido, perguntar.
2. **Ler o que já existe:** esta skill, a célula 7.2, a seção 11 e as figuras anteriores do notebook.
3. **Definir antes de medir:** termos e variantes, recorte, medida e limites, por escrito na subseção nova.
4. **Ler trechos** (`concordancia`, `ler_nota`) para confirmar que o termo tem o sentido procurado.
5. **Apontar** riscos do comando (seção 1.5), se houver.
6. **Medir** com as funções prontas e conferir pelo menos um número de outro modo. Função nova é testada.
7. **Construir a figura** (seção 3.8) e olhar o resultado.
8. **Executar o notebook inteiro**, do início ao fim, sem erro, com o `.venv`.
9. **Escrever o texto** com os valores que saíram (seção 4.4). Toda citação passa por `conferir_citacao`.
10. **Registrar** o comando na seção 15 e **entregar**, com uma mensagem curta: o que foi feito, o achado principal, os problemas e as decisões que cabem ao pesquisador.

As figuras já feitas não são alteradas por um comando novo, salvo ordem em contrário. Depois que o agente grava um notebook, o pesquisador o recarrega do disco antes de salvar algo no editor.

### 4.2. Estrutura dos notebooks

| Seção | Conteúdo |
|---|---|
| 1 a 6 | Textos: do que se trata, finalidade, insumo, método, princípios e cuidados, cores |
| 7 | Configuração: 7.1 o que o notebook analisa; 7.2 parâmetros; 7.3 dicionários em inglês |
| 8 | Ambiente e funções: 8.1 cores e estilo; 8.2 leitura e pré-processamento; 8.3 medidas; 8.4 buscas; 8.5 leitura das notas; 8.6 categorias; 8.7 comparação |
| 9 | Leitura e conferência do banco. A execução para se a integridade falhar |
| 10 | Processamento do texto |
| 11 | Inconsistências, limites e decisões pendentes |
| 12 | Conferência do ambiente: testes das funções |
| 13 | Como pedir uma análise, com a tabela de funções |
| **14** | **Visualizações e gráficos: vazia até o primeiro comando; depois, 14.1, 14.2, …** |
| 15 e 16 | Registro de comandos e registro de execução |

### 4.3. Repertório de visualizações

Ponto de partida para os comandos. **Nada aqui foi construído**, e a lista não limita o pesquisador.

| Pergunta | Forma sugerida | Base | Risco principal |
|---|---|---|---|
| Que palavras o MFA mais usa? | Barras horizontais, com taxa e alcance | `frequencias` | Fórmulas diplomáticas no topo |
| Frequente em muitas notas ou concentrado em poucas? | Dispersão: taxa × alcance | `frequencias` | Rótulos sobrepostos |
| Que expressões se repetem? | Barras | `expressoes` | Expressões que contêm outras |
| Que países, blocos ou foros aparecem? | Barras; título e corpo lado a lado | `ranking` | Citar não é tratar do país; só o Brasil soma o adjetivo |
| Quem aparece com quem? | Mapa de calor ou rede simples | `coocorrencias` | Estar junto não é cooperar nem se opor |
| Quando um tema aparece? | Linha do tempo com um ponto por nota | `no_tempo`, `citam` | Poucas notas por período |
| Como evolui por ano? | Barras ou linhas, com o número de notas | `no_tempo` | 2020 e 2021 têm 9 notas cada; 2026 está incompleto |
| Em que contexto um termo aparece? | Tabela de concordância | `concordancia` | Escolher só os trechos convenientes |
| Com que palavras um termo anda? | Barras por G² ou rede em torno do termo | `vizinhanca` | Vizinhança não é opinião |
| Onde, dentro das notas, o termo aparece? | Faixas por nota, com a posição de cada ocorrência | `concordancia` | Notas de tamanhos diferentes |
| Que peso tem cada tema? | Barras com intervalo; temas × anos em mapa de calor | `tabela_categorias` | Depende da validação (3.5) |
| O tom é de dever, intenção ou possibilidade? | Barras de *should*, *will*, *must*, *can* | `modais` | O verbo modal tem mais de um sentido |
| O que distingue os dois períodos? *(comparativo)* | Barras divergentes por *Log Ratio* | `comparar_lemas`, `comparar_expressoes` | BRICS e testes múltiplos |
| A presença de um país ou foro muda? *(comparativo)* | Dois pontos ligados por linha, com intervalo da diferença | `comparar_presenca` | Porcentagem sem o número de notas |
| O peso dos temas muda? *(comparativo)* | Dois pontos ligados, ou painéis | `comparar_categorias` | Lista que favorece um período |
| A mesma fórmula muda de uso? *(comparativo)* | Trechos dos dois períodos lado a lado | `concordancia` | Trechos não representativos |

### 4.4. Texto que acompanha cada visualização

Cada figura é seguida de uma célula de texto com quatro partes, nesta ordem:

1. **Método e escolhas.** O que foi medido, em que notas, com que parâmetros. Que escolhas foram do pesquisador e quais foram do agente.
2. **Como ler.** O que representam eixos, cores, tamanhos e intervalos. Quantos itens ficaram de fora.
3. **Interpretação.** Escrita **só depois da execução**, com os valores obtidos.
   - **Observação:** o que os números e os textos mostram, com trechos em inglês e o id e a data da nota.
   - **Inferência:** o que isso pode sugerir, marcado como tal (*sugere*, *é compatível com*).
4. **Fragilidades e ajustes possíveis.** Os problemas **desta** figura, com o efeito no resultado, e que parâmetro mudaria o quê.

O texto é curto e específico. Frases que serviriam para qualquer gráfico são retiradas.

### 4.5. Pasta `resultados`

- Nada é gravado sem comando. O padrão é `SALVAR_SAIDAS = False`, e as figuras só aparecem no notebook.
- Com o comando, as saídas vão para `resultados/<nome do notebook>/<versão>/`, na pasta do MFA: figuras em PNG (300 dpi) e PDF, tabelas completas em CSV.
- Nenhum resultado é sobrescrito. Para refazer, muda-se `VERSAO_SAIDA`.
- **O repositório retira as saídas dos notebooks no *commit*** (filtro `nbstripout`). Quem baixar do Git recebe o código sem as figuras e precisa executar. Para guardar uma figura, é preciso mandar gravá-la.

### 4.6. Como o pesquisador comanda

Um comando completo diz **a pergunta**, **o que medir**, **o recorte** e, se houver preferência, **a forma**:

> *Quero saber **[pergunta]**. Use **[países, blocos, termos, categorias ou todas as palavras]**, em **[título, corpo ou os dois]**, de **[período]**. Mostre em **[tipo de gráfico ou tabela]**.*

| Para | Exemplo de comando |
|---|---|
| Criar uma visualização | *No notebook do Lula III, mostre quantas notas por ano citam "artificial intelligence", com os trechos.* |
| Comparar | *No comparativo, veja se "multilateralism" pesa mais num dos períodos e se isso se mantém sem as notas do BRICS.* |
| Definir categorias | *Proponha categorias para cooperação econômica, segurança e tecnologia, com expressões das notas, para eu aprovar.* |
| Mudar uma regra | *Devolva "new" à lista de palavras. Mostre antes o que muda.* |
| Pedir crítica | *Aponte os problemas da figura 14.2 antes de eu usá-la no relatório.* |
| Guardar | *Salve a figura 14.2 em resultados.* |

Um comando curto também serve. O agente completa o que faltar com os padrões desta skill e informa o que escolheu.

---

## 5. Regras de qualidade

Antes de entregar, o agente confere:

1. **Comando:** tudo o que foi pedido está feito, e nada além do pedido foi construído.
2. **Insumo:** bancos intactos (SHA-256 igual) e nenhuma fonte externa.
3. **Idioma:** conteúdo dos gráficos, termos, categorias, nomes e citações em inglês, como nas notas; células, títulos, subtítulos e eixos em português.
4. **Recorte:** nenhum conteúdo conta duas vezes; todas as outras notas entraram; exclusões, se houver, estão declaradas.
5. **Números:** figura, tabela e texto dizem o mesmo valor, e pelo menos um foi conferido de outro modo.
6. **Igualdade:** células comuns idênticas nos três notebooks; o mesmo termo tem o mesmo número no individual e no comparativo.
7. **Comparação:** taxas, seis critérios, explicações concorrentes verificadas.
8. **Vocabulário:** nenhuma palavra retirada aparece nas figuras, e *Brazil* vem sempre com a indicação (Brazil/Brazilian).
9. **Cores:** verde para o Brasil, azul para os Estados Unidos, vermelho para a China; azul para Bolsonaro, vermelho para Lula III; um só sentido por figura.
10. **Leitura:** a figura foi olhada, está legível, com título, subtítulo, eixos e legenda.
11. **Texto:** as quatro partes estão presentes, a observação está separada da inferência e as citações foram conferidas.
12. **Problemas:** inconsistências e falhas apontadas, com o efeito medido.
13. **Execução:** o notebook roda do início ao fim, sem erro, e as 33 conferências da seção 12 (19 nos individuais) passam.
14. **Registro:** comando anotado na seção 15; mudanças de método, na seção 2.3 desta skill.
15. **Saídas:** nada em `resultados/` sem comando.

Se um item falhar, o agente corrige. Se não puder corrigir, informa.

---

## 6. Decisões em aberto

Escolhas que cabem ao pesquisador. Enquanto não houver comando, vale o padrão.

| Questão | Padrão atual | O que muda |
|---|---|---|
| Os outros países também somam o adjetivo (*Russian*, *Indian*, *Chinese*)? | Não; só o Brasil | *Russia*: 15 ou 23 notas no governo Bolsonaro; 7 ou 10 no governo Lula III. *Chinese* segue separado de *China* |
| *China-Brazil* é uma palavra ou duas na lista de palavras? | Uma. Nas buscas de países, duas | 113 compostos com *China* ou *Brazil* no governo Bolsonaro e 222 no governo Lula III |
| Alguma palavra retirada deve voltar, ou outra deve sair? | A lista da seção 3.3 | Rankings e comparações de vocabulário |
| Que categorias temáticas usar? | Nenhuma | Seção 3.5 |
| Que cor dar a cada um dos outros países? | Cinza até a escolha | Seção 3.8 |

---

## 7. Referências do método

- DUNNING, T. Accurate methods for the statistics of surprise and coincidence. *Computational Linguistics*, v. 19, n. 1, 1993. (G²)
- GRIES, S. Th. Dispersions and adjusted frequencies in corpora. *International Journal of Corpus Linguistics*, v. 13, n. 4, 2008; normalização em LIJFFIJT, J.; GRIES, S. Th., v. 17, n. 1, 2012. (DP)
- HARDIE, A. Log Ratio: an informal introduction. CASS, Lancaster University, 2014. (*Log Ratio*)
- MACHADO, G. M.; OLIVEIRA, M. M.; FERNANDES, L. A. F. A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, v. 15, n. 6, 2009. (teste de cores)
- NEWCOMBE, R. G. Interval estimation for the difference between independent proportions. *Statistics in Medicine*, v. 17, n. 8, 1998. (diferença de porcentagens)
- RAYSON, P.; GARSIDE, R. Comparing corpora using frequency profiling. *Workshop on Comparing Corpora*, 2000. (comparação de corpora)
- WILSON, E. B. Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association*, v. 22, n. 158, 1927. (intervalo da porcentagem)

As referências foram escritas sem consulta às publicações. **Confira cada uma na fonte antes de citá-la em relatório.**

---

> **Esta análise integra uma pesquisa FAPESP.** O que sai destes notebooks pode ir para relatório científico. Por isso, nenhum número é publicado sem conferência, nenhuma figura sem explicação e nenhum problema conhecido sem aviso. A decisão final é sempre do pesquisador.
