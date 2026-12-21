---
name: skill_1_seleção
description: Etapa 1 da Análise Brasil-China nas Notas à Imprensa do MRE (IC FAPESP 2026), governo Bolsonaro. Por comando do pesquisador, o agente lê nota a nota o banco de um ou mais anos (2019 a 2022), seleciona as que tratam da relação diplomática entre Brasil e China e descarta as que só citam a China de passagem. Para cada ano, entrega um JSON só com as notas selecionadas, um relatório com o Resumo das Estatísticas Gerais e um notebook. Não inicia a etapa 2 (blocos temáticos).
etapa: Análise Brasil-China, 1 de 3
versao: 1.0
data: 2026-12-16
---

# Skill 1: seleção das notas sobre a relação Brasil-China (MRE, governo Bolsonaro)

> **Do que trata.** Esta skill é a peneira. Entre todas as notas que o MRE publicou em um ano, ela separa as que tratam da relação diplomática entre Brasil e China. O pesquisador diz o ano; o agente lê, decide nota a nota, grava as selecionadas e mostra o resultado em um notebook do ano.

> ⚠️ **SÓ COM COMANDO.** O agente executa esta skill quando o pesquisador pede, e só nos anos que ele disser. Ao terminar, para. A etapa 2 (blocos temáticos) depende de outro comando.

> ⚠️ **A PALAVRA FINAL É DO PESQUISADOR.** O agente decide pelos critérios da seção 3 e marca as dúvidas. O pesquisador muda o que quiser, e a mudança fica registrada.

> ⚠️ **TRABALHO ACADÊMICO: NÃO HÁ MARGEM PARA ERRO.** Nota irrelevante que entra distorce a pesquisa; nota relevante que sai, também. Por isso toda decisão tem motivo escrito, inclusive os descartes, e toda dúvida fica à vista.

---

## 1. Contexto

### 1.1. As três etapas

| Etapa | O que faz | Quando acontece | Instruções |
|---|---|---|---|
| **1. Seleção** | Separa, em cada ano, as notas sobre a relação Brasil-China | Por comando, para um ou mais anos | **esta skill** |
| 2. Blocos temáticos | Organiza as notas selecionadas em grupos amplos de assunto | Por outro comando | [`skill_2_blocos_temáticos.md`](skill_2_blocos_temáticos.md) |
| 3. Análises | Constrói análises e figuras com essas notas | Por comando, uma de cada vez | Skill 2, seção 6, e [`skill_análise.md`](../../skill_análise.md) |

As etapas são independentes: nenhuma chama a seguinte.

### 1.2. Ficha desta pasta

| Ano | Banco, na pasta do governo | Notas | Com termo da busca | Palavras a ler |
|---|---|---|---|---|
| 2019 | `notas_mre_2019.json` | 317 | 40 | 32 mil |
| 2020 | `notas_mre_2020.json` | 172 | 14 | 10 mil |
| 2021 | `nota_mre(2021).json` | 186 | 15 | 13 mil |
| 2022 | `nota_mre(2022).json` | 200 | 18 | 17 mil |

Situação em 16/12/2026. *Com termo da busca* são as notas que o agente lê (seção 4.1), e não as selecionadas; *Palavras a ler* soma essas notas e os títulos das demais. Se a `triagem` mostrar outros números, o banco mudou: ver a seção 5.4.

Os bancos de 2019 e 2020 vêm do CSV do pesquisador: não trazem o número da nota nem separam os parágrafos. A ferramenta já trata a diferença, e a nota selecionada fica como está no banco.

**As regras desta skill são as mesmas nas pastas dos dois governos**, e os exemplos vêm dos dois. Só mudam o nome do governo, os anos, esta ficha e a nota de exemplo das seções 5.2 e 6. Sem critérios iguais, os governos não poderiam ser comparados: mudou uma regra aqui, muda lá.

### 1.3. Como a nota é identificada

Pelo identificador `AAAA-NNN`, o mesmo dos notebooks de análise do MRE. Ele numera as notas de cada ano da mais antiga para a mais recente e pode ser diferente do número oficial: a `2026-239` é a nota nº 238. Em caso de dúvida, vale o link.

