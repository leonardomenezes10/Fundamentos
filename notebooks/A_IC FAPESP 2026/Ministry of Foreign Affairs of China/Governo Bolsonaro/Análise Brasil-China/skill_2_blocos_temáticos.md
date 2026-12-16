---
name: skill_2_blocos_temáticos
description: Etapa 2 da Análise Brasil-China nas notas do Ministério das Relações Exteriores da China, o MFA (IC FAPESP 2026), governo Bolsonaro (2019-2022). Só quando o pesquisador pede, o agente lê em inglês as notas selecionadas na etapa 1, define de 4 a 8 blocos temáticos amplos e põe cada nota no bloco do seu assunto principal. O nome do bloco é em inglês, com o equivalente em português. Entrega um JSON organizado por tema e ano (título, parágrafos, data, id e link), um relatório e a atualização do notebook geral. A seção 6 orienta a etapa 3, das análises por comando.
etapa: Análise Brasil-China, 2 de 3
versao: 1.0
data: 2026-12-16
---

# Skill 2: blocos temáticos das notas do MFA sobre o Brasil (governo Bolsonaro, 2019-2022)

> **Do que trata.** Todas as notas da base tratam de Brasil e China, mas de assuntos diferentes: uma visita de Estado, uma cúpula do BRICS, a guerra na Ucrânia, uma mensagem de felicitações. Esta skill orienta o agente a ler essas notas e a reuni-las em poucos grupos amplos, pela semelhança de assunto.

> ⚠️ **SÓ QUANDO O PESQUISADOR PEDIR.** Esta etapa é independente da primeira. Concluir a etapa 1 não autoriza o agente a começar esta, nem a adiantar blocos.

> ⚠️ **GRUPOS AMPLOS.** O pesquisador quer o macro: poucos blocos, em que as notas façam sentido juntas. Assunto específico demais fica dentro de um bloco maior.

> ⚠️ **LEITURA EM INGLÊS.** O agente lê, classifica e cita as notas em inglês, sem traduzi-las. O nome do bloco é em inglês, com o equivalente em português ao lado. Descrições, motivos e relatório são em português.

> ⚠️ **A PALAVRA FINAL É DO PESQUISADOR.** O agente define os blocos e entrega o resultado pronto. O pesquisador renomeia, junta, divide e muda notas de lugar como quiser.

---

## 1. Contexto

### 1.1. Quando executar

- **Comandos que ativam esta skill:** *"Execute a skill 2 nas notas do MFA do governo Bolsonaro."* · *"Agrupe em blocos as notas do MFA."*
- **A etapa 1 ainda não foi feita?** O agente diz isso e pergunta se pode fazê-la antes; no MFA ela é curta, porque não há peneira de assunto. Ele não começa por conta própria.

### 1.2. Insumos e restrições

- **Insumo único:** `notas_brasil_china_mfa(2019-2022).json`, gravado nesta pasta pela etapa 1.
- Valem aqui a pasta, as proibições e a ordem de precedência da [`skill_1_seleção.md`](skill_1_seleção.md), seção 1.6.
- **Exceção registrada.** Pela [`skill_análise.md`](../../skill_análise.md), seção 3.5, o agente propõe as categorias e espera a decisão. Aqui, por comando do pesquisador de 2026-12-16, ele julga quais grupos criar, agrupa as notas e entrega o resultado, que o pesquisador revê depois.
- **As regras são as mesmas nas pastas dos dois governos.** Mudou uma regra aqui, muda lá.

---

## 2. Objetivo e entregas

Responder: **de que assuntos tratam as notas do MFA sobre o Brasil, e quanto cada um pesa em cada ano?**

