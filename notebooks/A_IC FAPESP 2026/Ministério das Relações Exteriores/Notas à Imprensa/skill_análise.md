---
name: skill_análise
description: Etapa 02, final, do trabalho com as Notas à Imprensa do Ministério das Relações Exteriores (IC FAPESP 2026), depois da extração. Orienta a análise dos bancos .json em três notebooks (governo Lula III, governo Bolsonaro e comparação entre os dois), nos quais o pesquisador dá comandos e o agente cria, um a um, gráficos e outras visualizações que ajudem a interpretar o conteúdo qualitativo das notas. Analisa só a parte em português das notas com várias traduções, usa cores fixas para governos e países, compara sempre em termos relativos e aponta inconsistências dos dados e falhas de método.
etapa: 02
versao: 1.0
data: 2026-12-15
---

# Skill de Análise — Notas à Imprensa do MRE (Etapa 02, final)

> **Do que trata.** Esta skill orienta a análise das Notas à Imprensa do Ministério das Relações Exteriores (MRE) já extraídas. O pesquisador dá comandos; o agente os cumpre criando **novas visualizações e gráficos** a partir dos bancos `.json`, com o objetivo de **interpretar melhor o conteúdo qualitativo das notas**.

> **Aplicação obrigatória.** Toda análise das notas feita na pasta `notebooks/A_IC FAPESP 2026/Ministério das Relações Exteriores/Notas à Imprensa/` **deve** seguir esta skill. O agente a lê por inteiro antes de criar, alterar ou executar qualquer célula dos notebooks de análise.

> ⚠️ **O COMANDO DO PESQUISADOR É A DECISÃO FINAL E É OBEDECIDO EM ÚLTIMA INSTÂNCIA.** Ele prevalece sobre qualquer regra desta skill e sobre o julgamento do agente. O agente trabalha em consonância com os interesses de pesquisa dele e o ajuda a chegar ao seu objetivo. Se enxergar um risco, cumpre e diz qual é o risco (seção 1.5).

> ⚠️ **SÓ A PARTE EM PORTUGUÊS É ANALISADA.** Muitas notas trazem o mesmo texto em duas, três ou quatro línguas. Nelas, **usa-se somente a parte em português**. As traduções não entram em contagem, busca, gráfico, citação nem interpretação (seção 3.2).

> ⚠️ **TRABALHO ACADÊMICO: NÃO HÁ MARGEM PARA ERRO.** Cada escolha existe para aumentar a **precisão** da análise, sem comprometer a fidelidade, a originalidade e a integralidade do conteúdo extraído, e sem distorções ou aproximações indevidas. Inconsistência forte nos dados e falha de método são **apontadas**, nunca escondidas (seção 4.5).

---

## 1. Contexto

### 1.1. A pesquisa e o corpus

Esta skill integra o projeto de Iniciação Científica *"As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência Artificial"* (FAPESP, Processo nº 2026/04597-1). As Notas à Imprensa são a manifestação pública regular do Itamaraty. Reunidas por governo, permitem observar com quem o Brasil fala, sobre o quê e com que palavras, e situar nesse conjunto as relações com a China e a agenda de tecnologia e de inteligência artificial.

| Governo | Período coberto | Notas | Com texto em português | Palavras em português |
|---|---|---|---|---|
| Bolsonaro | 01/01/2019 a 31/12/2022 | 875 (317, 172, 186 e 200 por ano) | 867 | 347.259 |
| Lula III | 01/01/2023 a 10/12/2026 (2026 incompleto) | 2.214 (627, 631, 575 e 381 por ano) | 2.198 | 927.678 |

*Situação dos bancos em 15/12/2026. Os notebooks recalculam estes números a cada execução; se divergirem, vale o notebook.*

### 1.2. Rigor acadêmico e transparência metodológica

- **Fidelidade.** O texto das notas é lido como está no banco. Nada é corrigido, resumido, traduzido ou completado.
- **Transparência.** Toda escolha de método fica visível no código **e** explicada em texto logo depois do gráfico que ela afeta.
- **Reprodutibilidade.** Parâmetros reunidos em uma célula, semente fixa, versões dos programas e impressão digital (SHA-256) dos bancos registradas.
- **Neutralidade.** Os parâmetros são fixados antes de ver os resultados. Nenhum é escolhido para favorecer uma leitura, um governo ou um país.
- **Honestidade sobre os limites.** Um resultado frágil é apresentado como frágil. "Não é possível afirmar" é uma resposta válida.