### 1.4. O que há na pasta

```text
Análise Brasil-China/
├── skill_1_seleção.md                        ← esta skill
├── skill_2_blocos_temáticos.md
├── Análise_Brasil_China_MRE_Bolsonaro.ipynb  ← notebook geral: etapas 1, 2 e 3
├── ferramentas.py                            ← código de apoio: busca, confere, grava e mostra
├── Relatórios/
│
│   criados por comando do pesquisador:
├── notas_brasil_china_mre(2022).json         ← etapa 1: as notas selecionadas do ano
├── Seleção_Brasil_China_MRE_(2022).ipynb     ← etapa 1: o notebook do ano
├── blocos_brasil_china_mre(2019-2022).json   ← etapa 2: as notas por tema e ano
└── Análise_[assunto]_MRE_Bolsonaro.ipynb     ← etapa 3: análises específicas
```

### 1.5. Fontes, restrições e autoridade

- **Insumo único:** os bancos da seção 1.2, somente para leitura.
- **Onde o agente grava:** só nesta pasta. Os arquivos provisórios ficam fora do repositório.
- **É PROIBIDO**, salvo comando do pesquisador: alterar os bancos; decidir com informação de fora da nota (internet, links, anexos, conhecimento prévio do modelo); usar como insumo a análise antiga, da pasta `Análise Agente AntiGravity`.
- **Ordem de precedência:** (1) o comando atual do pesquisador; (2) os comandos registrados na seção 8; (3) as regras desta skill; (4) o julgamento do agente. Para o que não estiver aqui, vale a [`skill_análise.md`](../../skill_análise.md).

---

## 2. Objetivo e entregas

Responder, para cada nota dos anos pedidos: **ela trata da relação diplomática entre Brasil e China**, seja bilateral, seja na atuação conjunta dos dois em foros internacionais?

Cada ano pedido recebe as suas próprias entregas:

| Entrega | Arquivo | O que traz |
|---|---|---|
| **Notas selecionadas** | `notas_brasil_china_mre(AAAA).json` | Só as selecionadas, com o texto igual ao do banco, e o motivo de cada escolha |
| **Relatório** | `Relatórios/relatorio_selecao_mre(AAAA).md` | Resumo, síntese, selecionadas, dúvidas, descartadas com o motivo e método |
| **Tabela do ano inteiro** | `Relatórios/relatorio_selecao_mre(AAAA).csv` | Uma linha para cada nota do banco, com a decisão. Abre no Excel |
| **Notebook do ano** | `Seleção_Brasil_China_MRE_(AAAA).ipynb` | O resultado para ver e explorar, com a linha do tempo |
| **Notebook geral** | `Análise_Brasil_China_MRE_Bolsonaro.ipynb` | Passa a mostrar o ano na parte da etapa 1 |

O resumo segue o modelo do pesquisador:

```text
📊 Resumo das Estatísticas Gerais · MRE AAAA
• Total de Notas Analisadas no Dataset
• Total de Notas que Mencionam a China / Termos Relacionados
• Total de Notas SELECIONADAS (Relevantes para a Pesquisa)
• Total de Notas DESCARTADAS
    • Descartadas por Citação Superficial/Protocolar/Irrelevante sobre a China
    • Descartadas por Ausência Total de Menção à China
```

---

## 3. Critérios

### 3.1. As duas perguntas

Uma nota é selecionada quando a resposta às duas é **sim**:

1. **Relação.** A nota informa algo que Brasil e China fazem, negociam, assinam ou defendem juntos, ou um em relação ao outro?
2. **Peso.** Isso é o assunto da nota, ou uma parte dela com conteúdo próprio, e não um item de lista?

Quantas vezes a palavra *China* aparece não decide nada. Uma declaração do BRICS pode não escrevê-la nenhuma vez e ser uma posição assinada pelos dois países; outra pode citá-la só porque uma reunião aconteceu em uma cidade chinesa.

### 3.2. O que entra