| Entrega | Arquivo | O que traz |
|---|---|---|
| **Notas por bloco** | `blocos_brasil_china_mfa(2019-2022).json` | Tema → ano → título, parágrafos, data, id e link. É a base das análises da etapa 3 |
| **Relatório** | `Relatórios/relatorio_blocos_mfa(2019-2022).md` | Quadro dos blocos, síntese, dúvidas e as notas de cada bloco, com o motivo |
| **Tabela** | `Relatórios/relatorio_blocos_mfa(2019-2022).csv` | Uma linha por nota: bloco, temas secundários, palavras-chave, motivo e revisão. Abre no Excel |
| **Notebook geral** | `Análise_Brasil_China_MFA_Bolsonaro_(2019-2022).ipynb` | A parte da etapa 2 passa a mostrar o quadro, a figura ano a ano e a lista das notas |

O quadro segue o modelo do pesquisador, do maior bloco para o menor:

| Bloco Temático | Descrição / Eixo Central | Qtd. Notas | % do Total |
|---|---|---|---|
| *(exemplo)* Peace, Security and Hotspot Issues (Paz, Segurança e Crises Internacionais) | Ucrânia, Oriente Médio e reuniões de segurança do BRICS | 5 | 11,1% |

---

## 3. Regras dos blocos

### 3.1. O que é um bom bloco

1. **Amplo.** *Peace, Security and Hotspot Issues* é um bloco; a guerra na Ucrânia é um assunto dentro dele.
2. **Coeso.** As notas tratam de assuntos parecidos, e uma frase basta para dizer o que as une.
3. **Distinto.** Diante de uma nota, fica claro em que bloco ela entra.
4. **Nascido das notas.** O agente lê tudo antes de definir os blocos. O nome usa palavras que o MFA usa, e não a tradução de uma lista em português (`skill_análise.md`, seção 1.6).

### 3.2. Blocos de referência

Adaptam às notas do MFA a imagem que o pesquisador enviou e são ponto de partida. O agente pode renomear, juntar, dividir, deixar de usar ou criar outros, e explica na síntese o que mudou.

| Bloco | Em português | O que costuma reunir |
|---|---|---|
| *Head-of-State Diplomacy* | Diplomacia Presidencial e Visitas de Estado | Encontros, telefonemas e artigos em que um dos lados é chefe de Estado ou de governo |
| *Ministerial and Diplomatic Dialogue* | Diálogo entre Ministros e Diplomatas | Encontros e telefonemas entre ministros, vice-ministros, assessores e embaixadores |
| *Multilateral Cooperation and Global Governance* | Cooperação Multilateral e Governança Global | Cúpulas, reuniões e discursos do BRICS, do G20 e de outros foros |
| *Peace, Security and Hotspot Issues* | Paz, Segurança e Crises Internacionais | Ucrânia, Oriente Médio, reuniões de segurança do BRICS |
| *Culture and People-to-People Exchanges* | Cultura e Intercâmbio Humano | Eventos culturais, livros, cartas e contatos entre as sociedades |
| *Congratulations, Condolences and Protocol* | Felicitações, Condolências e Protocolo | Mensagens oficiais, recepções, chegadas e partidas, nomeações |
| *Trade, Investment and Infrastructure* | Comércio, Investimento e Infraestrutura | Quase sempre secundário, dentro de encontros e cúpulas |
| *Science, Technology and Artificial Intelligence* | Ciência, Tecnologia e Inteligência Artificial | Quase sempre secundário |
| *Climate and Green Development* | Clima e Desenvolvimento Verde | Quase sempre secundário |

**Por que separar presidentes de ministros.** Muitas notas do MFA contam um encontro: *"Wang Yi Meets with…"*, *"Xi Jinping Holds Talks with…"*. Um bloco único de visitas e reuniões reuniria cerca de metade das notas do governo Lula III e diria pouco.

**Os três últimos** só viram bloco se houver notas em que sejam o assunto principal. Nos outros casos, servem como temas secundários.

### 3.3. Um bloco por nota: o assunto vem antes do foro

Cada nota fica em **um bloco só**, o do seu assunto principal, e por isso os totais somam o número de notas.