### 1.3. Restrição de ambiente e de fontes

- **Pasta de atuação exclusiva:** `notebooks/A_IC FAPESP 2026/Ministério das Relações Exteriores/Notas à Imprensa/`. Os notebooks não rodam fora dela.
- **Insumo único:** os oito bancos `.json` da Etapa 01, **somente para leitura**:
  - `Governo Bolsonaro/`: `notas_mre_2019.json`, `notas_mre_2020.json`, `nota_mre(2021).json`, `nota_mre(2022).json`;
  - `Governo Lula III/`: `nota_mre(2023).json`, `nota_mre(2024).json`, `nota_mre(2025).json`, `nota_mre(2026).json`.
- **É PROIBIDO**, salvo comando expresso do pesquisador:
  - alterar, completar ou recriar os bancos (isso é tarefa da `skill_extração.md`);
  - usar informação externa, inclusive o conhecimento prévio do modelo, para explicar ou completar um resultado;
  - usar resultados, números ou interpretações de outras pastas, ou das análises prévias da extração;
  - abrir os anexos e as páginas para as quais as notas apontam;
  - criar, alterar ou apagar arquivos fora desta pasta. Arquivos temporários ficam fora do repositório.

### 1.4. Posição desta skill no fluxo e organização da pasta

| Etapa | Função | Skill |
|---|---|---|
| 01 | Coleta integral das notas para os bancos `.json` e análise prévia de cada banco | `skill_extração.md` |
| **02 (final)** | **Análise das notas por governo e entre os dois governos, por comandos do pesquisador** | **esta skill** |

| Onde | O que contém |
|---|---|
| Raiz da pasta | As duas skills, o notebook comparativo e, só por comando, `resultados/` |
| `Governo Lula III/` | Bancos e notebooks de extração de 2023 a 2026 e o notebook de análise do governo |
| `Governo Bolsonaro/` | Bancos e notebooks de extração de 2019 a 2022 e o notebook de análise do governo |
| `Análise Brasil-China/`, dentro de cada governo | Seleção das notas sobre a relação Brasil-China, blocos temáticos e análises dessas notas, com skills próprias: `skill_1_seleção.md` e `skill_2_blocos_temáticos.md` |
| `Outros/` | Notebook da extração 2023–2026 inteira, `notas_mre_2019_2020.csv`, `gerar_json.py` e `relatorio_alteracoes.md`. **Não é insumo da análise** |

### 1.5. Autoridade do pesquisador e autonomia do agente

Ordem de precedência, da mais forte para a mais fraca:

1. **o comando atual do pesquisador;**
2. **os comandos registrados na seção 6;**
3. as demais regras desta skill;
4. o julgamento do agente, só no que os itens anteriores não definem.

| Situação | O que o agente faz |
|---|---|
| Comando claro | Cumpre, sem trocar o pedido por outro que ache melhor |
| Comando com risco metodológico | **Cumpre e registra o risco** no texto do gráfico e na mensagem ao pesquisador. Pode oferecer uma alternativa, em uma linha |
| Comando com duas leituras que mudariam o resultado | **Para e pergunta**, antes de fazer |
| Detalhe que o comando não define | Decide pelas regras da seção 3, diz o que escolheu e deixa a escolha reversível |
| Escolha de conteúdo (temas, palavras de cada tema, notas a excluir, *stopwords*) | **Propõe e espera a decisão.** Essas escolhas são do pesquisador |

A prioridade do comando vale para **o que** é feito e **como** é mostrado. Ela não muda os números: um valor calculado nunca é alterado, arredondado para outro sentido ou omitido para agradar.

---

## 2. Objetivos

### 2.1. Objetivo principal

