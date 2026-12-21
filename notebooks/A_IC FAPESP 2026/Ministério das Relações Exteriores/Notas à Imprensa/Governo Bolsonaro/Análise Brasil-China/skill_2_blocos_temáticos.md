---
name: skill_2_blocos_temáticos
description: Etapa 2 da Análise Brasil-China nas Notas à Imprensa do MRE (IC FAPESP 2026), governo Bolsonaro. Só quando o pesquisador pede, o agente lê as notas já selecionadas na etapa 1, de um ou mais anos, define de 4 a 8 blocos temáticos amplos e põe cada nota no bloco do seu assunto principal. Entrega um JSON organizado por tema e ano (título, parágrafos, data e número da nota), um relatório e a atualização do notebook geral. A seção 6 orienta a etapa 3, das análises por comando.
etapa: Análise Brasil-China, 2 de 3
versao: 1.0
data: 2026-12-16
---

# Skill 2: blocos temáticos das notas Brasil-China (MRE, governo Bolsonaro)

> **Do que trata.** As notas selecionadas na etapa 1 tratam todas de Brasil e China, mas de assuntos diferentes: uma visita presidencial, a exportação de carne, a guerra na Ucrânia. Esta skill orienta o agente a ler essas notas e a reuni-las em poucos grupos amplos, pela semelhança de assunto.

> ⚠️ **SÓ QUANDO O PESQUISADOR PEDIR.** Esta etapa é independente da primeira. Concluir a etapa 1 não autoriza o agente a começar esta, nem a adiantar blocos.

> ⚠️ **GRUPOS AMPLOS.** O pesquisador quer o macro: poucos blocos, em que as notas façam sentido juntas. Assunto específico demais fica dentro de um bloco maior.

> ⚠️ **A PALAVRA FINAL É DO PESQUISADOR.** O agente define os blocos e entrega o resultado pronto. O pesquisador renomeia, junta, divide e muda notas de lugar como quiser.

---

## 1. Contexto

### 1.1. Quando executar

- **Comandos que ativam esta skill:** *"Execute a skill 2 com as notas selecionadas de 2019 a 2022."* · *"Agrupe em blocos as notas selecionadas."* · *"Faça os blocos temáticos de 2022."*
- **Falta a etapa 1 de algum ano pedido?** O agente diz qual ano falta e pergunta se faz a etapa 1 dele ou se segue só com os anos prontos. Ele não seleciona notas por conta própria.

### 1.2. Insumos e restrições

- **Insumo único:** os arquivos `notas_brasil_china_mre(AAAA).json`, gravados nesta pasta pela etapa 1. O caso normal são os quatro anos do governo, que dão **um** JSON de blocos.
- Valem aqui a pasta, as proibições e a ordem de precedência da [`skill_1_seleção.md`](skill_1_seleção.md), seção 1.5.
- **Exceção registrada.** Pela [`skill_análise.md`](../../skill_análise.md), seção 1.5, o agente propõe os temas e espera a decisão. Aqui, por comando do pesquisador de 2026-12-16, ele julga quais grupos criar, agrupa as notas e entrega o resultado, que o pesquisador revê depois.
- **As regras são as mesmas nas pastas dos dois governos.** Mudou uma regra aqui, muda lá.

---

## 2. Objetivo e entregas

Responder: **de que assuntos tratam as notas da relação Brasil-China, e quanto cada um pesa em cada ano?**

| Entrega | Arquivo | O que traz |
|---|---|---|
| **Notas por bloco** | `blocos_brasil_china_mre(2019-2022).json` | Tema → ano → título, parágrafos, data e número da nota. É a base das análises da etapa 3 |
| **Relatório** | `Relatórios/relatorio_blocos_mre(2019-2022).md` | Quadro dos blocos, síntese, dúvidas e as notas de cada bloco, com o motivo |
| **Tabela** | `Relatórios/relatorio_blocos_mre(2019-2022).csv` | Uma linha por nota: bloco, temas secundários, palavras-chave, motivo e revisão. Abre no Excel |
| **Notebook geral** | `Análise_Brasil_China_MRE_Bolsonaro.ipynb` | A parte da etapa 2 passa a mostrar o quadro, a figura ano a ano e a lista das notas |

