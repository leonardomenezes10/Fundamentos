---
name: skill_1_seleção
description: Etapa 1 da Análise Brasil-China nas notas do Ministério das Relações Exteriores da China, o MFA (IC FAPESP 2026), governo Bolsonaro (2019-2022). As notas já tratam de Brasil e China, e por isso não há peneira de assunto. Por comando do pesquisador, o agente reúne as notas do período, retira as de conteúdo repetido, aponta as que não citam o Brasil e entrega um JSON único, um relatório com o Resumo das Estatísticas Gerais e a atualização do notebook geral. O conteúdo fica em inglês, sem tradução. Não inicia a etapa 2 (blocos temáticos).
etapa: Análise Brasil-China, 1 de 3
versao: 1.0
data: 2026-12-16
---

# Skill 1: seleção das notas do MFA sobre o Brasil (governo Bolsonaro, 2019-2022)

> **Do que trata.** O MFA reúne em uma página do seu site as notas sobre o Brasil, e todas já foram extraídas. Esta skill prepara a base da análise: diz quantas notas há, retira as de conteúdo repetido, aponta os casos que pedem a atenção do pesquisador e grava o conjunto que segue para os blocos temáticos.

> ⚠️ **SEM PENEIRA DE ASSUNTO.** As notas já tratam de Brasil e China. O agente não retira uma nota por achá-la pouco importante: só o pesquisador retira uma nota que não seja repetida.

> ⚠️ **SÓ COM COMANDO.** O agente executa esta skill quando o pesquisador pede e, ao terminar, para. A etapa 2 (blocos temáticos) depende de outro comando.

> ⚠️ **O CONTEÚDO FICA EM INGLÊS.** Título e texto das notas são gravados como o MFA os publicou, sem tradução. Motivos, relatório e mensagens são em português.

---

## 1. Contexto

### 1.1. As três etapas

| Etapa | O que faz | Quando acontece | Instruções |
|---|---|---|---|
| **1. Seleção** | Reúne as notas que entram na análise | Por comando | **esta skill** |
| 2. Blocos temáticos | Organiza essas notas em grupos amplos de assunto | Por outro comando | [`skill_2_blocos_temáticos.md`](skill_2_blocos_temáticos.md) |
| 3. Análises | Constrói análises e figuras com essas notas | Por comando, uma de cada vez | Skill 2, seção 6, e [`skill_análise.md`](../../skill_análise.md) |

As etapas são independentes: nenhuma chama a seguinte.

### 1.2. O que muda em relação ao MRE

| | Notas do MRE | Notas do MFA |
|---|---|---|
| **Assunto** | Toda a política externa brasileira: é preciso separar o que trata da China | Já são Brasil e China: só é preciso organizar |
| **Língua** | Português | Inglês, sem tradução |
| **Arquivos** | Um banco por ano, seleção ano a ano | Um banco por governo, seleção geral |
| **Identificação** | Identificador `AAAA-NNN` e número da nota | `id` do banco, data e link. Não há número |
| **Notebooks** | Um por ano e o geral | Só o geral |

### 1.3. Ficha desta pasta

| | Governo Bolsonaro |
|---|---|
| **Banco**, na pasta do governo | `nota_mfa(2019-2022).json` |
| **Notas no banco** | 71, de 01/01/2019 a 31/12/2022 |
| **Conteúdo repetido** | 1: a nota de id 25 repete a 24 |
| **Sem *Brazil* nem *Brazilian*** | 3: ids 3, 11 e 34 |
| **Entram na análise** | 70, salvo novo comando (2019: 31 · 2020: 9 · 2021: 9 · 2022: 21) |

Situação em 16/12/2026, antes de qualquer execução. Se a `triagem` mostrar outros números, o banco mudou: ver a seção 4.4.

**As regras desta skill são as mesmas nas pastas dos dois governos.** Só mudam o nome do governo, os anos, esta ficha e as notas de exemplo. Mudou uma regra aqui, muda lá.

### 1.4. Como a nota é identificada