Construir, por comandos do pesquisador, visualizações, gráficos e tabelas que permitam **interpretar melhor o conteúdo qualitativo das Notas à Imprensa do MRE** nos governos Bolsonaro e Lula III, com rigor acadêmico. O gráfico é meio, não fim: ele mostra onde olhar, e a leitura das notas confirma ou corrige o que ele sugere.

### 2.2. Objetivos específicos

1. Mostrar **com quem** o Brasil fala: países, regiões, blocos e organismos citados.
2. Mostrar **sobre o quê**: temas definidos pelo pesquisador, termos e expressões mais frequentes.
3. Mostrar **quando**: mudanças ao longo dos meses e dos anos.
4. Situar a **China** e a **inteligência artificial** no conjunto das notas, sem supor de antemão que sejam centrais.
5. **Comparar os dois governos** em pé de igualdade, com semelhanças e diferenças.
6. Ligar cada número ao **texto das notas** que o produz, com trechos literais e links.
7. Apontar as **inconsistências e fragilidades** que afetam cada resultado.

### 2.3. Os três notebooks

| Notebook | Pasta | Para quê |
|---|---|---|
| `Análise_MRE_Lula_III.ipynb` | `Governo Lula III/` | Análise do governo Lula III |
| `Análise_MRE_Bolsonaro.ipynb` | `Governo Bolsonaro/` | Análise do governo Bolsonaro |
| `Análise_Comparativa_MRE_Bolsonaro_Lula_III.ipynb` | raiz da pasta | Análise entre os dois governos |

- **Foram entregues sem nenhum gráfico.** Trazem só os textos que explicam o funcionamento e o código que prepara o ambiente. Cada visualização nasce de um comando.
- **Comparação entre governos só no notebook comparativo.** Os individuais podem comparar anos, meses ou temas do mesmo governo.
- **O método é um só.** As 13 células marcadas com `# [comum aos três cadernos]` são idênticas. Mudou uma, muda nas três. A seção 6 de cada notebook confere isso.

---

## 3. Diretrizes para a análise

### 3.1. Unidade, base e identificação

- **A unidade é a nota.** "Notas que citam a China" conta cada nota uma vez, por mais que o nome se repita nela.
- **Toda porcentagem informa a base.** Para medidas de conteúdo (países, temas, palavras), a base são as **notas com texto em português**. Para o volume de publicação, são **todas** as notas.
- **Cada nota é citada** pelo identificador do notebook (`2024-120`), pela data e pelo link. O número oficial e o título não identificam a nota: há números e títulos repetidos.
- O identificador numera as notas de cada ano, da mais antiga para a mais recente. Em caso de dúvida, vale o link.

### 3.2. Língua: somente a parte em português

**Comando do pesquisador (2026-12-15): em notas com múltiplas traduções, utilizar somente a parte em português.** Contar as traduções repetiria a mesma declaração duas, três ou quatro vezes e daria peso indevido às notas multilíngues.

1. **Como se separa.** Cada trecho (parágrafo, ou frase nos bancos de 2019 e 2020) recebe a língua com mais palavras típicas. A lista de palavras e os limiares estão na célula 1.2. Trecho curto demais para decidir segue o anterior.
2. **O que entra.** Só os trechos em português, em **todas** as medidas: palavras, países, blocos, termos, temas, trechos citados.
3. **O que fica de fora.** 23,4% das palavras das notas do governo Bolsonaro (80 notas) e 30,5% das do Lula III (177 notas). O banco não muda: `ler_nota("2023-161", tudo=True)` mostra a nota inteira.
4. **Notas sem texto em português:** 8 no governo Bolsonaro e 16 no Lula III, listadas na seção 5 dos notebooks. Contam no volume e **saem da base das medidas de conteúdo**. Nunca são contadas como notas que "não citam" um país ou tema, porque o conteúdo delas não foi lido. Nada é traduzido para preencher a falta.
5. **Parte em português muito pequena** (menos de 20% do texto): `2019-201`, `2021-080`, `2023-462` e `2025-167`. Ficam, e são apontadas quando pesarem no resultado.
6. **Diferença em relação à extração.** A análise prévia da extração buscava na nota inteira, com as traduções. Os números daqui podem ser um pouco menores: a China, por exemplo, passa de 133 para 126 notas no Lula III e fica em 61 no Bolsonaro. **Valem os desta etapa**, e as duas contagens não são misturadas.
7. Expressão estrangeira dentro de um trecho em português (*smart cities*) faz parte dele e fica.