| Código | A nota trata de | Exemplos |
|---|---|---|
| **A** | **Relação bilateral** | |
| A1 | Diálogo político e diplomático: visitas, reuniões, COSBAN, Diálogo Estratégico Global, embaixadas e consulados | `2019-141`, V COSBAN · `2024-558`, visita de Xi Jinping |
| A2 | Declarações conjuntas, atos e acordos entre os dois | `2019-268` e `2025-179`, declarações conjuntas |
| A3 | Comércio, investimento e regras sanitárias entre os dois | `2021-170`, volta da exportação de carne bovina · `2025-575`, salvaguardas chinesas |
| A4 | Pessoas, cultura, ciência, saúde e história da relação | `2020-019`, repatriação de Wuhan · `2024-366`, 50 anos de relações · `2026-367`, vistos |
| **B** | **Atuação conjunta em foro internacional** | |
| B1 | Posição assinada pelos dois em grupo restrito, como BRICS, BASIC e CELAC-China | `2022-104`, Declaração de Pequim · `2025-260`, BRICS sobre inteligência artificial |
| B2 | Iniciativa internacional lançada ou conduzida pelos dois, sozinhos ou com poucos países | `2024-454`, Grupo de Amigos da Paz · `2026-379`, direito humanitário |

No JSON, o campo `relacao` é *bilateral* para A e *em foro* para B.

### 3.3. O que sai

| Código | A China só aparece como | Exemplos |
|---|---|---|
| D1 | Item de uma lista de países | `2025-482`, países que apoiam o fundo de florestas |
| D2 | Parte de um nome, lugar ou sede | `2024-450`, "G77/China" · `2021-130`, conferência em Kunming |
| D3 | Protocolo, sem conteúdo sobre a relação | `2022-048`, pesar por acidente aéreo · `2026-005`, currículo de um embaixador |
| D4 | Dado, agenda ou logística | `2019-132`, calendário semanal de eventos · `2025-054`, escolha da sede da Cúpula do BRICS · `2026-288`, China como termo de comparação do comércio com Singapura |
| D5 | Participante de um foro amplo (G20, G77, ONU, OMC, COP, CELAC), ou a nota é fala só do Brasil | `2021-138`, declaração do G20 · `2025-161`, discurso do ministro no BRICS |
| D6 | Citação em nota sobre outro assunto ou outro país | `2023-097`, Arábia Saudita e Irã · `2026-054`, Brasil-Índia |

Se dois códigos servirem, usa-se o que melhor explica o descarte.

### 3.4. Casos de fronteira

| Caso | Regra |
|---|---|
| **BRICS** | Documento conjunto (declaração, comunicado, parceria) ou declaração da presidência: **entra** (B1). Agenda, sede, sherpas, anúncio da cúpula e notícia de reunião sem documento conjunto: **sai** (D4). Cargo no banco do BRICS: **sai** (D2, `2025-114`) |
| **CELAC** | Documento do Fórum CELAC-China: **entra** (B1, `2025-183`). Declaração da CELAC com um parágrafo sobre o fórum: **sai** (D5, `2026-097`) |
| **G20, G77, ONU, OMC, COP** | **Sai** (D5), salvo se for iniciativa dos dois países (B2) |
| **Discurso de autoridade brasileira** | **Sai** (D5). Se tiver um trecho sobre uma ação com a China, sai **com revisão** (`2025-161`) |
| **Abertura de mercado em vários países** | **Entra** (A3) se disser sobre a China mais que o nome do produto, como acordo, negociação ou valor do comércio (`2026-201`, `2026-247`). Se só disser o produto, **sai** (D1, `2026-308`). Nos dois casos, **com revisão** |
| **Morte e desastre** | Condolências: **sai** (D3). Morte de dirigente chinês, com trecho sobre a relação com o Brasil: **entra** (A4), **com revisão** (`2022-189`, `2023-497`) |
| **Embaixada e consulado** | Se for o assunto da nota: **entra** (A1), **com revisão** (`2021-118`, atentado ao Consulado da China no Rio). Posto brasileiro na China citado com vários outros: **sai** (D1, `2022-011`) |
| **Organismo internacional com sede na China** | Fundação do organismo ou adesão do Brasil a ele: **entra** (B2), **com revisão** (`2026-239`, organização para cooperação em inteligência artificial, com sede em Xangai). Cidade chinesa só como lugar de um evento: **sai** (D2) |
| **Candidato chinês a cargo internacional** | Se a nota ligar o apoio do Brasil à relação com a China: **entra** (A1, `2019-138`). Se tratar só do organismo: **sai** (D6, `2023-044`). Nos dois casos, **com revisão** |
| **Produto que vem da China** | Se a chegada for o assunto da nota, como a dos insumos de vacina: **entra** (A4), **com revisão** (`2021-011`) |
| **Hong Kong e Macau** | Contam como China. Com conteúdo próprio, **entra**, **com revisão** (`2024-271`) |
| **Taiwan** | A nota sobre o *Taipé Chinês* não trata da relação com o governo da China: **sai** (D2, `2024-337`) |
| **Nota sem texto em português** | O agente lê a língua que houver, só para decidir. Se entrar, ela fica fora das medidas de conteúdo, como manda a `skill_análise.md`, seção 3.2 |