| A nota trata de | Bloco |
|---|---|
| **Um assunto só**, em qualquer encontro ou foro, como a Ucrânia ou um evento cultural | O do assunto |
| **Muitos assuntos**, com um chefe de Estado ou de governo | *Head-of-State Diplomacy* |
| **Muitos assuntos**, entre ministros, assessores ou diplomatas | *Ministerial and Diplomatic Dialogue* |
| **Muitos assuntos**, em cúpula ou reunião de grupo | *Multilateral Cooperation and Global Governance* |
| **Só o gesto oficial**: a mensagem, a recepção, a chegada | *Congratulations, Condolences and Protocol* |
| **Dois assuntos de peso parecido** | O que motivou a publicação, **com revisão**. Pergunta-guia: por que o MFA publicou esta nota? |

**O título engana.** O telefonema de 12/10/2023 entre Wang Yi e Celso Amorim parece um diálogo geral, mas trata quase só do conflito entre Palestina e Israel: o bloco é *Peace, Security and Hotspot Issues*. Quem decide é o texto.

**Temas secundários.** São os outros assuntos que a nota trata com conteúdo próprio, e não de passagem. Usam os nomes em inglês dos blocos criados ou os da seção 3.2, para que se possa contá-los. Um encontro de presidentes costuma ter vários.

**Inteligência artificial.** É o centro da pesquisa. A ferramenta marca em `menciona_ia` toda nota que cita *artificial intelligence* ou *AI*. Se a nota tratar do assunto com conteúdo próprio, *Science, Technology and Artificial Intelligence* é o bloco dela ou entra nos temas secundários.

### 3.4. Quantos blocos, e de que tamanho

- **De 4 a 8 blocos.**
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
| 1. Entender | Lê esta skill e confirma o governo |
| 2. Ver o que existe | `python ferramentas.py situacao` |
| 3. Preparar | `python ferramentas.py leitura-blocos`. Cria dois arquivos provisórios e mostra onde estão: `leitura_blocos_2019-2022.md` e `blocos_2019-2022.json` |
| 4. Ler | Lê todas as notas, do começo ao fim, **antes** de definir qualquer bloco, e anota o assunto principal de cada uma. Acima de 1.200 palavras, a nota vem por partes; a inteira se abre com `python ferramentas.py ler ID` |
| 5. Definir os blocos | Nome em inglês, equivalente em português e descrição de cada um, pelas seções 3.1 a 3.5 |
| 6. Distribuir | Um bloco para cada nota, com temas secundários, palavras-chave e motivo (seção 4.2) |
| 7. Rever | Lê os títulos de cada bloco em sequência: fazem sentido juntos? Alguma nota ficaria melhor em outro? |
| 8. Gravar | `python ferramentas.py gravar-blocos CAMINHO/blocos_2019-2022.json`. A ferramenta confere tudo e só então grava os arquivos e atualiza o notebook geral |
| 9. Conferir | Abre o notebook geral e o relatório e confirma a lista da seção 7 |
| 10. Informar e parar | Escreve ao pesquisador (seção 4.5). Não começa análises da etapa 3 |

Os comandos rodam de dentro desta pasta, com o Python do ambiente `.venv` chamado pelo caminho completo. Por exemplo: `"$(realpath -s ../../../../../../.venv/bin/python)" ferramentas.py situacao`.

### 4.2. O arquivo de blocos

```json
{
  "etapa": "2, blocos temáticos",
  "periodo": "2019-2022",
  "comando_do_pesquisador": "Execute a skill 2 nas notas do MFA do governo Bolsonaro.",
  "sintese": "…",
  "blocos": [
    {
      "tema": "Ministerial and Diplomatic Dialogue",
      "tema_em_portugues": "Diálogo entre Ministros e Diplomatas",
      "descricao": "Encontros e telefonemas entre ministros, vice-ministros, assessores e embaixadores."
    }
  ],
  "notas": [
    {
      "id": 66,
      "titulo": "Wang Yi Holds the Third China-Brazil Foreign Ministerial-Level Comprehensive Strategic Dialogue with Foreign Minister Ernesto Araujo of Brazil",
      "tema": "Ministerial and Diplomatic Dialogue",
      "temas_secundarios": ["Trade, Investment and Infrastructure"],
      "palavras_chave": ["Belt and Road Initiative", "emerging markets"],
      "motivo": "Terceira reunião do Diálogo Estratégico entre os dois chanceleres, sobre o conjunto da relação.",
      "ponto_a_revisar": "",
      "decidido_por": "agente"
    }
  ]
}
```