### 3.3. Inconsistências conhecidas dos dados

A seção 5 de cada notebook recalcula esta lista. O agente a lê **antes** de interpretar e diz, no texto do gráfico, quando um item puder mudar a leitura.

| Inconsistência | Bolsonaro | Lula III | Cuidado |
|---|---|---|---|
| **Volume desigual** | 875 notas | 2.214 notas (2,5 vezes mais) | Entre governos, só porcentagens, taxas e médias de meses inteiros |
| **Período incompleto** | — | 2026 vai até 10/12 | Dezembro de 2026 fora de médias; 2026 nunca comparado em totais |
| **Origem diferente** | 2019 e 2020 vêm do CSV do pesquisador, sem hora, número e parágrafos | Todas do site | Análises com esses campos excluem os dois anos e dizem isso |
| **Números de nota que faltam** | 2022: 1 | 2024: 1; **2025: 41**, dos quais 20 entre 02/01 e 14/01 e 20 entre 12/06 e 18/06 | Não estavam na listagem do site. Queda de volume nesses dias pode não ser real |
| **Meses com pouquíssimas notas** | **Abril (7) e maio (3) de 2020** | — | Pode ser queda real ou falha da fonte. Não atribuir causa sem fonte |
| **Notas publicadas duas vezes** | 3 | 2 | Ficam; retirar é decisão do pesquisador |
| **Notas alteradas ou incompletas** | 8 de 2019 e 2020; em `2019-287`, `2020-141` e `2020-148` o final só existe em inglês; `2019-170` está incompleta | — | Apontar sempre que uma delas aparecer |
| **Tipos de nota com presença desigual** | Calendário de eventos: 5,9%; agrément: 0,1%; abertura de mercado: 0,2% | Calendário de eventos: 0%; agrément: 7,7%; abertura de mercado: 9,2% | **A diferença pode ser da prática de publicação, e não da política externa** |
| **Poucas notas com muitas palavras** | 5% das notas têm 43,6% das palavras | 5% têm 53,7% | Taxas por palavra vêm com o número de notas e a dispersão |
| **Conteúdo fora do corpo** | 4 notas com anexo | 96 notas com anexo | Anexos não são analisados |

> **Exemplo do risco.** No governo Bolsonaro, 676 das 705 ocorrências de *Genebra* (96%) vêm de calendários de eventos, um tipo de nota publicado só em 2019 e 2020. Sem esse cuidado, o gráfico diria que Genebra era prioridade de um governo e deixou de ser do outro. O que mudou foi o tipo de nota publicada.

### 3.4. Preparação do vocabulário

- **Modelo:** `pt_core_news_sm` (spaCy). Contam substantivos, nomes próprios, verbos, adjetivos e advérbios, pela forma básica (lema). Verbos modais (*dever*, *poder*) são medidos à parte.
- **Palavra** é a sequência de letras, com hífen interno, e a sigla com número (*G20*, *COP30*, *COVID-19*). Números, pontuação, endereços, rótulos de idioma como "(PT) (EN)" e meses abreviados em datas ("20/SET") não contam.
- **Stopwords:** a lista do spaCy descarta palavras que têm conteúdo nas notas, como *estado* (2.615 ocorrências), *área* (1.816), *apoio* (1.470), *grupo* (1.403), *conselho* (1.349), *sistema* (1.349) e *povo* (1.144). **No primeiro comando de vocabulário, o agente mostra `lemas_descartados(ITENS)` e pergunta quais devem ser mantidas.** A escolha entra em `STOPWORDS_MANTIDAS`, nos três notebooks.
- **Lemas divididos:** o modelo trata palavras com maiúscula como nomes próprios e separaria "Direitos Humanos" de "direitos humanos". `CORRECOES_DE_LEMA` junta as formas mais frequentes da mesma palavra. Nomes de países e de organizações ficam como estão. `lemas_divididos(ITENS)` mostra o que restou; o agente o consulta antes de afirmar algo sobre um termo.
- **Nos gráficos, o termo aparece na forma em que se lê** (*direitos humanos*), e não como lema (*direito humano*).
- **Países, blocos e termos** são buscados com os dicionários da extração (célula 1.3), por palavra inteira. Nome ambíguo é conferido no contexto com `concordancia([...])`.