### 3.5. Dúvida

O agente sempre decide. Se duas leituras atentas puderem chegar a decisões diferentes, ele escreve em `ponto_a_revisar` a pergunta que o pesquisador precisa responder, e a nota aparece na seção *Para a decisão do pesquisador*. A pergunta é direta: *"A nota trata de três países e dá uma frase à China. Deve ficar?"*

Revisão é para dúvida real. Marcar tudo equivale a não marcar nada.

---

## 4. Como a peneira funciona

### 4.1. A busca e os títulos

A ferramenta procura, no título e no corpo inteiro de **todas** as notas do ano, em qualquer língua:

1. **termos diretos:** China, chinês e chinesa, sino-, Pequim, Xangai, Wuhan, Xi Jinping, Wang Yi, COSBAN e CBERS;
2. **termos relacionados:** BRICS, BASIC, Amigos da Paz, G77, Novo Banco de Desenvolvimento, Hong Kong, Macau, Taiwan, Tibete, Cantão e Shenzhen.

**Por que dois níveis.** A declaração do BRICS sobre inteligência artificial (`2025-260`), central para esta pesquisa, não escreve "China" em nenhum lugar. Outros cinco documentos conjuntos do BRICS também não: `2019-177`, `2024-257`, `2025-242`, `2025-261` e `2025-262`. Uma busca só por "China" perderia os seis.

**Os títulos.** O agente lê também os títulos de todas as notas sem nenhum termo. Se um deles sugerir a relação, abre a nota.

A busca só encontra; quem decide é a leitura. **Toda nota encontrada é lida.**

### 4.2. Nota longa

A nota com até 2.500 palavras em português é lida inteira. Acima disso, o arquivo de leitura traz a abertura, os títulos internos, os trechos que citam a China, com os vizinhos, e o fim, e diz quanto foi omitido. Se os trechos não bastarem para decidir, o agente abre a nota inteira com `ler`.

### 4.3. Caso igual, decisão igual

Antes de gravar, o agente compara as decisões sobre notas parecidas: no mesmo ano, nos outros anos e no outro governo. O arquivo de leitura traz a lista do que já foi decidido. Se uma decisão antiga parecer errada, ele avisa o pesquisador e não a muda por conta própria.

---

## 5. Passo a passo

### 5.1. O comando

Exemplos: *"Execute a skill 1 nas notas do MRE de 2022."* · *"Execute a skill 1 de 2019 a 2022."*