Pelo `id` do banco (1 é a mais recente), sempre com a data. **Os `id` se repetem entre os governos:** a nota 34 de um banco não é a 34 do outro. Se o banco for refeito, os `id` podem mudar; nesse caso, vale o link.

### 1.5. O que há na pasta

```text
Análise Brasil-China/
├── skill_1_seleção.md                                    ← esta skill
├── skill_2_blocos_temáticos.md
├── Análise_Brasil_China_MFA_Bolsonaro_(2019-2022).ipynb  ← notebook geral: etapas 1, 2 e 3
├── ferramentas.py                                        ← código de apoio: confere, grava e mostra
├── Relatórios/
│
│   criados por comando do pesquisador:
├── notas_brasil_china_mfa(2019-2022).json                ← etapa 1: as notas que entram na análise
├── blocos_brasil_china_mfa(2019-2022).json               ← etapa 2: as notas por tema e ano
└── Análise_[assunto]_MFA_Bolsonaro.ipynb                 ← etapa 3: análises específicas
```

### 1.6. Fontes, restrições e autoridade

- **Insumo único:** o banco da seção 1.3, somente para leitura.
- **Onde o agente grava:** só nesta pasta. Os arquivos provisórios ficam fora do repositório.
- **É PROIBIDO**, salvo comando do pesquisador: alterar o banco; traduzir ou corrigir o texto das notas; acessar o site do MFA ou usar outra fonte; usar resultados das pastas do MRE.
- **Ordem de precedência:** (1) o comando atual do pesquisador; (2) os comandos registrados na seção 7; (3) as regras desta skill; (4) o julgamento do agente. Para o que não estiver aqui, vale a [`skill_análise.md`](../../skill_análise.md).

---

## 2. Objetivo e entregas

Responder: **quais notas do MFA, neste período, formam a base da análise Brasil-China?**

| Entrega | Arquivo | O que traz |
|---|---|---|
| **Notas selecionadas** | `notas_brasil_china_mfa(2019-2022).json` | As notas que entram, com o texto igual ao do banco e as marcas da seção 3.4 |
| **Relatório** | `Relatórios/relatorio_selecao_mfa(2019-2022).md` | Resumo, casos para a decisão do pesquisador, lista das notas e método |
| **Tabela** | `Relatórios/relatorio_selecao_mfa(2019-2022).csv` | Uma linha para cada nota do banco, com a decisão. Abre no Excel |
| **Notebook geral** | `Análise_Brasil_China_MFA_Bolsonaro_(2019-2022).ipynb` | A parte da etapa 1 passa a mostrar o resumo, as notas no tempo, as dúvidas e a lista |

O resumo adapta ao MFA o *Resumo das Estatísticas Gerais* do pesquisador:

```text
📊 Resumo das Estatísticas Gerais · MFA 2019-2022
• Total de Notas Analisadas no Dataset
• Total de Notas que Mencionam o Brasil (Brazil/Brazilian)
• Total de Notas SELECIONADAS (Relevantes para a Pesquisa)
• Total de Notas DESCARTADAS
    • Descartadas por Conteúdo Repetido
    • Retiradas por Comando do Pesquisador
```

---

## 3. Regras da seleção

### 3.1. Entram todas, com uma exceção

Toda nota do banco entra na análise, menos a que repete o conteúdo de outra.

### 3.2. Conteúdo repetido

Duas notas com o mesmo corpo contam como uma, mesmo que o título ou a data mudem. Fica a primeira do banco e sai a outra, por comando do pesquisador de 2026-12-15 (`skill_análise.md`, seção 3.1). A ferramenta encontra as repetidas. Notas só parecidas não são repetidas e ficam.

### 3.3. Nota que não traz *Brazil* nem *Brazilian*

O agente lê a nota. Ela **entra** e leva uma pergunta em `ponto_a_revisar`, até o pesquisador confirmar.