O quadro segue o modelo do pesquisador, do maior bloco para o menor:

| Bloco Temático | Descrição / Eixo Central | Qtd. Notas | % do Total |
|---|---|---|---|
| *(exemplo)* Comércio Exterior, Agronegócio e Economia | Exportações, regras sanitárias e disputas comerciais | 10 | 22,2% |

---

## 3. Regras dos blocos

### 3.1. O que é um bom bloco

1. **Amplo.** *Comércio Exterior, Agronegócio e Economia* é um bloco; *carne bovina* é um assunto dentro dele.
2. **Coeso.** As notas tratam de assuntos parecidos, e uma frase basta para dizer o que as une.
3. **Distinto.** Diante de uma nota, fica claro em que bloco ela entra.
4. **Nascido das notas.** O agente lê tudo antes de definir os blocos. Nenhum existe só porque está na lista de referência.

### 3.2. Blocos de referência

Vêm da imagem que o pesquisador enviou e são ponto de partida. Só um nome mudou: *Espacial* deu lugar a *Inteligência Artificial*, centro da pesquisa, e os satélites continuam no mesmo bloco. O agente pode renomear, juntar, dividir, deixar de usar ou criar outros, e explica na síntese o que mudou.

| Bloco | O que costuma reunir |
|---|---|
| Declarações Políticas, Visitas de Estado e Diplomacia Institucional | Visitas, declarações conjuntas, COSBAN, Diálogo Estratégico Global, datas e mensagens oficiais |
| Comércio Exterior, Agronegócio e Economia | Exportações, regras sanitárias, disputas e medidas comerciais |
| Cooperação Multilateral e Governança Global | Declarações do BRICS e de outros foros, quando tratam de muitos assuntos |
| Ciência, Tecnologia, Inovação e Inteligência Artificial | Inteligência artificial, governança digital, satélites (CBERS), pesquisa |
| Defesa, Segurança Internacional e Geopolítica | Guerra na Ucrânia, Oriente Médio, direito internacional humanitário |
| Transição Energética, Meio Ambiente e Mudança do Clima | Clima, energia limpa, biodiversidade |
| Infraestrutura, Investimentos e Finanças | Investimentos, financiamento, obras, Iniciativa Cinturão e Rota, moedas locais |
| Educação, Cultura e Intercâmbio Humano | Vistos, turismo, cultura, educação |

**Bloco novo** se justifica quando três ou mais notas parecidas não cabem bem em nenhum. Um caso possível é a pandemia, no governo Bolsonaro: repatriação de Wuhan e insumos para vacinas.

### 3.3. Um bloco por nota: o assunto vem antes do foro

Cada nota fica em **um bloco só**, o do seu assunto principal, e por isso os totais somam o número de notas. O que decide é do que a nota trata, e não onde ou por quem foi assinada.

| A nota trata de | Bloco | Exemplo |
|---|---|---|
| **Um assunto só**, em qualquer foro | O do assunto | Declaração do BRICS sobre inteligência artificial (`2025-260`): Ciência e Tecnologia. Declaração Brasil-China sobre o clima (`2023-134`): Clima. Declaração sobre a Ucrânia (`2025-180`): Segurança |
| **Muitos assuntos, entre os dois países** | Declarações Políticas, Visitas de Estado | `2024-567`, declaração conjunta |
| **Muitos assuntos, em grupo de países** | Cooperação Multilateral | `2025-259`, Declaração de Líderes do BRICS |
| **Dois assuntos de peso parecido** | O que motivou a publicação, **com revisão** | Pergunta-guia: por que o MRE publicou esta nota? |

**Temas secundários.** São os outros assuntos que a nota trata com conteúdo próprio, e não de passagem. Usam os nomes dos blocos criados ou os da seção 3.2, para que se possa contá-los. Uma declaração de visita presidencial costuma ter vários.