### 3.5. Medidas

| Pergunta | Medida | Função |
|---|---|---|
| Em quantas notas aparece? | % das notas, com intervalo de confiança de 95% (Wilson) | `proporcao_de_notas` |
| Quando aparece? | % das notas de cada mês coberto por inteiro | `serie_mensal` |
| Que palavras e expressões mais aparecem? | Ocorrências por 1.000 palavras, número de notas e dispersão (DP, Gries) | `tabela_de_lemas`, `com_bigramas` |
| O que distingue um grupo de notas de outro? | G² (Dunning, 1993; Rayson e Garside, 2000) e *Log Ratio* (Hardie, 2014), conferidos também por número de notas (Egbert e Biber, 2019) | `termos_distintivos` |
| A diferença entre duas porcentagens é firme? | Diferença em pontos percentuais, com intervalo de Newcombe | `comparar_proporcoes` |
| E entre duas taxas por palavra? | Intervalo por reamostragem das notas (2.000 vezes, semente 2026) | `taxa_com_intervalo` |
| Em que sentido o termo é usado? | **Leitura dos trechos** | `concordancia`, `ler_nota` |

- A **porcentagem de notas** é a medida padrão, porque poucas declarações longas não conseguem dominá-la.
- **Temas** são listas de palavras definidas ou aprovadas pelo pesquisador **antes** de ver o resultado. Uma nota pode ter mais de um tema, e por isso as porcentagens não somam 100%.
- Uma medida nova, pedida por comando, é descrita com a fórmula em palavras e com a referência, quando houver.

### 3.6. Critérios para afirmar uma diferença

| Comparação | Só se afirma a diferença se |
|---|---|
| Porcentagens de notas | O termo aparece em pelo menos 5 notas ao todo **e** o intervalo da diferença não inclui zero |
| Palavras distintivas | Pelo menos 5 ocorrências ao todo, G² ≥ 6,63, \|*Log Ratio*\| ≥ 1 (o dobro ou mais), presença em 3 notas ou mais do grupo, G² das notas ≥ 6,63 **e** mesmo sentido nas duas contagens. Informa-se quantas resistem à correção de Bonferroni |
| Entre governos | Além disso, a diferença **se mantém sem os tipos de nota de presença desigual** (seção 3.3). Se não se mantiver, o texto diz que ela vem da prática de publicação |

- Os bancos reúnem todas as notas obtidas, e não uma amostra sorteada. Os testes servem como **régua de firmeza**: mostram se a diferença resiste às oscilações entre as notas. Não são prova de causa.
- Diferença que não passa nos critérios é descrita como "não sustentada", e não como igualdade.
- Quando há muitos testes, o texto informa quantos foram feitos.

### 3.7. Regras para as visualizações

**Cores (comandos do pesquisador de 2026-12-15)**

| O que a cor indica | Cor | Código |
|---|---|---|
| Governo **Bolsonaro** | **azul** | `#2171B5` |
| Governo **Lula III** | **vermelho** | `#D7301F` |
| **Brasil** | **verde** | `#2E9E4F` |
| **Estados Unidos** | **azul** (escuro) | `#1F3F8F` |
| **China** | **vermelho** (escuro) | `#B2182B` |
| União Europeia | amarelo, como nos *Planos Nacionais de IA* | `#EDB120` |
| **Outros países** | cor característica de cada um, escolhida na hora pelo que mais convém | entra em `COR_PAIS` |
| Temas e categorias | paleta própria, sem confusão com as anteriores | `CORES_DE_CATEGORIAS` |