| O que a nota traz | O que escrever na pergunta |
|---|---|
| Reunião de que o Brasil participa (BRICS, G20) ou realizada no Brasil | Dizer qual é a ligação e perguntar se fica |
| Outro país ou assunto, sem ligação clara com o Brasil, como um telefonema com o chanceler do Peru | Dizer do que trata e sugerir a retirada |

### 3.4. O que a ferramenta marca em cada nota

| Marca | Para que serve |
|---|---|
| `cita_o_brasil` | Saber se *Brazil* ou *Brazilian* aparece no título ou no texto |
| `brics_no_titulo` | Separar, nas análises, as notas de encontros do BRICS |
| `mencoes_a_ia` | Contar *artificial intelligence* e *AI*, centro da pesquisa |

### 3.5. Quem retira uma nota

Só o pesquisador, com o motivo dele registrado. Se o agente achar que uma nota não deveria estar na base, diz isso em `ponto_a_revisar` e a mantém.

---

## 4. Passo a passo

### 4.1. O comando

Exemplo: *"Execute a skill 1 nas notas do MFA do governo Bolsonaro."*

| Passo | O que o agente faz |
|---|---|
| 1. Entender | Lê esta skill e confirma o governo. Se o pedido for para os dois, faz um de cada vez, cada um na sua pasta |
| 2. Ver o que existe | `python ferramentas.py situacao`. Se a etapa 1 já foi feita, avisa e pergunta se é para refazer |
| 3. Preparar | `python ferramentas.py triagem`. Cria dois arquivos provisórios e mostra onde estão: `leitura_2019-2022.md`, com os casos a conferir, e `decisoes_2019-2022.json` |
| 4. Ler e decidir | Lê cada caso e preenche o arquivo de decisões (seção 4.2). Para abrir outra nota: `python ferramentas.py ler ID` |
| 5. Gravar | `python ferramentas.py gravar-selecao CAMINHO/decisoes_2019-2022.json`. A ferramenta confere tudo e só então grava os arquivos e atualiza o notebook. Se faltar algo, diz o quê e não grava nada |
| 6. Conferir | Abre o notebook geral e o relatório e confirma a lista da seção 6 |
| 7. Informar e parar | Escreve ao pesquisador (seção 4.3). Não passa à etapa 2 |

Os comandos rodam de dentro desta pasta, com o Python do ambiente `.venv` chamado pelo caminho completo. Por exemplo: `"$(realpath -s ../../../../../../.venv/bin/python)" ferramentas.py situacao`.

### 4.2. O arquivo de decisões

Traz só os casos a conferir. As outras notas entram sem precisar de decisão.

```json
{
  "etapa": "1, seleção",
  "periodo": "2019-2022",
  "comando_do_pesquisador": "Execute a skill 1 nas notas do MFA do governo Bolsonaro.",
  "notas": [
    {
      "id": 25,
      "titulo": "Wang Yi Meets with Brazilian Foreign Minister Carlos Alberto Franco França via Video Link",
      "decisao": "descartada",
      "motivo": "Conteúdo repetido: o texto é igual ao da nota de id 24.",
      "ponto_a_revisar": "",
      "decidido_por": "agente"
    },
    {
      "id": 34,
      "titulo": "Wang Yi Speaks with Peruvian Foreign Minister Mario Lopez on the Phone",
      "decisao": "selecionada",
      "motivo": "Telefonema entre Wang Yi e o chanceler do Peru, publicado na página do Brasil.",
      "ponto_a_revisar": "A nota trata da relação entre China e Peru e não cita o Brasil. Sugiro retirar. Deve sair?",
      "decidido_por": "agente"
    }
  ]
}
```

| Campo | Como preencher |
|---|---|
| `comando_do_pesquisador` | As palavras dele, sem mudar |
| `decisao` | `selecionada` ou `descartada` |
| `motivo` | Uma frase, em português, com a ligação da nota com o Brasil ou a razão da retirada |
| `ponto_a_revisar` | A pergunta ao pesquisador, obrigatória na nota sem *Brazil* nem *Brazilian* até ele confirmar |
| `decidido_por` | `agente`, ou `pesquisador` quando a decisão veio dele |