**Inteligência artificial.** É o centro da pesquisa. A ferramenta marca em `menciona_ia` toda nota que cita o termo. Se a nota tratar do assunto com conteúdo próprio, *Ciência, Tecnologia, Inovação e Inteligência Artificial* é o bloco dela ou entra nos temas secundários.

### 3.4. Quantos blocos, e de que tamanho

- **De 4 a 8 blocos.** Com poucas notas, menos podem bastar.
- **Bloco com uma ou duas notas:** juntar a um vizinho, salvo se a separação importar para a pesquisa, como no caso da inteligência artificial.
- **Bloco com mais da metade das notas:** ver se ele se divide em dois que façam sentido.

A ferramenta avisa quando um desses casos acontece. Se o agente mantiver os blocos assim, explica o porquê na síntese.

### 3.5. Mesmo tema, mesmo nome

Para comparar os governos, o mesmo tema precisa ter o mesmo nome e uma descrição compatível nas duas pastas. O arquivo de leitura mostra os blocos já usados no outro governo. Tema que só existe em um deles tem nome próprio.

### 3.6. Dúvida

O agente sempre decide. Se a nota couber em dois blocos com razões parecidas, ele justifica a escolha e escreve em `ponto_a_revisar` qual seria o outro bloco. Ela aparece na seção *Para a decisão do pesquisador*.

---

## 4. Passo a passo

### 4.1. O comando

| Passo | O que o agente faz |
|---|---|
| 1. Entender | Lê esta skill e confirma os anos. Se não foram ditos, usa todos os que já têm a etapa 1 e informa isso |
| 2. Ver o que existe | `python ferramentas.py situacao` |
| 3. Preparar | `python ferramentas.py leitura-blocos 2019 2020 2021 2022`. Cria dois arquivos provisórios e mostra onde estão: `leitura_blocos_2019-2022.md` e `blocos_2019-2022.json` |
| 4. Ler | Lê todas as notas, do começo ao fim, **antes** de definir qualquer bloco, e anota o assunto principal de cada uma. Acima de 1.200 palavras, a nota vem por partes; a inteira se abre com `python ferramentas.py ler AAAA-NNN` |
| 5. Definir os blocos | Nome e descrição de cada um, pelas seções 3.1 a 3.5 |
| 6. Distribuir | Um bloco para cada nota, com temas secundários, palavras-chave e motivo (seção 4.2) |
| 7. Rever | Lê os títulos de cada bloco em sequência: fazem sentido juntos? Alguma nota ficaria melhor em outro? |
| 8. Gravar | `python ferramentas.py gravar-blocos CAMINHO/blocos_2019-2022.json`. A ferramenta confere tudo e só então grava os arquivos e atualiza o notebook geral |
| 9. Conferir | Abre o notebook geral e o relatório e confirma a lista da seção 7 |
| 10. Informar e parar | Escreve ao pesquisador (seção 4.5). Não começa análises da etapa 3 |

Os comandos rodam de dentro desta pasta, com o Python do ambiente `.venv` chamado pelo caminho completo. Por exemplo: `"$(realpath -s ../../../../../../../.venv/bin/python)" ferramentas.py situacao`.

### 4.2. O arquivo de blocos

```json
{
  "etapa": "2, blocos temáticos",
  "anos": [2019, 2020, 2021, 2022],
  "comando_do_pesquisador": "Execute a skill 2 com as notas selecionadas de 2019 a 2022.",
  "sintese": "…",
  "blocos": [
    {"tema": "Comércio Exterior, Agronegócio e Economia", "descricao": "Exportações brasileiras, regras sanitárias e disputas comerciais com a China."}
  ],
  "notas": [
    {
      "nota": "2021-170",
      "titulo": "Nota Conjunta do Ministério das Relações Exteriores e do Ministério da Agricultura, Pecuária e Abastecimento – Retomada das Exportações Brasileiras de Carne Bovina para a China",
      "tema": "Comércio Exterior, Agronegócio e Economia",
      "temas_secundarios": [],
      "palavras_chave": ["carne bovina", "Administração-Geral de Aduanas da China"],
      "motivo": "Trata só da autorização chinesa para a volta da exportação de carne bovina.",
      "ponto_a_revisar": "",
      "decidido_por": "agente"
    }
  ]
}
```