1. **Azul e vermelho têm dois sentidos** (governo e país). Por isso, **governo e país não são distinguidos por cor no mesmo gráfico**. Ao comparar a China nos dois governos, a cor indica o governo e o país vai no título ou no rótulo. Ao comparar países, a cor indica o país e cada governo fica em um painel.
2. **Cor de outro país:** lembra a bandeira ou um símbolo dele, não repete nem se confunde com as que já estão no gráfico, inclusive para quem tem daltonismo, e vale dali em diante nos três notebooks. Com mais de seis países, usa-se uma cor só, com destaque para os que importam.
3. As cores identificam; não julgam. Não há cor "boa" ou "ruim".

**Construção**

4. Escolher o gráfico pela pergunta: barras para ranking, linhas ou colunas para tempo, pontos com intervalo para comparação, mapa de calor para cruzamentos. Um gráfico, uma ideia.
5. **Barras começam no zero.** Sem eixo duplo, sem efeito 3D, sem pizza com muitas fatias. Gráficos de pontos usam só círculos, na posição exata do valor. Nenhuma paleta usa rosa.
6. Título informativo, subtítulo com período e medida, eixos com nome e unidade, rótulos que se leem (letra de 9 pontos ou mais). Fonte e observações de método ficam no texto, não dentro da imagem.
7. Nada depende só da cor: há sempre rótulo direto, legenda ou forma que também identifique.
8. Rankings com 15 itens, ampliados até incluir os empatados. O corte é informado.
9. Em gráficos no tempo, meses incompletos ficam fora ou sinalizados, e os períodos com falhas (abril e maio de 2020; janeiro e junho de 2025) são marcados quando aparecerem.
10. Números no formato brasileiro: 1.234 e 12,3%.
11. **Todo gráfico é acompanhado da tabela com os valores** e é conferido visualmente depois de pronto: nada cortado, sobreposto ou ilegível.
12. Cada um é identificado como *"Visualização construída por comando do pesquisador"*.

### 3.8. Vieses e erros proibidos

- Comparar totais dos dois governos como se tivessem o mesmo volume.
- Escolher período, tema, palavra, escala ou cor para reforçar uma conclusão.
- Mostrar só o resultado que confirma a hipótese e calar sobre o que a contraria.
- Tomar **citação por importância, apoio ou crítica**: uma nota pode citar um país por um acordo, uma eleição ou um desastre.
- Tomar **ausência nas notas por ausência na política externa**: a nota é o que o Itamaraty decidiu publicar.
- Atribuir causa ("por causa do governo", "devido à pandemia") a partir de uma contagem.
- Tratar um dos governos como padrão e o outro como desvio.
- Dar à China ou à inteligência artificial mais destaque do que os dados mostram.
- Usar adjetivos de julgamento político. Descreve-se o que está nas notas.
- Apresentar conhecimento prévio do modelo como se viesse dos dados.

---

## 4. Protocolo de operação

### 4.1. Passo a passo de cada comando

1. **Ler** esta skill e o notebook em que o comando será atendido.
2. **Executar** as seções 1 a 6. Se um banco não passar na verificação, **a análise para** e o pesquisador é informado. Se um banco tiver mudado desde 15/12/2026, o notebook avisa, e as análises anteriores precisam ser refeitas e relidas.
3. **Entender o pedido:** o que medir, em quais notas, como mostrar. Perguntar só se houver duas leituras que mudem o resultado.
4. **Fixar** recorte, palavras e critérios antes de ver os números.
5. **Calcular** com as funções do notebook. Função nova entra na própria seção; se for servir aos três, entra nas células comuns dos três.
6. **Conferir** o resultado por outro caminho: refazer uma conta de modo independente e abrir ao menos cinco notas, entre as contadas e as não contadas, para ver se a medida capta o que diz captar.
7. **Construir** o gráfico e a tabela e olhar a imagem pronta.
8. **Ler as notas** que explicam o resultado, com `concordancia` e `ler_nota`.
9. **Escrever** o texto que acompanha o gráfico (seção 4.3), só depois da execução e com os valores obtidos.
10. **Registrar** o comando na tabela da seção 7 do notebook e rodar a seção 8.
11. **Informar** ao pesquisador, em poucas linhas: o que foi feito, o principal resultado, o que foi escolhido pelo agente e o que exige a decisão dele.

### 4.2. Estrutura dos notebooks