| Passo | O que o agente faz |
|---|---|
| 1. Entender | Lê esta skill e confirma o ano. Se o ano não foi dito, pergunta. Se for do outro governo, trabalha na pasta dele |
| 2. Ver o que existe | `python ferramentas.py situacao`. Se o ano já foi feito, avisa e pergunta se é para refazer |
| 3. Buscar | `python ferramentas.py triagem 2022`. Cria dois arquivos provisórios e mostra onde estão: `leitura_2022.md` e `decisoes_2022.json` |
| 4. Ler | Lê `leitura_2022.md` do começo ao fim: cada nota e, depois, os títulos das demais. Para abrir uma nota inteira: `python ferramentas.py ler AAAA-NNN` |
| 5. Decidir | Aplica a seção 3 e preenche `decisoes_2022.json` (seção 5.2) |
| 6. Rever | Compara os casos parecidos (seção 4.3) e relê os motivos |
| 7. Gravar | `python ferramentas.py gravar-selecao CAMINHO/decisoes_2022.json`. A ferramenta confere tudo e só então grava os arquivos e atualiza os notebooks. Se faltar algo, diz o quê e não grava nada |
| 8. Conferir | Abre o notebook do ano e o relatório e confirma a lista da seção 7 |
| 9. Informar e parar | Escreve ao pesquisador (seção 5.3). Não passa à etapa 2 |

Os comandos rodam de dentro desta pasta, com o Python do ambiente `.venv` chamado pelo caminho completo. Por exemplo: `"$(realpath -s ../../../../../../../.venv/bin/python)" ferramentas.py situacao`.

**Vários anos de uma vez.** A busca aceita todos juntos: `triagem 2019 2020 2021 2022`. O agente lê e decide um ano por vez, compara os anos no passo 6 e grava todos no fim: `gravar-selecao decisoes_2019.json decisoes_2020.json …`. Cada ano continua com o seu JSON, o seu relatório e o seu notebook.

### 5.2. O arquivo de decisões

```json
{
  "etapa": "1, seleção",
  "ano": 2022,
  "comando_do_pesquisador": "Execute a skill 1 nas notas do MRE de 2022.",
  "sintese": "…",
  "notas": [
    {
      "nota": "2022-189",
      "titulo": "Falecimento do ex-Presidente da República Popular da China, Jiang Zemin",
      "decisao": "selecionada",
      "criterio": "A4",
      "tema_central": "Falecimento de Jiang Zemin e a Parceria Estratégica",
      "motivo": "Além das condolências, lembra as duas visitas de Jiang Zemin ao Brasil e a Parceria Estratégica de 1993.",
      "ponto_a_revisar": "É nota de pesar, com um parágrafo sobre a relação. Deve ficar na base Brasil-China?",
      "decidido_por": "agente"
    }
  ]
}
```

| Campo | Como preencher |
|---|---|
| `comando_do_pesquisador` | As palavras dele, sem mudar |
| `sintese` | De 3 a 6 frases sobre o que as notas selecionadas do ano mostram: assuntos, momentos, nível dos encontros. Só fatos das notas, sem causas nem juízo |
| `decisao` e `criterio` | `selecionada`, com A1 a B2, ou `descartada`, com D1 a D6 |
| `tema_central` | Só nas selecionadas. O assunto concreto em poucas palavras, e não o nome de uma categoria |
| `motivo` | Uma frase própria da nota: o que ela diz sobre a relação ou como a China aparece nela. "Citação superficial" não basta |
| `ponto_a_revisar` | Vazio, ou a pergunta da seção 3.5 |
| `decidido_por` | `agente`, ou `pesquisador` quando a decisão veio dele |

Nota achada pela leitura dos títulos é acrescentada à lista, no mesmo formato. As notas sem nenhum termo não entram no arquivo: a ferramenta as conta como *ausência total de menção à China*.

### 5.3. A mensagem ao pesquisador

Curta, nesta ordem: (1) o **Resumo das Estatísticas Gerais** de cada ano, no modelo da seção 2; (2) a síntese, em duas ou três frases; (3) as dúvidas, uma a uma, com a pergunta; (4) os links do notebook do ano e do relatório; (5) qualquer problema encontrado nos dados.

### 5.4. Mudar ou refazer

| Situação | O que fazer |
|---|---|
| **O pesquisador muda uma decisão ou responde a uma dúvida** | Rodar `triagem` do ano: as decisões gravadas voltam preenchidas. Mudar só a nota em questão, com `decidido_por: "pesquisador"`, `ponto_a_revisar` vazio e o motivo dado por ele. Escrever o novo comando, refazer a síntese e gravar com `--substituir` |
| **O banco mudou** | O mesmo caminho. Só as notas novas voltam sem decisão |
| **Já há blocos da etapa 2 com esse ano** | A ferramenta avisa que eles ficaram desatualizados. Dizer isso ao pesquisador. A etapa 2 só é refeita por comando |
| **Um critério precisa mudar** | Decisão do pesquisador. Mudar a seção 3 e `CRITERIOS`, em `ferramentas.py`, **nas pastas dos dois governos**, registrar na seção 8 e rever os anos já feitos |