| Campo | Como preencher |
|---|---|
| `comando_do_pesquisador` | As palavras dele, sem mudar |
| `sintese` | De 3 a 6 frases: que blocos foram criados e por quê, o que mudou em relação à referência e como os assuntos se distribuem nos anos. Sem causas nem juízo |
| `blocos` | Nome e descrição, em uma frase, do que une as notas. Sem bloco vazio |
| `tema` | O bloco da nota, com o nome igual ao da lista |
| `temas_secundarios` | Nenhum ou mais nomes de bloco ou da seção 3.2 |
| `palavras_chave` | De 2 a 5 termos tirados do texto da nota, como estão nele |
| `motivo` | Uma frase própria da nota: por que este é o assunto principal |
| `ponto_a_revisar` | Vazio, ou a dúvida da seção 3.6 |
| `decidido_por` | `agente`, ou `pesquisador` quando a decisão veio dele |

### 4.3. Mais de um JSON

| O pesquisador pede | Como fazer |
|---|---|
| **Vários anos deste governo** | Uma execução com os anos juntos, e um só JSON de blocos. É o caso normal |
| **Um ano só, ou parte dos anos** | O mesmo caminho: `blocos_brasil_china_mre(2022).json`. O notebook geral mostra o arquivo que cobre mais anos; para ver outro, `quadro_de_blocos([2022])` |
| **Os dois governos** | Uma execução em cada pasta, com os mesmos nomes de bloco (seção 3.5). A comparação é feita por comando no notebook comparativo, na raiz da pasta `Notas à Imprensa` |

### 4.4. Mudar ou refazer

| Situação | O que fazer |
|---|---|
| **O pesquisador renomeia, junta, divide ou move** | Rodar `leitura-blocos` com os mesmos anos: os blocos gravados voltam preenchidos. Mudar o que foi pedido, com `decidido_por: "pesquisador"` nas notas que ele moveu, e gravar com `--substituir` |
| **A seleção de um ano mudou** | A ferramenta avisa que os blocos ficaram desatualizados. Refazer só por comando; as notas que já tinham bloco voltam preenchidas |

O JSON guarda o primeiro comando e, em `mudancas`, cada troca posterior, com as notas que mudaram de bloco.

### 4.5. A mensagem ao pesquisador

Curta, nesta ordem: (1) o quadro dos blocos, no modelo da seção 2; (2) a síntese, em duas ou três frases; (3) o que ficou diferente da lista de referência e por quê; (4) as dúvidas, uma a uma; (5) os links do notebook geral e do relatório.

---

## 5. Estrutura do JSON

É a que o pesquisador definiu: **tema → ano → título, parágrafos, data e número da nota**. Os temas vão do maior para o menor, e as notas, da mais antiga para a mais recente.

```json
{
  "blocos": {
    "conteudo": "…", "governo": "Bolsonaro", "anos": [2019, 2020, 2021, 2022],
    "total_de_notas": 0, "total_de_blocos": 0,
    "origem": {"2019": {"arquivo": "notas_brasil_china_mre(2019).json", "sha256": "…"}},
    "skill": "skill_2_blocos_temáticos.md, versão 1.0",
    "gravado_em": "…", "comando_do_pesquisador": "…", "mudancas": [], "sintese": "…"
  },
  "temas": [
    {
      "numero": 1,
      "tema": "Comércio Exterior, Agronegócio e Economia",
      "descricao": "…",
      "total_de_notas": 0,
      "porcentagem": 0.0,
      "anos": {
        "2021": [
          {
            "titulo": "Nota Conjunta do Ministério das Relações Exteriores e do Ministério da Agricultura, Pecuária e Abastecimento – Retomada das Exportações Brasileiras de Carne Bovina para a China",
            "paragrafos": ["…"],
            "data": "15/12/2021",
            "numero_nota": "170",
            "nota": "2021-170",
            "relacao": "bilateral",
            "link": "…",
            "classificacao": {
              "temas_secundarios": [], "palavras_chave": ["…"], "motivo": "…",
              "revisao_necessaria": "Não", "ponto_a_revisar": "",
              "menciona_ia": "Não", "decidido_por": "agente"
            }
          }
        ]
      }
    }
  ]
}
```