| Seção | Conteúdo |
|---|---|
| Apresentação | Do que se trata, como funciona, regras |
| 1. Configuração | 1.1 identificação do notebook (única célula que muda); 1.2 método e cores; 1.3 dicionários |
| 2. Ambiente e funções | Leitura, língua, vocabulário, busca, medidas, figuras |
| 3. Carregamento | Leitura e verificação dos bancos |
| 4. Preparação do texto | Parte em português, citações, vocabulário |
| 5. Inconsistências | Problemas conhecidos, com números atualizados |
| 6. Ambiente pronto | Conferência final e exemplos de comandos |
| **7. Análises e visualizações** | **Uma seção por comando: 7.1, 7.2, 7.3…** |
| 8. Registro de execução | Bancos, parâmetros e versões |
| 9. Síntese | Só por comando, com resultados da seção 7 |

- Análises entram **só na seção 7**, sempre no fim. **Uma seção pronta não é alterada** sem comando: correção ou variação entra como seção nova, que indica a anterior.
- Cada seção funciona sozinha depois das seções 1 a 6, sem depender de outra análise.
- O texto é claro e direto, para um leitor que não programa. Termos técnicos são explicados na primeira vez.

### 4.3. O que acompanha cada visualização

| Parte | Conteúdo |
|---|---|
| **Título e comando** | Número, título, texto do comando do pesquisador e data |
| **Método e escolhas** | O que foi medido, em quais notas e com que base; o que foi comando e o que foi escolha do agente |
| **Como ler** | O que cada eixo, cor e marca significa, com um exemplo lido do próprio gráfico |
| **Interpretação** | Primeiro **o que os números mostram**, com os valores; depois **o que podem sugerir**, sinalizado como inferência; por fim, trechos literais de notas, com identificador, data e link |
| **Fragilidades** | Inconsistências que afetam este resultado e o que poderia mudá-lo. Se nada o afeta, diz-se isso em uma linha |

A interpretação nunca é escrita antes da execução nem reaproveitada de outra versão. Se os dados ou os parâmetros mudarem, ela é relida e reescrita.

### 4.4. Pasta `resultados`

- **Nada é gravado sem comando do pesquisador.** Por padrão (`SALVAR_SAIDAS = False`), gráficos e tabelas aparecem só no notebook.
- Por comando, vão para `resultados/<Análise_Lula_III, Análise_Bolsonaro ou Análise_Comparativa>/<versão>/`, na raiz da pasta: figuras em PNG (300 dpi) e PDF, tabelas em CSV.
- Resultado anterior **nunca é sobrescrito**: muda-se a versão (`v2`, `v3`…).

### 4.5. Como apontar inconsistências e falhas de método

O agente avisa sempre que encontrar:

- **inconsistência forte nos dados:** números que não fecham, notas repetidas, períodos sem notas, texto truncado, contagem que muda sem explicação;
- **falha ou gafe metodológica**, do agente, de uma análise anterior **ou do próprio comando**: base errada, comparação injusta, palavra ambígua, tema que se sobrepõe a outro, conclusão maior do que os dados permitem.

O aviso vai **na mensagem ao pesquisador e no texto do gráfico**, com quatro informações: **o que** foi encontrado; **onde**, com as notas ou os números; **o efeito** no resultado; **a saída** proposta. Depois disso, a decisão é do pesquisador.

**Erro em análise já entregue** é informado assim que percebido, com o valor errado e o certo, e corrigido em seção nova. Nenhum erro é corrigido em silêncio.

---

## 5. Regras de qualidade e rigor acadêmico

1. **Primazia do pesquisador:** a decisão dele é a final, e o trabalho serve ao objetivo dele.
2. **Só português:** em notas com múltiplas traduções, usa-se apenas a parte em português.
3. **Fidelidade:** os bancos não são alterados, e todo trecho citado é literal.
4. **Precisão:** nenhum número é aproximado, estimado ou citado de memória. Todo valor do texto vem da célula executada.
5. **Comparação justa:** entre governos, só medidas relativas, com o mesmo método para os dois.
6. **Diferença só com critério:** nenhuma é afirmada sem passar pela seção 3.6.
7. **Leitura das notas:** nenhuma interpretação se apoia só na contagem.
8. **Cores fixas:** Bolsonaro azul, Lula III vermelho; Brasil verde, Estados Unidos azul, China vermelho.
9. **Transparência:** toda escolha está no código e no texto.
10. **Reprodutibilidade:** outra pessoa, com os mesmos bancos, chega aos mesmos números.
11. **Problemas à vista:** inconsistências, falhas e limites são ditos com clareza.
12. **Clareza e objetividade:** textos curtos, em português, sem jargão desnecessário e sem repetição.