O JSON guarda o primeiro comando e, em `mudancas`, cada troca posterior, com as notas que entraram e saíram.

---

## 6. Formato dos arquivos gravados

**JSON das notas selecionadas**

```json
{
  "selecao": {
    "conteudo": "Notas à Imprensa do MRE de 2022 que tratam da relação Brasil-China (etapa 1)",
    "governo": "Bolsonaro",
    "ano": 2022,
    "banco": "nota_mre(2022).json",
    "sha256_do_banco": "…",
    "periodo_do_banco": "01/01/2022 a 31/12/2022",
    "skill": "skill_1_seleção.md, versão 1.0",
    "gravado_em": "…",
    "comando_do_pesquisador": "…",
    "mudancas": [],
    "estatisticas": {"total_de_notas_analisadas": 200, "…": "…"},
    "sintese": "…"
  },
  "notas": [
    {
      "nota": "2022-189",
      "…": "todos os campos da nota, iguais aos do banco",
      "selecao": {
        "criterio": "A4", "relacao": "bilateral", "tema_central": "…", "motivo": "…",
        "revisao_necessaria": "Sim", "ponto_a_revisar": "…",
        "termos_encontrados": "China (4)", "decidido_por": "agente"
      }
    }
  ]
}
```

**Tabela CSV**, com uma linha para cada nota do ano: `nota`, `numero_nota`, `data`, `titulo`, `situacao`, `criterio`, `relacao`, `tema_central`, `motivo`, `revisao_necessaria`, `ponto_a_revisar`, `termos_encontrados`, `decidido_por` e `link`.

Esses arquivos não são editados à mão: toda mudança passa por `gravar-selecao`, que confere o conteúdo e atualiza os relatórios e os notebooks.

---

## 7. Antes de entregar

O agente confirma que:

1. leu todas as notas com algum termo da busca e todos os títulos das outras;
2. decidiu do mesmo modo os casos iguais;
3. escreveu, em cada motivo, algo que só vale para aquela nota;
4. marcou como dúvida só o que é dúvida, com uma pergunta clara;
5. recebeu de `situacao` a resposta *"Conferência: tudo certo"*: as contas fecham e os textos são iguais aos do banco;
6. viu o notebook do ano e o notebook geral sem erro;
7. não mudou os bancos, não gravou nada fora desta pasta e não começou a etapa 2.

---

## 8. Comandos e decisões do pesquisador

| Data | Comando | Onde foi aplicado |
|---|---|---|
| 2026-12-16 | Criar a etapa 1: seleção por ano, só sob comando, com um JSON das notas selecionadas, um relatório no modelo do Resumo das Estatísticas Gerais e um notebook para cada ano | Toda a skill |

**À espera de decisão**

| Questão | Como está enquanto não houver decisão |
|---|---|
| Agenda e logística do BRICS (sede, sherpas, anúncio da cúpula) | Fora (D4) |
| Discursos de autoridades brasileiras com trecho sobre a China | Fora (D5), com revisão |
| Aberturas de mercado em vários países | Caso a caso, sempre com revisão |
| Mortes de dirigentes chineses com trecho sobre a relação | Dentro (A4), com revisão |
| Hong Kong, Macau e Taiwan | Hong Kong e Macau contam como China, com revisão; Taiwan fica fora (D2) |
| Os outros casos *com revisão* da seção 3.4 | Como a tabela manda, com a pergunta no relatório |

---

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** esta pesquisa é financiada pela FAPESP e segue o *Código de Boas Práticas Científicas* da instituição. Tudo o que vem depois (blocos, figuras, conclusões) depende desta seleção. Uma decisão sem leitura, sem motivo ou com a dúvida escondida compromete o resultado inteiro.