### 4.3. A mensagem ao pesquisador

Curta, nesta ordem: (1) o **Resumo das Estatísticas Gerais**; (2) a nota repetida que saiu; (3) as notas sem *Brazil* nem *Brazilian*, uma a uma, com a pergunta; (4) os links do notebook geral e do relatório; (5) qualquer problema encontrado nos dados.

### 4.4. Mudar ou refazer

| Situação | O que fazer |
|---|---|
| **O pesquisador retira, devolve ou confirma uma nota** | Rodar `triagem`: as decisões gravadas voltam preenchidas. Mudar a nota em questão, ou acrescentá-la à lista se não estiver lá, com `decidido_por: "pesquisador"`, `ponto_a_revisar` vazio e o motivo dado por ele. Gravar com `--substituir` |
| **O banco mudou** | O mesmo caminho: a ferramenta separa de novo os casos a conferir |
| **Já há blocos da etapa 2** | A ferramenta avisa que eles ficaram desatualizados. Dizer isso ao pesquisador. A etapa 2 só é refeita por comando |

O JSON guarda o primeiro comando e, em `mudancas`, cada troca posterior, com as notas que entraram e saíram.

---

## 5. Formato do JSON gravado

```json
{
  "selecao": {
    "conteudo": "Notas do MFA da China sobre o Brasil, 2019-2022, que entram na análise Brasil-China (etapa 1)",
    "governo": "Bolsonaro", "periodo": "2019-2022", "idioma": "inglês (nada é traduzido)",
    "banco": "nota_mfa(2019-2022).json", "sha256_do_banco": "…", "periodo_do_banco": "…",
    "skill": "skill_1_seleção.md, versão 1.0",
    "gravado_em": "…", "comando_do_pesquisador": "…", "mudancas": [],
    "estatisticas": {"total_de_notas_analisadas": 71, "…": "…"}
  },
  "notas": [
    {
      "id": 66,
      "…": "todos os campos da nota, iguais aos do banco",
      "selecao": {
        "ano": 2019, "motivo": "Nota da página do Brasil no site do MFA",
        "revisao_necessaria": "Não", "ponto_a_revisar": "",
        "cita_o_brasil": "Sim", "brics_no_titulo": "Não", "mencoes_a_ia": 0, "decidido_por": ""
      }
    }
  ]
}
```

Os arquivos não são editados à mão: toda mudança passa por `gravar-selecao`, que confere o conteúdo e atualiza o relatório e o notebook.

---

## 6. Antes de entregar

O agente confirma que:

1. leu cada nota sem *Brazil* nem *Brazilian* e escreveu uma pergunta clara para ela;
2. não retirou nenhuma nota além das repetidas, salvo por comando;
3. não traduziu nem mudou o texto das notas;
4. recebeu de `situacao` a resposta *"Conferência: tudo certo"*: as contas fecham e os textos são iguais aos do banco;
5. viu o notebook geral sem erro, não gravou nada fora desta pasta e não começou a etapa 2.

---

## 7. Comandos e decisões do pesquisador

| Data | Comando | Onde foi aplicado |
|---|---|---|
| 2026-12-15 | Desconsiderar na análise as notas que repetem o conteúdo de outra | Seção 3.2 |
| 2026-12-16 | Criar a etapa 1, só sob comando, adaptada ao MFA: notas em inglês, que já tratam de Brasil e China, sem número, vistas em conjunto e não ano a ano | Toda a skill |

**À espera de decisão**

| Questão | Como está enquanto não houver decisão |
|---|---|
| Notas que não trazem *Brazil* nem *Brazilian* | Entram, com revisão |

---

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** esta pesquisa é financiada pela FAPESP e segue o *Código de Boas Práticas Científicas* da instituição. Quem fala nestas notas é o MFA. Retirar, traduzir ou corrigir um texto sem comando mudaria o que a chancelaria chinesa decidiu publicar.