| Campo | Como preencher |
|---|---|
| `comando_do_pesquisador` | As palavras dele, sem mudar |
| `sintese` | De 3 a 6 frases, em português: que blocos foram criados e por quê, o que mudou em relação à referência e como os assuntos se distribuem nos anos. Sem causas nem juízo |
| `blocos` | Nome em inglês, equivalente em português e, em uma frase em português, o que une as notas. Sem bloco vazio |
| `tema` | O bloco da nota, com o nome em inglês igual ao da lista |
| `temas_secundarios` | Nenhum ou mais nomes de bloco ou da seção 3.2, em inglês |
| `palavras_chave` | De 2 a 5 termos em inglês tirados do texto da nota, como estão nele |
| `motivo` | Uma frase própria da nota, em português: por que este é o assunto principal |
| `ponto_a_revisar` | Vazio, ou a dúvida da seção 3.6 |
| `decidido_por` | `agente`, ou `pesquisador` quando a decisão veio dele |

### 4.3. Os dois governos

Se o pesquisador pedir os dois, o agente faz uma execução em cada pasta, com os mesmos nomes de bloco (seção 3.5). A comparação é feita por comando no notebook comparativo, na raiz da pasta do MFA.

### 4.4. Mudar ou refazer

| Situação | O que fazer |
|---|---|
| **O pesquisador renomeia, junta, divide ou move** | Rodar `leitura-blocos`: os blocos gravados voltam preenchidos. Mudar o que foi pedido, com `decidido_por: "pesquisador"` nas notas que ele moveu, e gravar com `--substituir` |
| **A seleção da etapa 1 mudou** | A ferramenta avisa que os blocos ficaram desatualizados. Refazer só por comando; as notas que já tinham bloco voltam preenchidas |

O JSON guarda o primeiro comando e, em `mudancas`, cada troca posterior, com as notas que mudaram de bloco.

### 4.5. A mensagem ao pesquisador

Curta, nesta ordem: (1) o quadro dos blocos, no modelo da seção 2; (2) a síntese, em duas ou três frases; (3) o que ficou diferente da lista de referência e por quê; (4) as dúvidas, uma a uma; (5) os links do notebook geral e do relatório.

---

## 5. Estrutura do JSON

É a que o pesquisador definiu, adaptada ao MFA: **tema → ano → título, parágrafos, data e, no lugar do número, id e link**. Os temas vão do maior para o menor, e as notas, da mais antiga para a mais recente.