**Antes de entregar, o agente confirma:** o notebook roda do começo ao fim sem erro; os números do texto são os da tabela; a base está informada; só a parte em português foi usada; as cores estão certas; as inconsistências que importam foram ditas; as células comuns seguem iguais nos três notebooks; os bancos não mudaram.

---

## 6. Comandos do pesquisador

Cada comando que mude **regras** de método, cor ou organização entra nesta tabela e vale para os três notebooks. Os pedidos de gráfico ficam na seção 7 de cada notebook.

| Data | Comando | Onde foi aplicado |
|---|---|---|
| 2026-12-15 | Organizar a pasta em `Governo Lula III`, `Governo Bolsonaro` e `Outros` | Seção 1.4; caminhos ajustados nos notebooks de extração e em `gerar_json.py` |
| 2026-12-15 | Criar esta skill de análise e três notebooks (Lula III, Bolsonaro e entre os dois governos), só com textos explicativos e preparo do ambiente, **sem nenhum gráfico**, à espera de comandos | Esta skill; seção 2.3 |
| 2026-12-15 | A decisão do pesquisador tem prioridade; apontar inconsistências fortes e falhas metodológicas; nenhuma distorção ou aproximação indevida | Seções 1.5, 3.8, 4.5 e 5 |
| 2026-12-15 | Cores dos países: **verde para o Brasil, azul para os Estados Unidos, vermelho para a China** e uma cor característica para outros, decidida na hora | Seção 3.7; `COR_PAIS` |
| 2026-12-15 | Cores dos governos: **azul para Bolsonaro, vermelho para Lula** | Seção 3.7; `COR_GOVERNO` |
| 2026-12-15 | Em notas com múltiplas traduções, **utilizar somente a parte em português** | Seção 3.2; seção 4 dos notebooks |
| 2026-12-16 | Criar em cada governo a pasta `Análise Brasil-China`, com a seleção das notas sobre a relação Brasil-China e os blocos temáticos, cada etapa só sob comando. Nessa pasta, o agente define os blocos, e o pesquisador os revê | Seção 1.4 e skills da pasta; exceção à seção 1.5, que pede a decisão do pesquisador antes de definir temas |
| 2026-12-21 | Reunir tudo o que se refere às notas na pasta `Notas à Imprensa/`, dentro da pasta do MRE, ao lado da nova `Concórdia Itamaraty/` | Seção 1.3; caminhos ajustados nos três notebooks e em `ferramentas.py`. "Raiz da pasta" passa a ser a raiz de `Notas à Imprensa/` |

**À espera de decisão do pesquisador**

| Questão | Como está enquanto não houver decisão |
|---|---|
| Notas sem nenhum texto em português (8 e 16) | Contam no volume; fora da base das medidas de conteúdo |
| Notas publicadas duas vezes (3 e 2) | Ficam (`RETIRAR_REPUBLICADAS = False`) |
| Palavras de conteúdo que a lista de *stopwords* descarta | Descartadas, até a escolha em `STOPWORDS_MANTIDAS` |
| Calendários de eventos, agréments e aberturas de mercado | Ficam; o efeito deles é mostrado nas comparações entre governos |
| Temas e palavras de cada tema | Nenhum definido (`CATEGORIAS_TEMATICAS` vazio) |

---

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** esta pesquisa é financiada pela FAPESP e segue o *Código de Boas Práticas Científicas* da instituição. Comparar volumes desiguais como se fossem iguais, contar traduções como conteúdo novo, confundir prática de publicação com política externa ou esconder uma falha compromete a validade dos resultados publicados. O padrão exigido é o máximo, e **a decisão final é sempre do pesquisador**.