- Título e parágrafos são iguais aos do banco, com todas as línguas da nota. Para análise, `carregar_notas()` entrega só a parte em português, como manda a `skill_análise.md`.
- Os bancos de 2019 e 2020 não trazem o número nem separam os parágrafos: neles, `numero_nota` é *(não encontrado)* e o texto vem em um parágrafo só.
- O arquivo não é editado à mão: toda mudança passa por `gravar-blocos`.

---

## 6. Etapa 3: as análises por comando

Com os blocos prontos, o pesquisador pede novas análises e figuras. Valem as regras da [`skill_análise.md`](../../skill_análise.md), com estes pontos próprios desta pasta:

1. **Onde entram.** No fim do notebook geral, na parte da etapa 3, uma seção por comando (3.1, 3.2…). Se o pesquisador quiser um notebook só para um assunto, o agente cria nesta pasta `Análise_[assunto]_MRE_Bolsonaro.ipynb`, que começa com a mesma célula de preparação do notebook geral.
2. **Os dados.** `NOTAS = carregar_notas()` traz uma linha por nota, com data, relação, bloco, temas secundários e texto em português. `buscar("termo")` mostra o termo no contexto, e `ler_nota("2021-170")`, a nota inteira.
3. **Três cuidados desta base.** As notas foram escolhidas por tratar da China: contar "China" aqui não mede quanto o MRE fala da China. São poucas notas por ano: mostrar sempre o número delas. As declarações do BRICS são muito mais longas que as outras e dominam contagens de palavras: a medida padrão é o número de notas.
4. **O que acompanha cada análise.** Título, comando e data; código, figura e tabela; *Método e escolhas*, *Como ler*, *Interpretação* e *Fragilidades*.
5. **Cores.** A do governo Bolsonaro é o azul (`#2171B5`). Países e categorias seguem a `skill_análise.md`, seção 3.7.
6. **Figuras em arquivo** só por comando, em `Relatórios/figuras/`.
7. **Se a seleção ou os blocos mudarem**, as figuras se atualizam ao rodar o notebook, mas os textos de interpretação não. O agente avisa quais precisam ser revistos.

---

## 7. Antes de entregar

O agente confirma que:

1. leu todas as notas selecionadas antes de definir os blocos;
2. criou blocos amplos, coesos e distintos, e deu a cada nota um bloco só;
3. pôs as notas de assunto único no bloco do assunto, e não no do foro;
4. registrou a inteligência artificial em toda nota que trata dela com conteúdo próprio;
5. usou os nomes de bloco do outro governo para os mesmos temas;
6. recebeu de `situacao` a resposta *"Conferência: tudo certo"*: nenhuma nota falta ou se repete, e os textos são iguais aos do banco;
7. viu o notebook geral sem erro e não começou a etapa 3.

---

## 8. Comandos e decisões do pesquisador

| Data | Comando | Onde foi aplicado |
|---|---|---|
| 2026-12-16 | Criar a etapa 2, independente da primeira e só a pedido: agrupar as notas selecionadas em blocos amplos | Toda a skill |
| 2026-12-16 | O agente julga quais grupos criar; a imagem enviada é ilustrativa e serve de base | Seções 1.2 e 3 |
| 2026-12-16 | JSON por tema e ano, com título, parágrafos, data e número da nota, a partir dos JSONs anuais da etapa 1 | Seção 5 |

**À espera de decisão**

| Questão | Como está enquanto não houver decisão |
|---|---|
| Declaração do BRICS sobre um assunto só | No bloco do assunto, e não no de Cooperação Multilateral |
| Bloco próprio para a inteligência artificial | Dentro de Ciência, Tecnologia e Inovação, com a marca `menciona_ia` em cada nota |

---

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** o bloco sai da leitura da nota inteira, e não de uma palavra do título. Uma nota no bloco errado muda a conta dos dois blocos e a conclusão que se tira deles.