```json
{
  "blocos": {
    "conteudo": "…", "governo": "Bolsonaro", "anos": [2019, 2020, 2021, 2022], "idioma": "inglês (nada é traduzido)",
    "total_de_notas": 0, "total_de_blocos": 0,
    "origem": {"arquivo": "notas_brasil_china_mfa(2019-2022).json", "sha256": "…"},
    "skill": "skill_2_blocos_temáticos.md, versão 1.0",
    "gravado_em": "…", "comando_do_pesquisador": "…", "mudancas": [], "sintese": "…"
  },
  "temas": [
    {
      "numero": 1,
      "tema": "Ministerial and Diplomatic Dialogue",
      "tema_em_portugues": "Diálogo entre Ministros e Diplomatas",
      "descricao": "…",
      "total_de_notas": 0,
      "porcentagem": 0.0,
      "anos": {
        "2019": [
          {
            "titulo": "Wang Yi Holds the Third China-Brazil Foreign Ministerial-Level Comprehensive Strategic Dialogue with Foreign Minister Ernesto Araujo of Brazil",
            "paragrafos": ["…"],
            "data": "July 26, 2019",
            "id": 66,
            "link": "…",
            "classificacao": {
              "temas_secundarios": ["…"], "palavras_chave": ["…"], "motivo": "…",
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

- Título, parágrafos e data são iguais aos do banco, em inglês. Nos relatórios e notebooks, a data aparece como dia/mês/ano.
- O arquivo não é editado à mão: toda mudança passa por `gravar-blocos`.

---

## 6. Etapa 3: as análises por comando

Com os blocos prontos, o pesquisador pede novas análises e figuras. Valem as regras da [`skill_análise.md`](../../skill_análise.md), com estes pontos próprios desta pasta:

1. **Onde entram.** No fim do notebook geral, na parte da etapa 3, uma seção por comando (3.1, 3.2…). Se o pesquisador quiser um notebook só para um assunto, o agente cria nesta pasta `Análise_[assunto]_MFA_Bolsonaro.ipynb`, que começa com a mesma célula de preparação do notebook geral.
2. **Os dados.** `NOTAS = carregar_notas()` traz uma linha por nota, com data, bloco, temas secundários e texto em inglês. `buscar("termo")` mostra o termo no contexto, e `ler_nota(66)`, a nota inteira.
3. **Três cuidados desta base.** Quem fala é o MFA: escrever *"o MFA afirma que…"*, também quando a nota relata a fala de um brasileiro. *Brazil* e *Brazilian* contam juntos. São poucas notas por ano, e o BRICS pesa muito: mostrar sempre o número de notas e dizer quando o resultado depender do BRICS.
4. **Língua.** Em inglês, só o que vem das notas: termos, nomes de bloco e citações. Títulos, eixos e textos, em português.
5. **O que acompanha cada análise.** Título, comando e data; código, figura e tabela; *Método e escolhas*, *Como ler*, *Interpretação* e *Fragilidades*.
6. **Cores.** A do governo Bolsonaro é o azul (`#2171B5`). Países e categorias seguem a `skill_análise.md`, seção 3.8.
7. **Figuras em arquivo** só por comando, em `Relatórios/figuras/`.
8. **Se a seleção ou os blocos mudarem**, as figuras se atualizam ao rodar o notebook, mas os textos de interpretação não. O agente avisa quais precisam ser revistos.

---

## 7. Antes de entregar

O agente confirma que:

1. leu todas as notas em inglês antes de definir os blocos;
2. criou blocos amplos, coesos e distintos, com nomes em inglês tirados do vocabulário das notas, e deu a cada nota um bloco só;
3. decidiu pelo texto, e não pelo título;
4. registrou a inteligência artificial em toda nota que trata dela com conteúdo próprio;
5. usou os nomes de bloco do outro governo para os mesmos temas;
6. recebeu de `situacao` a resposta *"Conferência: tudo certo"*: nenhuma nota falta ou se repete, e os textos são iguais aos do banco;
7. viu o notebook geral sem erro e não começou a etapa 3.

---

## 8. Comandos e decisões do pesquisador

| Data | Comando | Onde foi aplicado |
|---|---|---|
| 2026-12-16 | Criar a etapa 2, independente da primeira e só a pedido: agrupar as notas do MFA em blocos amplos | Toda a skill |
| 2026-12-16 | O agente julga quais grupos criar; a imagem enviada é ilustrativa e serve de base | Seções 1.2 e 3 |
| 2026-12-16 | JSON por tema e ano, adaptado ao MFA: em inglês e sem número de nota | Seção 5 |

**À espera de decisão**

| Questão | Como está enquanto não houver decisão |
|---|---|
| Encontros de presidentes e de ministros | Em dois blocos separados |
| Bloco próprio para a inteligência artificial | Só se houver notas em que ela seja o assunto principal. A marca `menciona_ia` está em todas |

---

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** o bloco sai da leitura da nota inteira, e não de uma palavra do título. Uma nota no bloco errado muda a conta dos dois blocos e a conclusão que se tira deles.
