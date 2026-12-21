---
name: skill_extração_concórdia
description: Coleta dos atos internacionais do Portal Concórdia, do Itamaraty (IC FAPESP 2026). Instrui a criação e o funcionamento de um único notebook, Extração_Concórdia.ipynb, com duas extrações, a do governo Lula III (2023-2026) e a do governo Bolsonaro (2019-2022), cada uma do governo inteiro, sem recorte por ano. De cada ato, extrai de forma integral título, partes (países, blocos, organizações), data de celebração, status, links dos PDFs em todos os idiomas (português primeiro) e toda a seção Identificação. O que o portal não informa é gravado como "não informado". Cada extração abastece o seu banco de dados, atos_concordia(2023-2026).json e atos_concordia(2019-2022).json, que são a base das análises desta pasta. Não produz relatório.
etapa: 01
versao: 1.1
data: 2026-12-21
---

# Skill de Extração — Atos Internacionais do Portal Concórdia (Etapa 01)

> **Do que trata esta skill.** Ela instrui a **criação e o funcionamento do notebook de coleta** `Extração_Concórdia.ipynb`, na pasta `notebooks/A_IC FAPESP 2026/Ministério das Relações Exteriores/Concórdia Itamaraty/`. O notebook lê os atos internacionais publicados no Portal Concórdia (<https://concordia.itamaraty.gov.br/>) e, com o que extrai, **abastece dois bancos de dados em JSON**, um por governo. Esses dois arquivos são a base de todas as análises da pesquisa que usam esta pasta.

```text
Portal Concórdia ──► Extração_Concórdia.ipynb ──┬─► extração Lula III  (2023–2026) ──► atos_concordia(2023-2026).json ──┐
                                                │                                                                       ├─► análises da pesquisa
                                                └─► extração Bolsonaro (2019–2022) ──► atos_concordia(2019-2022).json ──┘
```

> ⚠️ **O COMANDO DO PESQUISADOR É A DECISÃO FINAL.** Ele prevalece sobre qualquer regra desta skill e sobre qualquer julgamento do agente. Os comandos já dados estão na seção 2; um comando novo prevalece inclusive sobre eles. O agente não reinterpreta, não "melhora" e não deixa de cumprir um comando por achar outra solução mais adequada. Se enxergar um risco, cumpre e menciona o risco em uma linha.

> ⚠️ **EXTRAÇÃO INTEGRAL E FIEL.** A coleta percorre **todas as páginas** da lista de cada governo, **entra em todos os atos** e copia o conteúdo como está no portal. Nenhum ato fica de fora, e nada é resumido, cortado, corrigido, traduzido ou deduzido. Cada ato só entra no banco depois de o texto extraído ser comparado com o da página (seção 4.4), e a extração só é dada como concluída quando não falta nenhum ato do período.

> ⚠️ **O QUE NÃO FOR ENCONTRADO APARECE COMO `não informado`.** Todo campo que o portal não traz é gravado no JSON com o texto exato `não informado`. Nenhum campo fica vazio, e nenhum é preenchido por dedução. Página que não carregou não é "não informado": é uma falha, e a coleta tenta de novo (seções 4.3 e 4.6).

> **Aplicação obrigatória.** Toda coleta do Concórdia feita nesta pasta segue esta skill. Antes de criar, alterar ou executar o notebook, o agente a lê por inteiro.

---

## 1. Contexto

### 1.1. A pesquisa e o corpus

Esta skill integra o projeto de Iniciação Científica *"As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência Artificial"* (FAPESP, Processo nº 2026/04597-1). O Concórdia é o sistema oficial do Ministério das Relações Exteriores (MRE) para o registro, o acompanhamento e a publicidade dos atos internacionais do Brasil, administrado pela Divisão de Atos Internacionais (DAI). As Notas à Imprensa mostram o que o Itamaraty diz; os atos do Concórdia mostram **o que o Brasil assinou, com quem, quando e em que situação cada compromisso está**. Reunidos por governo, permitem situar os atos com a China, e os de tecnologia e inteligência artificial, no conjunto da política externa de cada período.

Uma falha de coleta (ato faltando, campo trocado, ato repetido) passa para todas as etapas seguintes e compromete a validade dos resultados.

### 1.2. Rigor acadêmico e metodológico

- O procedimento é **reprodutível**: outra pessoa que rode o mesmo notebook, com a mesma configuração, sobre o mesmo estado do portal, chega ao mesmo banco.
- O procedimento é **auditável**: cada ato guarda o Nº de Série e o link da sua página no portal, e o banco registra quando e em que condições foi coletado.
- Toda escolha (seletores, limites de repetição, dicionários, recortes) fica **visível no código** e **descrita em texto** no notebook.
- Se um **comando** for ambíguo, contraditório ou não estiver coberto por esta skill, o agente **para e pergunta**. Dúvidas técnicas sobre o **portal** (um seletor que mudou, um tipo novo de quadro) são resolvidas pelo agente, com registro no notebook e na mensagem final.

### 1.3. Restrição de ambiente e de fontes

- **Pasta de atuação exclusiva:** `notebooks/A_IC FAPESP 2026/Ministério das Relações Exteriores/Concórdia Itamaraty/`. O notebook não roda fora dela.
- **Fonte única:** o Portal Concórdia. A pasta vizinha `Notas à Imprensa/` tem skill, bancos e notebooks próprios, que **não são insumo** desta coleta e não são alterados por ela.
- **É PROIBIDO**, salvo comando expresso do pesquisador:
  - completar, corrigir ou datar atos com outras fontes: Diário Oficial, Notas à Imprensa, versões antigas do Concórdia, sites de outros governos ou o conhecimento prévio do modelo;
  - baixar, abrir ou transcrever os PDFs: registra-se o **link** de cada um;
  - criar, alterar ou apagar arquivos fora desta pasta. Arquivos temporários ficam fora do repositório.

### 1.4. Posição desta skill no fluxo de trabalho

| Etapa | Função | Onde |
|---|---|---|
| **01** | **Coleta integral dos atos de cada governo para os dois bancos `.json` + análise prévia de cada banco, feita a partir do arquivo gravado** | **esta skill**, no `Extração_Concórdia.ipynb` |
| 02 | Análises da pesquisa com os dois bancos, por comandos do pesquisador | skill e notebooks próprios, a criar por comando |

A análise prévia (seção 6.3) é **descritiva**: conhece cada banco e confere a coleta. Não compara governos nem interpreta resultados; isso fica para a Etapa 02. Cada etapa só começa por comando próprio: terminar uma não autoriza começar a outra.

### 1.5. Autoridade do pesquisador e autonomia do agente

Ordem de precedência, da mais forte para a mais fraca:

1. **o comando atual do pesquisador;**
2. **os comandos registrados na seção 2;**
3. as demais regras desta skill;
4. o julgamento do agente, só no que os itens anteriores não definem.

Toda decisão do agente vale igualmente para todos os atos e para os dois governos, fica registrada no notebook e é informada na mensagem final.

---

## 2. Comandos do pesquisador para este corpus

### 2.1. Governos registrados

Um notebook com duas extrações; **um banco de dados por governo, com o governo inteiro, sem recorte por ano**.

| Governo | Espaço amostral | Datas de celebração incluídas | Banco de dados | Notebook | Registro |
|---|---|---|---|---|---|
| Lula III | 2023–2026, inteiro | 01/01/2023 a 31/12/2026 | `atos_concordia(2023-2026).json` | `Extração_Concórdia.ipynb`, seção 4 | Comando de 2026-12-21 |
| Bolsonaro | 2019–2022, inteiro | 01/01/2019 a 31/12/2022 | `atos_concordia(2019-2022).json` | `Extração_Concórdia.ipynb`, seção 5 | Comando de 2026-12-21 |

- **Lula III, governo em curso.** Uma coleta feita antes de 31/12/2026 cobre só até a data da coleta e é registrada como `cobertura = "parcial"`. Completar depois é feito por comando, no modo `"atualizar"` (seção 4.7).
- **Lula III, fim do mandato.** O mandato termina em 5/1/2027 (EC nº 111/2021). Os atos de 1º a 4/1/2027 ficam fora do espaço amostral, salvo comando.
- **Todos os atos, de todos os países.** O critério é só a data. Atos sem relação com a China ou com inteligência artificial entram do mesmo modo.
- **Como acrescentar um governo.** Por comando do pesquisador, com uma linha nova nesta tabela, uma entrada em `GOVERNOS`, uma cor em `COR_DO_GOVERNO` (seção 6.2) e uma seção de extração no notebook, cujo número vai no campo `secao` da entrada. O banco segue o padrão `atos_concordia(<ano inicial>-<ano final>).json`.

### 2.2. Comandos que valem para as duas extrações

| Comando do pesquisador | Aplicação |
|---|---|
| Seguir os moldes da skill de extração das Notas à Imprensa, com as alterações pedidas para o Concórdia | Toda a skill; diferenças na seção 4.9 |
| Extrair cada governo **inteiro**, sem recorte por ano | Seções 2.1 e 4.5 |
| Extrair de cada ato: **título**; **parte com quem foi assinado** (países, blocos, organizações); **quando foi celebrado**; **status**; **link do PDF** | Seção 4.3 |
| No link do PDF, **priorizar o português**; se houver mais de um idioma, gravar **todos os links** | Seção 4.3 |
| **Por agora, só o link do PDF.** O texto dos atos não é extraído | Seções 1.3, 2.4 e 4.3 |
| Entrar no link de cada ato e extrair **toda a parte de Identificação** e o PDF, como na extração de teste | Seção 4.4 |
| **Um `.ipynb`** de coleta, com a extração de Lula e a de Bolsonaro dentro dele | Seção 6 |
| **Um JSON para cada governo**, abastecido pelo notebook, que serve de banco de dados para as análises da pasta | Seções 4.7 e 5 |
| Extração **integral e fiel** ao conteúdo original | Seções 4.1, 4.2 e 4.4 |
| O que não for encontrado aparece no JSON como **`não informado`** | Seção 4.3 |
| **O comando do pesquisador prevalece** | Seção 1.5 |

Da skill das Notas à Imprensa vêm também, por este comando: a nova tentativa a cada 3 s quando o site cai; o limite de 2 minutos por item, com segunda passagem só para o que faltou; o acompanhamento da coleta na tela; a análise prévia feita só a partir do `.json` gravado; e a entrega sem relatório.

### 2.3. Registro dos comandos

| Data | Comando do pesquisador | Aplicação |
|---|---|---|
| 2026-12-21 | Criar a pasta `Concórdia Itamaraty/`, ao lado de `Notas à Imprensa/` | Pasta criada |
| 2026-12-21 | Antes da skill, fazer uma célula simples de teste com as 3 primeiras páginas do portal: título, países, data de celebração, estado do acordo e, dentro do ato, link do PDF e toda a Identificação, com prints e JSON | Teste com 30 atos, executado e **aprovado** pelo pesquisador. A forma do registro aprovado foi mantida na seção 5 |
| 2026-12-21 | Apagar os arquivos do teste e criar esta skill, com as alterações da seção 2.2 | `Teste_Concórdia.ipynb` e `teste_concordia.json` apagados; skill 1.0 |
| 2026-12-21 | Por agora, deixar apenas o link do PDF | O texto dos atos não é extraído (seção 2.4) |
| 2026-12-21 | Fazer o notebook da extração seguindo as skills, com qualidade, funcional e pronto para o pesquisador rodar | `Extração_Concórdia.ipynb` construído, testado numa cópia fora do repositório e entregue sem saídas. Skill 1.1, com o que a construção definiu: seções 3.1, 3.4, 3.5, 4.2, 4.3, 4.5 a 4.7, 5, 6.2 a 6.4 e 7.1 e Anexo A |

### 2.4. O que não é extraído

Nada disto é extraído sem comando:

- **Texto integral dos atos: por agora, não** (comando de 2026-12-21). Fica só o link de cada PDF. Para quando o pesquisador decidir: numa amostra de 9 PDFs de atos com a China, 8 eram imagem digitalizada, sem texto selecionável. O portal, porém, oferecia em 21/12/2026 o texto em português também em HTML para 568 dos 1.090 atos dos dois governos (botão "HTML em Português"). Se as análises precisarem do **conteúdo** dos atos, e não só da ficha, essa é a via mais segura.
- **Outros dados da página do ato**, fora da Identificação, à espera de decisão: tipo (bilateral, trilateral ou multilateral), forma de internalização e tramitação, no alto da página; e as seções *Tramitação no Executivo*, *Tramitação Parlamentar*, *Publicação / Promulgação*, *Vigência*, *Registro na ONU*, *Anexos* e *Observações*.

---

## 3. A fonte: o Portal Concórdia

### 3.1. O que o portal reúne

Segundo as Perguntas Frequentes do portal (lidas em 21/12/2026) e o que se observou nele, três características afetam a interpretação dos bancos. Elas constam do notebook e devem acompanhar qualquer análise:

1. **Atos de ministérios e agências entram aos poucos, desde 2026.** O acervo passou a incluir naquele ano os atos interinstitucionais, firmados por ministérios, agências e empresas públicas em nome próprio, inclusive os anteriores, *"à medida que os órgãos e entidades signatários enviarem cópias"*. Em 21/12/2026, havia 59 atos com o status *Ato de Ministério ou Agência Governamental* no governo Lula III e 4 no Bolsonaro. **Essa diferença reflete o envio das cópias, e não necessariamente o número de atos assinados.**
2. **Nem todo registro é um acordo do Brasil com outra parte.** O acervo inclui, por exemplo, apêndices de acordos da ALADI que só produzem efeitos para terceiros (status *Não se aplica ao Brasil*) e resoluções do Conselho de Segurança da ONU. Todos são coletados; a separação é feita na análise, pelo status e pelas partes.
3. **O registro muda com o tempo.** Status, PDFs, vínculos e número de registro na ONU são atualizados pelo MRE, e até o nome de um status pode mudar: em 21/12/2026, enquanto o notebook era construído, *Efeito declaratório* passou a *Ato de rotina diplomática* nos 51 atos que o tinham (44 no governo Lula III e 7 no Bolsonaro). O banco é um retrato da data da coleta.

O portal avisa ainda que os seus registros *"não substituem as informações publicadas no Diário Oficial da União"* e que *"algumas informações deste ato são restritas ao uso interno do MRE e não aparecem aqui"*.

### 3.2. A lista de atos e a página de cada ato

| O que é lido | Endereço | Como |
|---|---|---|
| **Lista de atos** do período | `/ApiConcordia/Acordo/pesquisa-avancada-acordos` | Consulta (`POST`) que o próprio portal faz quando se filtra a busca por *Período (datas)*. Traz Nº de Série, título, data, status, partes e o total de atos |
| **Página do ato** | `/acordo/<Nº de Série>` | A página que o pesquisador vê. Traz a Identificação e os botões de PDF |
| **Ficha do ato** | `/ApiConcordia/Acordo/ficha-acordo/<Nº de Série>` | Os dados que alimentam essa página. Traz o nome oficial e o tipo de cada parte (país, organização, órgão) |
| **PDF** | `/ApiConcordia/Documento/download/<número>` | Só o link é gravado |

- A lista vem em páginas de 10 atos, **do mais recente para o mais antigo**. O número de páginas muda com o tempo e **nunca é fixado no código**: vem do total informado pelo portal a cada leitura.
- A página inicial do portal não serve para a coleta: a lista só é preenchida depois, por JavaScript. O endereço antigo (`/pesquisa?TipoAcordo=…`, com `div.acordo-wrapper`), usado em `notebooks/MRE/MRE_Concórdia.ipynb`, não existe mais. Aquele notebook não é alterado nem usado.
- O **Nº de Série** identifica cada ato e é a chave do banco.

### 3.3. Estrutura de referência da página do ato

Seletores conferidos em 21/12/2026 nas páginas dos 1.090 atos dos dois governos. São **referência, e não garantia**: o notebook os confere a cada execução (seção 6.2, item 3). Se o portal mudar, o agente adapta o código, registra a mudança e propõe a atualização desta tabela.

| Item | Seletor | Exemplo |
|---|---|---|
| Título | `h1` | *Troca de Notas para Prorrogação do Entendimento entre…* |
| Status | última etiqueta de `.pp-ficha-cab .pp-chip` | `Em vigor` |
| PDFs | `.pp-ficha-cab__integra a`, com `/Documento/download/` no link | `PDF em Português` |
| Identificação | `#identificacao` | a seção inteira |
| Campo e valor | `.pp-kv` → `.pp-kv__rotulo` e `.pp-kv__valor` | `Local de Celebração` · `Brasília` |
| País ou organização | `.pp-envolvido__nome` e `.pp-envolvido__oficial` | `China` · `República Popular da China` |
| Quadro de partes, quando o Brasil é o depositário | `.pp-partes-multi` | parte, método de entrada, entrada em vigor |
| Atos vinculados | `.pp-vinculos__bloco` | tabela de vínculos e cadeia de substituição |
| Campo vazio | `.pp-kv__vazio` | `—` ou `Dados indisponíveis` |
| Textos que não se veem, retirados antes da leitura | `.pp-bandeira`, `.sr-only` | iniciais da bandeira, "(abre em nova aba)" |

### 3.4. Condições de acesso (verificadas em 2026-12-21)

- **robots.txt:** o portal não tem (HTTP 404); não há, portanto, regra que restrinja a leitura.
- **Desafio anti-robô:** não apareceu. Mais de 2.300 leituras foram feitas para preparar esta skill, e todas responderam na primeira tentativa.

Regras:

- **Nunca contornar bloqueio.** É proibido burlar desafio anti-robô, alternar ou falsificar identificação, cookies, IPs ou proxies, usar serviços de raspagem de terceiros ou aumentar o ritmo das requisições. Diante de bloqueio persistente, a coleta **para**, grava o que já coletou, e o agente informa o pesquisador.
- **Conferência a cada execução.** O notebook refaz a verificação do robots.txt e do acesso antes de coletar. Se o portal passar a ter um robots.txt com restrição aos endereços da seção 3.2, a coleta **não começa** até a decisão expressa do pesquisador, registrada em `DECISAO_ROBOTS_TXT` (célula 1.1 do notebook).
- **Identificação fixa e honesta**, sem dados pessoais: `Mozilla/5.0 (compatible; pesquisa academica; Portal Concordia)`.

### 3.5. O que havia no portal em 2026-12-21

Números de **referência** para conferir a primeira coleta. Não são meta: o portal recebe atos novos e atualiza os antigos.

| | Lula III (2023–2026) | Bolsonaro (2019–2022) |
|---|---|---|
| Atos no período | 708 (71 páginas) | 382 (39 páginas) |
| Por ano, pela data de celebração pelo Brasil | 2023: 146 · 2024: 165 · 2025: 196 · 2026: 201 | 2019: 112 · 2020: 72 · 2021: 87 · 2022: 111 |
| Países entre as partes | 97 | 61 |
| Organizações, blocos e órgãos entre as partes | 49 | 22 |
| Atos com a China entre as partes | 24 | 5 |
| Atos com a ALADI entre as partes | 194 | 134 |
| Atos com inteligência artificial ou IA no título | 2 | 0 |
| Status *Não se aplica ao Brasil* | 165 | 101 |
| Atos com PDF em mais de um idioma | 189 | 48 |
| Atos com PDF, mas não em português | 14 | 0 |
| Atos sem nenhum PDF | 9 | 3 |
| Atos sem parte informada | 2 | 1 |
| Possíveis registros duplicados (seção 6.3) | 2 pares | 3 pares |

---

## 4. Diretrizes para a coleta

### 4.1. Princípio geral: fidelidade integral

O banco reproduz o que o portal publica. Fica **PROIBIDO**:

| Proibido | Exemplo do que não pode acontecer |
|---|---|
| **Omissão** | Pular uma página da lista, deixar de abrir um ato do período, perder um campo da Identificação ou um ato vinculado |
| **Abreviação** | Resumir, truncar ou cortar com reticências um título, um cargo ou qualquer outro texto |
| **Distorção e correção** | Alterar palavras, pontuação, maiúsculas ou acentos; corrigir erros do original (o portal escreve, por exemplo, `NaoAplicavel` como depositário de alguns atos, e assim fica) |
| **Inferência** | Preencher um campo ausente por dedução: o signatário pelo cargo, a data pelo título, o país pelo local de celebração |
| **Confusão entre ausência e falha** | Gravar `não informado` porque a página não carregou. Falha é repetida (seção 4.6), nunca registrada como ausência |
| **Duplicação** | Gravar o mesmo Nº de Série duas vezes |
| **Seleção por relevância** | Coletar só os atos com a China, os de tecnologia ou os "em vigor". Entram **todos** os atos do período |
| **Mistura de fontes** | Completar o banco com qualquer coisa que não esteja no portal |
| **Tradução** | Traduzir qualquer trecho, inclusive nomes oficiais em outra língua |

### 4.2. Percorrer todas as páginas e todos os atos

A extração de cada governo segue a mesma ordem:

1. **Leitura da lista inteira.** O notebook percorre todas as páginas da lista do período, da primeira à última informada pelo portal, antes de abrir qualquer ato. Uma página que não carrega é pedida de novo até ser lida; **nunca se pula** para a seguinte.
2. **Conferência da lista.** Depois, lê a mesma lista **de uma só vez** e compara: os atos têm de ser os mesmos, sem repetição e em número igual ao total que o portal informa. Se não forem (um ato novo entrou durante a leitura, por exemplo), a lista é lida de novo desde o início; se, em três voltas, as duas leituras não coincidirem, a coleta **para**.
3. **Primeira passagem.** Abre os atos um a um, na ordem da lista: página do ato e ficha. Extrai, confere (seção 4.4), acrescenta ao banco e mostra na tela. O ato que não carrega em 2 minutos, contadas a página e a ficha, é pulado, sem nada gravado no lugar dele. Antes de abrir o seguinte, o notebook espera a lista do portal voltar a carregar: assim, uma queda longa não faz pular um ato atrás do outro.
4. **Segunda passagem.** Abre **só** os atos que ficaram de fora na primeira. Se nenhum ficou, não há o que buscar.
5. **Conferência final da lista.** Lê a lista mais uma vez. Os atos que entraram no portal durante a coleta são abertos e acrescentados; os que mudaram de título, status ou data desde que foram lidos são abertos de novo, e a mudança fica em `coleta.alteracoes`; os que saíram continuam no banco e são registrados em `coleta.ocorrencias`.

Se, no fim, ainda faltar algum ato, a extração **não** é dada como concluída: basta rodar de novo a seção daquele governo, que busca só o que falta (seção 4.7).

**Recorte para teste.** Por comando, `LIMITE_ATOS = N` limita a coleta aos N primeiros atos da lista de cada governo. O banco fica com `situacao = "parcial (limite de atos)"` e é ampliado depois, no mesmo arquivo. Sem comando, `LIMITE_ATOS = None`.

### 4.3. Campos de cada ato e o marcador `não informado`

| Campo | O que é | Origem | Regra |
|---|---|---|---|
| `id` | Posição do ato no banco | — | Sequencial, na ordem da lista |
| `numero_serie` | Nº de Série no Concórdia | lista | Chave única do ato |
| `titulo` | Título do ato | lista | Texto literal; tem de ser igual ao da página |
| `partes` | **Com quem o ato foi assinado:** países, blocos, organizações ou órgãos | ficha | Lista em que cada parte tem `nome`, `nome_oficial` e `tipo`. Cada parte aparece uma vez, mesmo que o portal a repita (há atos com "ALADI, ALADI") |
| `data_celebracao` | **Quando foi celebrado**, como a lista do portal mostra | lista | `dd/mm/aaaa`. Nos multilaterais, é a data da celebração internacional |
| `data_celebracao_brasil` | Quando o **Brasil** celebrou o ato | Identificação | *Data de celebração pelo Brasil*, nos multilaterais; *Data da celebração*, nos demais. É a data que decide o governo (seção 4.5) |
| `status` | **Situação do ato** (*Em vigor*, *Assinado/Adotado* etc.) | lista | Texto literal; tem de ser igual ao da página |
| `link` | Endereço da página do ato | Nº de Série | Permite conferir qualquer registro no portal |
| `conteudo.links_pdf` | **Links dos PDFs**, um por idioma | página | **O português vem sempre primeiro**; os demais, na ordem do portal. Todos os idiomas disponíveis entram. Sem português, entram os que houver |
| `conteudo.identificacao` | **Toda a seção Identificação** | página | Seção 4.4 |
| `campos_nao_informados` | Nomes dos campos em que há `não informado`, no valor inteiro ou num item de um quadro | — | Para conferência; `[]` quando nada falta. Os da Identificação aparecem como `identificacao: <rótulo>` |
| `coletado_em` | Data e hora da coleta do ato | — | ISO 8601, horário de Brasília |

**Tipos de parte.** São os que o próprio portal atribui: `país`; `organização, bloco ou grupo internacional`; `ministério, agência ou empresa pública`. O portal não separa blocos (UE, MERCOSUL) de organizações (ONU, OMC); essa distinção é feita na análise, com um dicionário visível, e não no banco.

**Regras do marcador**

- O texto é exatamente **`não informado`**, em minúsculas e sem parênteses, definido uma única vez na configuração (`NAO_INFORMADO`).
- Recebem o marcador: o campo que o portal mostra com `—`; o que mostra com `Dados indisponíveis` (é como o portal escreve o campo vazio quando a tramitação já terminou); o que deixa em branco; e o que só tem um traço.
- **Frases do portal não são ausência** e ficam como estão. Exemplo: *Não aplicável. Ato adotado. Não há autoridade signatária.*
- Um campo que **não existe** na página daquele tipo de ato não é criado. *Depositário*, por exemplo, só aparece quando se aplica.
- Ato sem PDF: `"links_pdf": {"PDF": "não informado"}`. Ato sem parte: uma parte com os três campos `não informado`.

### 4.4. Identificação integral

A Identificação é copiada **por inteiro**, com os rótulos e a ordem do portal:

- **Todos os campos:** assunto, outra parte ou organização, autoridades signatárias e cargos, depositário, local e país de celebração, datas, método de produção de efeitos, se emenda ou modifica outro ato, números de registro na ONU e na OACI, Nº de Série e qualquer outro que apareça. O código **não tem uma lista fechada de campos**: copia o que houver.
- **Cargo.** O portal repete o rótulo *Cargo* para cada autoridade. No banco, o nome do campo diz de quem é (`Cargo – Brasil`, `Cargo – China`).
- **Nome e complemento.** O nome oficial do país e o cargo que aparecem abaixo do nome ficam entre parênteses: `China (República Popular da China)`. Quando há várias partes no mesmo campo, são separadas por `; `.
- **Atos vinculados.** O quadro que fecha a Identificação, quando existe, entra como lista: ato principal, atos subordinados e cadeia de substituição, com número, nome, tipo de vínculo e data.
- **Quadro "Outra(s) Parte(s)"**, dos multilaterais em que o Brasil é o depositário: entra como lista, com o método de entrada e a entrada em vigor de cada parte.

**Conferência de integralidade, ato a ato.** Antes de entrar no banco, cada ato passa por duas conferências, que valem para 100% dos atos:

1. **Identificação idêntica à da página.** As letras e os números dos valores extraídos, na ordem, têm de ser exatamente os da seção no portal, e o número de campos tem de ser o mesmo. Se não forem, a coleta **para** e o código é corrigido antes de continuar.
2. **Três leituras iguais.** Título, status, Nº de Série e PDFs têm de coincidir entre a lista, a página e a ficha. Uma diferença não interrompe a coleta (o ato pode ter sido atualizado naquele instante): ele é lido de novo e, se a diferença persistir, vale o que a **página** mostra, com registro em `coleta.ocorrencias`.

### 4.5. Recorte pelo período do governo

- Entra o ato **celebrado pelo Brasil** entre a data inicial e a data final do governo (seção 2.1), inclusive. É o critério do próprio filtro de datas do portal.
- **Por que a data do Brasil.** Nos atos multilaterais, a celebração internacional pode ser muito anterior à do Brasil. O Tratado de Budapeste sobre depósito de microrganismos é de 1977, mas o Brasil o celebrou em 20/10/2025: é um ato do governo Lula III. As duas datas ficam no banco. Em 21/12/2026, quatro atos tinham a data internacional fora do período do governo (três no Lula III e um no Bolsonaro).
- Se o portal não informa a data de celebração pelo Brasil (4 atos em 21/12/2026), vale a data da lista, e o campo `data_celebracao_brasil` fica `não informado`.
- Nenhum ato pode estar nos dois bancos.
- **Cobertura:** `"completa"` quando a coleta terminou depois da data final do governo; `"parcial"` quando terminou antes (governo em curso) ou quando não foi concluída (houve `LIMITE_ATOS` ou uma verificação falhou). O texto de `coleta.cobertura_detalhe` diz qual é o caso. Mesmo com cobertura completa, o portal pode receber depois atos antigos (seção 3.1).

### 4.6. Quedas do portal e repetição

Toda leitura passa por uma única função de acesso, que só devolve o conteúdo quando ele foi **de fato lido**, com a estrutura esperada.

| Situação | Tratamento |
|---|---|
| Tempo esgotado, conexão recusada ou interrompida, HTTP 5xx, 408 ou 429 | **Nova tentativa a cada 3 s, em looping**; se o servidor pedir uma espera maior, ela é respeitada. Na **lista**, sem limite, até carregar. Num **ato**, por até 2 minutos: depois, ele é pulado e fica para a segunda passagem |
| Ato pulado também na segunda passagem | A verificação de completude falha, o banco fica com `situacao = "em andamento (verificação com falha)"`, e o notebook orienta a rodar de novo a seção do governo |
| HTTP 404 ou 410 na página de um ato que está na lista | Mais duas tentativas. Persistindo na **primeira** passagem, o ato é pulado: a falha pode ser passageira. Persistindo na **segunda**, ele entra com o que a lista traz (título, partes, data, status e link) e `não informado` no resto, com registro em `coleta.ocorrencias` |
| HTTP 404 ou 410 só na ficha | O mesmo caminho. Na segunda passagem, o ato entra com a Identificação e os PDFs da página, e as partes ficam sem nome oficial e sem tipo |
| HTTP 404 ou 410 também no **ato de controle** (o que abriu na seção 3 do notebook, relido a cada 404) | O problema é do portal, e não do ato: a coleta **para** e nada é gravado como ausente |
| HTTP 401 ou 403, ou desafio anti-robô | Depois de 5 seguidos, a coleta **para**, grava o banco com `situacao = "interrompida (bloqueio)"`, e o agente informa o pesquisador. **Nunca se contorna** |
| Página carregada, mas sem a estrutura esperada, ou outro erro HTTP (400, por exemplo) | Mais duas tentativas; persistindo, a coleta **para**, e o agente confere os seletores (seção 3.3) |
| Interrupção manual | O banco é gravado antes de sair; a próxima execução continua de onde parou |

**Cortesia com o servidor:** uma leitura por vez, sem paralelismo; pausa de 0,5 s depois de cada uma; um único cliente com conexão persistente. Nesse ritmo, a coleta leva cerca de 16 minutos no governo Lula III e 9 no Bolsonaro.

### 4.7. Como o notebook abastece os bancos

- O banco é gravado **à medida que os atos são extraídos**: a cada 10 atos, ao fim de cada passagem e em qualquer interrupção.
- A gravação é **atômica**: o JSON é escrito num arquivo temporário e só então substitui o anterior. Uma queda no meio da gravação não corrompe o banco.
- **Uma coleta por vez.** Enquanto coleta, o notebook mantém uma trava ao lado do banco (`atos_concordia(AAAA-AAAA).json.trava`). Se outra execução estiver ativa, ou se o banco tiver mudado desde a última leitura, a coleta **para sem gravar**.
- **As duas extrações são independentes.** Cada governo tem a sua seção, o seu banco, a sua trava e o seu modo. Rodar ou refazer uma não toca na outra.

| `MODO_COLETA` de cada governo | Quando | O que faz |
|---|---|---|
| `"retomar"` (padrão) | Banco inexistente ou não concluído | Cria o banco ou continua de onde parou, abrindo só os atos que faltam. Com o banco já concluído, não altera nada e avisa |
| `"atualizar"` | **Só por comando** | Lê de novo **todos** os atos do período, porque os antigos também mudam (seção 3.1). Acrescenta os novos, atualiza os alterados e registra cada mudança, com o valor anterior e o novo, em `coleta.alteracoes`. O ato cuja página sumiu do portal conserva o registro anterior. Se for interrompida, o início dela fica em `coleta.atualizacao_desde`, e a execução seguinte lê só o que falta, também em `"retomar"` |
| `"não coletar"` | Para refazer só a análise | **Não acessa o portal** nem altera o banco |

Apagar, substituir ou recriar um banco só por comando do pesquisador.

### 4.8. Normalizações permitidas

Só estas, em todos os textos:

1. normalização Unicode NFC;
2. retirada de caracteres de largura zero;
3. espaços, tabulações e quebras de linha repetidos → um espaço; retirada dos espaços nas pontas;
4. links relativos → endereço completo;
5. data da lista no formato em que o portal a mostra (`2026-12-16` → `16/12/2026`);
6. campo vazio → `não informado` (seção 4.3).

Qualquer outra intervenção é **proibida**.

### 4.9. O que muda em relação à extração das Notas à Imprensa

| Notas à Imprensa | Concórdia |
|---|---|
| Um notebook e um banco por ano | **Um notebook, com duas extrações**, e um banco por governo inteiro |
| O período é achado percorrendo a listagem até a primeira página anterior a ele | O portal filtra por data; o notebook lê todas as páginas do período e confere o total |
| Data de publicação | Data de celebração **pelo Brasil** |
| Título, data, hora, número e parágrafos | Título, partes, datas, status, links dos PDFs e Identificação |
| `(não encontrado)` | **`não informado`** |
| Conferência do texto da nota com o corpo da página | Conferência da Identificação com a página **e** comparação de três leituras do mesmo ato |
| A nota publicada não muda; atualizar é acrescentar as novas | Status e PDFs mudam; atualizar é **reler todos os atos** e registrar o que mudou |
| Página paginada restrita no robots.txt, com decisão do pesquisador | Portal sem robots.txt |
| Pausa de 2 s, por causa das quedas do gov.br | Pausa de 0,5 s; nenhuma queda observada até aqui |

### 4.10. Acompanhamento da coleta na tela

Enquanto a coleta roda, a saída mostra, como no teste aprovado:

- **cabeçalho** do governo e de cada grupo de 10 atos: `LULA III · ATOS 11 A 20 DE 708`;
- **cada ato:** título, partes, datas, status, link da página, links dos PDFs e a Identificação inteira, campo por campo, com os atos vinculados;
- **itens ausentes:** `não informado`, com o aviso `⚠`;
- **quedas do portal:** uma linha `⚠` por tentativa repetida; o ato pulado aparece em destaque, e a lista dos pulados é repetida no fim;
- **resumo** a cada 10 atos: quantos novos, quantos com campo ausente e quantos já estão no banco.

`MOSTRAR_COLETA = True` é o padrão; com `False`, ficam só os resumos e os avisos. A tela nunca muda o que vai para o banco. No VS Code, a saída longa é vista com *View as a scrollable element*.

---

## 5. Estrutura dos bancos de dados

Dois arquivos com a mesma estrutura, `atos_concordia(2023-2026).json` e `atos_concordia(2019-2022).json`, em **UTF-8**, sem escapar acentos (`ensure_ascii=False`) e com indentação de 2 espaços. O bloco `coleta` descreve a extração; o bloco `atos` traz os dados.

```json
{
  "coleta": {
    "fonte": "Ministério das Relações Exteriores (MRE), Portal Concórdia: atos internacionais",
    "url": "https://concordia.itamaraty.gov.br/",
    "governo": "Lula III",
    "espaco_amostral": "2023-2026",
    "data_inicial": "2023-01-01",
    "data_final": "2026-12-31",
    "criterio_do_periodo": "data de celebração pelo Brasil",
    "skill": "skill_extração_concórdia",
    "skill_versao": "1.1",
    "notebook": "Extração_Concórdia.ipynb",
    "marcador_ausencia": "não informado",
    "situacao": "concluída",
    "cobertura": "parcial",
    "cobertura_detalhe": "Governo em curso: atos celebrados de … a …, registrados no portal até a data da coleta",
    "inicio": "…", "ultima_gravacao": "…", "fim": "…", "atualizacao_desde": null,
    "execucoes": 1,
    "condicoes_de_acesso": {"verificadas_em": "…", "user_agent": "…", "robots_txt": "não existe (HTTP 404)",
                            "desafio_anti_robo": "não detectado"},
    "limite_de_atos": null,
    "atos_na_lista": 0,
    "atos_extraidos": 0,
    "atos_por_ano": {"2023": 0, "2024": 0, "2025": 0, "2026": 0},
    "atos_por_status": {"Em vigor": 0},
    "atos_sem_pdf": 0,
    "atos_com_pdf_sem_portugues": 0,
    "campos_nao_informados": {"titulo": 0, "partes": 0, "data_celebracao": 0, "data_celebracao_brasil": 0,
                              "status": 0, "links_pdf": 0, "identificacao": 0},
    "tentativas_repetidas": 0,
    "bloqueios": 0,
    "passagens": [
      {"execucao": 1, "passagem": 1, "inicio": "…", "fim": "…",
       "lista": {"paginas": 71, "atos": 708, "total_do_portal": 708, "igual_a_leitura_unica": true},
       "atos_abertos": 708, "atos_pulados": []},
      {"execucao": 1, "passagem": 2, "inicio": "…", "fim": "…",
       "lista": {"atos": 708, "total_do_portal": 708, "novos": [], "alterados": [], "fora_da_lista": []},
       "atos_abertos": 0, "atos_pulados": [], "atos_fora_do_banco": []}
    ],
    "verificacoes": {"1. Lista inteira": true, "2. Completude": true},
    "ocorrencias": [{"quando": "…", "tipo": "página indisponível", "numero_serie": "…", "detalhe": "…"}],
    "alteracoes": [{"quando": "…", "numero_serie": "…", "campo": "status", "antes": "…", "depois": "…"}]
  },
  "atos": [
    {
      "id": 2,
      "numero_serie": "13572",
      "titulo": "Troca de Notas para Prorrogação do Entendimento entre o Governo da República Federativa do Brasil e o Governo da República Popular da China sobre Isenção de Vistos para Portadores de Passaportes Comuns",
      "partes": [
        {
          "nome": "China",
          "nome_oficial": "República Popular da China",
          "tipo": "país"
        }
      ],
      "data_celebracao": "16/12/2026",
      "data_celebracao_brasil": "16/12/2026",
      "status": "Em vigor",
      "link": "https://concordia.itamaraty.gov.br/acordo/13572",
      "conteudo": {
        "links_pdf": {
          "PDF em Português": "https://concordia.itamaraty.gov.br/ApiConcordia/Documento/download/57052"
        },
        "identificacao": {
          "Assunto": "Consulares e Migratórios",
          "Outra Parte": "China (República Popular da China)",
          "Autoridade Signatária – Brasil": "Mauro Vieira",
          "Cargo – Brasil": "Ministro das Relações Exteriores",
          "Autoridade Signatária – China": "Zhu Qingqiao",
          "Cargo – China": "Embaixador da República Popular da China no Brasil",
          "Local de Celebração": "Brasília",
          "País de Celebração": "Brasil",
          "Data da celebração": "16/12/2026",
          "Método de produção de efeitos": "Notificação",
          "Emenda / modifica outro ato": "Sim",
          "Nº de Série": "13572",
          "Atos vinculados": [
            {
              "Vínculo": "Vinculado ao ato principal",
              "Nº": "13219",
              "Nome do Ato": "Entendimento, por Troca de Notas, entre o Governo da República Federativa do Brasil e Governo da República Popular da China sobre Isenção de Visto para Portadores de Passaportes Comuns",
              "Tipo de Vínculo": "Emenda",
              "Data do Ato": "01/05/2026"
            }
          ]
        }
      },
      "campos_nao_informados": [],
      "coletado_em": "2026-12-21T10:15:09-03:00"
    }
  ]
}
```

*(No bloco `coleta`, o exemplo mostra só a forma dos campos. O ato é real, como estava no portal em 21/12/2026.)*

**Regras dos bancos**

- `situacao` (da coleta, para não se confundir com o `status` do ato): `"em andamento"`, `"em andamento (verificação com falha)"`, `"interrompida (bloqueio)"`, `"interrompida (estrutura)"`, `"parcial (limite de atos)"` ou `"concluída"`. Só fica `"concluída"` depois das duas passagens e de todas as verificações da seção 7.1.
- Os contadores do bloco `coleta` correspondem exatamente ao conteúdo de `atos`.
- `ocorrencias` registra só o que afeta o conteúdo: página ou ficha indisponível, divergência entre leituras, ato que saiu da lista do portal, página que sumiu numa atualização, interrupção. Tentativas repetidas e bloqueios são apenas somados.
- `passagens` guarda as duas passagens de cada execução. A coleta só está completa quando `atos_fora_do_banco`, na segunda, termina vazio.
- **Um único banco por governo.** Não se criam `_v2`, `_v3` nem bancos por ano.
- **As análises leem estes arquivos e nunca os alteram.** Quem precisa de um recorte (atos com a China, por exemplo) o faz na análise, a partir do banco inteiro.

---

## 6. O notebook de coleta

### 6.1. Nome e princípio

Um único notebook, `Extração_Concórdia.ipynb`, na raiz desta pasta, com as duas extrações. **O código é o mesmo para os dois governos**: as funções são escritas uma vez, e cada extração só informa o governo. Textos em português, em linguagem acadêmica, objetivos e claros.

### 6.2. Estrutura obrigatória

0. **Apresentação** (Markdown): título, projeto e processo FAPESP, fonte, vínculo com esta skill, os dois governos e os seus bancos, resumo do método em tabela e as três características do acervo da seção 3.1.
1. **Configuração**, em duas células comentadas; nenhum parâmetro fica espalhado pelo código:
   - **1.1 Coleta:** os parâmetros do Anexo A.1, mais `VERSAO_SKILL`, `MODO_COLETA = {"Lula III": "retomar", "Bolsonaro": "retomar"}`, `LIMITE_ATOS = None`, `MOSTRAR_COLETA = True` e `DECISAO_ROBOTS_TXT = ""`.
   - **1.2 Análise prévia:** `TOP_N = 15`, `TOP_PALAVRAS = 20`, `TAMANHO_AMOSTRA = 5`, `SEMENTE_AMOSTRA = 42`, `SALVAR_FIGURAS = False`, `COR_DO_GOVERNO`, `STATUS_FORA = "Não se aplica ao Brasil"` e os dicionários `REGIOES` (país → região), `BLOCOS` (quais organizações são blocos ou foros), `TERMOS_DE_INTERESSE` e `STOPWORDS_TITULOS`, visíveis e editáveis.
2. **Ambiente e funções:** restrição de pasta, bibliotecas (`httpx`, `beautifulsoup4` com `lxml`, `pandas`, `matplotlib`), acesso com repetição, leitura da lista, da página e da ficha, montagem e conferência do ato, gravação do banco, passagens, verificações e acompanhamento na tela. Funções curtas e comentadas, a partir do Anexo A.
3. **Condições de acesso e estrutura do portal:** verificação do robots.txt e do acesso; leitura da primeira página da lista e do primeiro ato de cada governo, com os campos extraídos ao lado do trecho do HTML. Se algo falhar, **a coleta não começa**.
4. **Extração do governo Lula III (2023–2026):** leitura da lista, primeira passagem, segunda passagem, conferência da coleta (seção 7.1, em tabela, sobre o banco **relido do disco**) e amostra aleatória de 5 atos, com o link, para o pesquisador conferir no portal.
5. **Extração do governo Bolsonaro (2019–2022):** as mesmas células, para o outro governo.
6. **Análise prévia dos bancos** (seção 6.3), um governo por vez, feita **só a partir dos arquivos JSON gravados**.
7. **Síntese:** tabela com os números principais de cada banco.

As seções 4 e 5 podem ser executadas em qualquer ordem, e uma não depende da outra. A seção 6 mostra a análise dos bancos que existirem e avisa se algum faltar.

### 6.3. Análise prévia dos bancos (obrigatória)

Regras gerais:

- **Fonte única: o `.json` gravado**, relido do disco no início da seção, com o nome, o tamanho, o SHA-256, a situação e a cobertura exibidos. Nenhuma célula usa variáveis da coleta nem acessa o portal.
- `não informado` vira valor ausente, e cada tabela informa quantos atos ficaram de fora por isso.
- A unidade de contagem é o **ato**. Toda porcentagem diz qual é o denominador.
- Um ato com várias partes conta uma vez para cada parte; por isso, a soma das partes pode passar do total de atos, e a tabela diz isso.
- A **data de celebração pelo Brasil** é a usada nas contagens no tempo. Anos e meses incompletos são identificados.
- Os atos com status *Não se aplica ao Brasil* são cerca de um quarto de cada banco. As contagens mostram o total **e** o total sem eles. Se um banco concluído não tiver nenhum ato com esse status, o notebook avisa: o portal pode ter mudado o nome dele, e basta ajustar `STATUS_FORA`.
- Rankings com `TOP_N` incluem todos os empatados com o último.
- Cada governo é descrito em separado. **A comparação entre os dois fica para a Etapa 02**, com os cuidados da seção 3.1.
- Depois de cada tabela ou figura, dois textos curtos: **Como foi construído** e **O que mostra**, sem interpretação além do que os números sustentam.

Conteúdo mínimo, para cada governo:

| Bloco | Conteúdo |
|---|---|
| **A. Visão geral e qualidade** | Total de atos, primeira e última data, cobertura; campos `não informado`, em número e porcentagem; Nº de Série repetidos (deve ser zero); **possíveis registros duplicados**, isto é, atos com a mesma data, as mesmas partes e o mesmo título, ou com uma só palavra a mais num deles, sem contar acento, maiúscula, pontuação e sinal de ordinal (há, por exemplo, dois registros da Ata da VII COSBAN, de 06/06/2024). Os casos são listados, e nada é apagado |
| **B. Tempo** | Atos por ano e por mês |
| **C. Status** | Atos por status, no total e por ano |
| **D. Partes** | Países mais frequentes; organizações, blocos e órgãos mais frequentes; países por região (regiões M49 da ONU, com os mesmos nomes usados nas Notas à Imprensa); nomes sem região no dicionário, listados |
| **E. Assuntos** | Atos por assunto, como classificados pelo portal |
| **F. Assinatura** | Autoridades signatárias brasileiras mais frequentes; países em que os atos foram celebrados. O mesmo nome com outra caixa ou acento é contado junto; outras grafias parecidas são só avisadas, numa coluna |
| **G. PDFs** | Atos sem PDF, com PDF em português e em cada um dos outros idiomas |
| **H. Interesse da pesquisa** | Lista dos atos com a **China** entre as partes (data, título, status, assunto e link); atos com **inteligência artificial** ou **IA** no título; palavras mais frequentes nos títulos, sem os atos *Não se aplica ao Brasil*, que repetem as siglas dos acordos da ALADI |

### 6.4. Figuras

Título que diga do que se trata e subtítulo que explique o que é medido; sem nota de base ou de método dentro da imagem; fontes de pelo menos 9 pt; paleta segura para daltonismo, sem rosa; eixos com rótulos e unidades. **Cores do projeto**, um único sentido de cor por figura: verde para o Brasil, azul para os Estados Unidos e vermelho para a China; azul para o governo Bolsonaro e vermelho para o governo Lula. Na análise prévia, a cor é a do governo, os atos *Não se aplica ao Brasil* vêm em cinza, e a China é destacada em negrito, e não por cor. As figuras só são exibidas; gravar em arquivo, só por comando.

### 6.5. Execução

- O agente constrói o notebook, **testa uma cópia fora do repositório** (seção 7.1, item 10) e entrega o original **pronto e sem saídas**. **A execução fica com o pesquisador**, como no teste aprovado em 2026-12-21, salvo comando em contrário.
- O notebook não é executado em dois editores ao mesmo tempo (seção 4.7).
- Mudanças pedidas depois em tabelas ou figuras viram seções novas, sem alterar as existentes, salvo comando.

---

## 7. Verificação e entrega

### 7.1. Verificação obrigatória

Para **cada governo**, sobre o banco relido do disco:

1. **Lista inteira:** todas as páginas da lista foram lidas, e o conjunto de atos é igual ao da leitura feita de uma só vez e ao total informado pelo portal.
2. **Completude:** todo ato da lista está no banco, e o banco só tem, além deles, os que saíram da lista.
3. **Integralidade:** a Identificação passou na conferência da seção 4.4 em 100% dos atos com página.
4. **Leituras iguais:** título, status, Nº de Série e PDFs coincidem entre lista, página e ficha; as exceções estão em `ocorrencias`.
5. **Ausências legítimas:** nenhum `não informado` vem de falha de carregamento; nenhum campo está vazio, nulo ou com `—`.
6. **Unicidade:** nenhum Nº de Série repetido no banco nem presente nos dois bancos.
7. **Período:** todos os atos estão no período do governo, pelo critério da seção 4.5.
8. **PDFs:** o português é sempre o primeiro quando existe; todos os links têm o endereço completo do portal.
9. **Consistência:** os contadores do bloco `coleta` batem com o conteúdo de `atos`, e o JSON abre sem erro, em UTF-8.

Uma falha aparece na tabela como `FALHA`, e a coleta não é dada como concluída; nada é apagado.

Antes de entregar o notebook, o agente verifica também:

10. **Teste numa cópia:** o notebook roda do início ao fim, com um portal simulado montado com páginas reais, nos casos de coleta normal, queda e retorno, ato que não carrega, página indisponível, bloqueio, interrupção com retomada, atualização com status alterado e `"não coletar"`; e uma leitura curta do portal real confirma os seletores.

Se uma verificação falhar, o agente corrige antes de entregar. Se não conseguir, **informa a falha** em vez de entregar um resultado incorreto.

### 7.2. Entregáveis e mensagem final (sem relatório)

Ficam na pasta **apenas** esta skill, o notebook e os dois bancos. Não há relatório em Markdown, CSV ou outro formato. O agente escreve na conversa uma mensagem **curta**, com: os arquivos, o período e a cobertura; os totais; as ausências e as ocorrências; as tentativas repetidas e os bloqueios, se houve; e o que depende da decisão do pesquisador.

---

## 8. Regras de qualidade e rigor acadêmico

1. **Primazia do pesquisador:** os comandos dele são a decisão final.
2. **Todas as páginas, todos os atos:** a lista é percorrida por inteiro, e todo ato do período é aberto.
3. **Integralidade e literalidade:** o conteúdo é idêntico ao do portal, só com as normalizações da seção 4.8.
4. **Ausência não é falha:** `não informado` registra só o que de fato não está no portal.
5. **Sem inferência e sem outras fontes:** nada é deduzido, estimado ou completado.
6. **Neutralidade:** nenhum ato entra ou sai por tema, parte ou relevância presumida; o critério é só a data.
7. **Um notebook, dois bancos:** um banco por governo inteiro; substituir, refazer ou atualizar só por comando.
8. **Acesso responsável:** uma leitura por vez, com pausa; bloqueios nunca são contornados.
9. **Transparência:** toda escolha fica no código e no texto do notebook, e as limitações do acervo (seção 3.1) acompanham os dados.
10. **Preservação do material existente:** a pasta `Notas à Imprensa/` e `notebooks/MRE/` não são alteradas.

> ⚠️ **RIGOR ACADÊMICO E CIENTÍFICO:** esta pesquisa é financiada pela FAPESP e segue o *Código de Boas Práticas Científicas* da instituição. Uma coleta com atos faltando, campos perdidos ou ausências mal registradas compromete todas as etapas seguintes. O padrão exigido é o máximo, e **a decisão final é sempre do pesquisador**.

---

## Anexo A — Código de referência

É o código das células 1.1, 2.2, 2.3, 2.4 e 2.5 do notebook. Testado em 21/12/2026 com as páginas e as fichas reais dos **1.090 atos** dos dois governos: nenhum erro, Identificação idêntica à da página em todos e nenhuma diferença entre as três leituras. A conferência de integralidade foi testada também com registros adulterados de propósito (campo a menos, letra a menos, valor trocado, ato vinculado a menos), e todos foram detectados. A lista paginada foi comparada com a leitura de uma só vez nos dois governos (71 e 39 páginas), com o mesmo resultado, na mesma ordem.

As demais funções (robots.txt, gravação, tela, passagens, verificações e análise prévia) estão no notebook, escritas pelas regras das seções 3.4, 4.2, 4.6, 4.7, 4.10, 6.3 e 7.1. O conjunto foi testado num portal simulado, montado com essas mesmas páginas, em 24 situações, entre elas: queda e retorno; portal fora do ar por 3 horas; ato que não carrega; página ou ficha inexistente; bloqueio e desafio anti-robô; interrupção e retomada; atualização; ato que entra, muda ou sai durante a coleta; duas execuções ao mesmo tempo; página com estrutura nova; e robots.txt restritivo. Uma leitura curta do portal real confirmou os seletores.

**O notebook e este anexo andam juntos:** uma mudança no código de um é feita também no outro.

### A.1. Configuração e acesso com repetição

```python
SITE = "https://concordia.itamaraty.gov.br"
URL_LISTA = "/ApiConcordia/Acordo/pesquisa-avancada-acordos"
URL_FICHA = "/ApiConcordia/Acordo/ficha-acordo/"          # + Nº de Série
URL_ATO = "/acordo/"                                      # + Nº de Série
CAMINHO_PDF = "/ApiConcordia/Documento/download/"
NAO_INFORMADO = "não informado"

GOVERNOS = {   # "secao": seção do notebook em que fica a extração
    "Lula III": {"data_inicial": "2023-01-01", "data_final": "2026-12-31",
                 "banco": "atos_concordia(2023-2026).json", "secao": 4},
    "Bolsonaro": {"data_inicial": "2019-01-01", "data_final": "2022-12-31",
                  "banco": "atos_concordia(2019-2022).json", "secao": 5},
}
TIPOS_DE_PARTE = {"pais": "país", "organizacao": "organização, bloco ou grupo internacional",
                  "ministerio": "ministério, agência ou empresa pública"}
SELETORES = {
    "identificacao": "#identificacao",
    "pdfs": ".pp-ficha-cab__integra a",
    "etiquetas": ".pp-ficha-cab .pp-chip",
    "enfeites": ".pp-bandeira, .sr-only",
    "vazio": ".pp-kv__vazio",
    "valor": ".pp-kv__valor, #identificacao td, .pp-cadeia__data",
}

ITENS_POR_PAGINA = 10               # atos por página da lista, como no portal
ITENS_LEITURA_UNICA = 5000          # o máximo que o portal devolve numa só leitura da lista
USER_AGENT = "Mozilla/5.0 (compatible; pesquisa academica; Portal Concordia)"
PAUSA_ENTRE_REQUISICOES = 0.5       # segundos, depois de cada leitura
TIMEOUT_CONEXAO, TIMEOUT_LEITURA = 20, 60
ESPERA_REPETICAO = 3                # segundos entre uma tentativa e outra
LIMITE_POR_ATO = 120                # segundos; depois disso o ato fica para a segunda passagem
LIMITE_BLOQUEIOS_SEGUIDOS = 5       # HTTP 401/403 ou desafio anti-robô seguidos antes de parar
TENTATIVAS_INDISPONIVEL = 3         # HTTP 404/410 antes de dar a página como indisponível
TENTATIVAS_ESTRUTURA = 3            # respostas fora do padrão antes de parar
MARCAS_DESAFIO = ("TSPD", "bobcmn")  # página de desafio vista em outro site do governo, o do MRE no gov.br
```

```python
import re
import time
import unicodedata

import httpx
from bs4 import BeautifulSoup

AVISO = "⚠"   # marca, na tela, as quedas do portal, os atos pulados e os itens não informados
REGISTRO_ACESSO = {"requisicoes": 0, "tentativas_repetidas": 0, "bloqueios": 0}


class BloqueioDeAcesso(Exception):
    """HTTP 401/403 ou desafio anti-robô persistente. A coleta para; nunca se contorna (skill, seção 3.4)."""


class EstruturaInesperada(Exception):
    """O portal respondeu, mas sem a estrutura esperada: o site mudou (skill, seção 3.3)."""


class FalhaDeIntegralidade(Exception):
    """O que foi extraído não confere com a página do ato (skill, seção 4.4)."""


class AtoNaoCarregado(Exception):
    """O ato não carregou em LIMITE_POR_ATO segundos: é pulado, sem nada gravado no lugar dele, e buscado de novo na
    segunda passagem (skill, seção 4.6)."""


def criar_cliente():
    """Um único cliente HTTP, com conexão persistente, timeouts explícitos e identificação fixa."""
    return httpx.Client(base_url=SITE, follow_redirects=True,
                        headers={"User-Agent": USER_AGENT, "Accept-Language": "pt-BR,pt;q=0.9"},
                        timeout=httpx.Timeout(TIMEOUT_LEITURA, connect=TIMEOUT_CONEXAO))


def acessar(cliente, endereco, ler, corpo=None, limite=None, dormir=time.sleep):
    """Pede um endereço ao portal e devolve ler(resposta), só quando o conteúdo foi de fato lido (ler não devolve None).
    Com `corpo`, a requisição é POST (a lista de atos); sem ele, GET.
    Timeout, queda de conexão, HTTP 408, 429 e 5xx: nova tentativa a cada ESPERA_REPETICAO segundos, em looping. Sem
      `limite` (a lista), até carregar. Com `limite` (os atos), nenhuma tentativa começa depois dele: levanta
      AtoNaoCarregado.
    HTTP 404/410: devolve None depois de TENTATIVAS_INDISPONIVEL. HTTP 401/403 ou desafio anti-robô: depois de
      LIMITE_BLOQUEIOS_SEGUIDOS, interrompe. Resposta fora do padrão: depois de TENTATIVAS_ESTRUTURA, interrompe."""
    tentativa = indisponivel = bloqueios = fora_do_padrao = 0
    inicio = time.monotonic()
    while True:
        tentativa += 1
        REGISTRO_ACESSO["requisicoes"] += 1
        espera, opcoes = ESPERA_REPETICAO, {}
        if limite is not None:
            restante = max(limite - (time.monotonic() - inicio), 1.0)
            opcoes["timeout"] = httpx.Timeout(min(TIMEOUT_LEITURA, restante), connect=min(TIMEOUT_CONEXAO, restante))
        try:
            resposta = cliente.request("GET" if corpo is None else "POST", endereco, json=corpo, **opcoes)
        except httpx.RequestError as erro:
            motivo = f"o portal não respondeu ({type(erro).__name__})"
        else:
            codigo = resposta.status_code
            motivo = f"HTTP {codigo}"
            if codigo == 200:
                try:
                    conteudo = ler(resposta)
                except ValueError:                  # a resposta deveria ser JSON e não é
                    conteudo = None
                if conteudo is not None:
                    dormir(PAUSA_ENTRE_REQUISICOES)
                    return conteudo
                motivo = "resposta fora do padrão esperado"
                if any(marca in resposta.text for marca in MARCAS_DESAFIO):
                    codigo = 403
            if codigo in (404, 410):
                indisponivel += 1
                if indisponivel >= TENTATIVAS_INDISPONIVEL:
                    return None
            elif codigo in (401, 403):
                bloqueios += 1
                REGISTRO_ACESSO["bloqueios"] += 1
                motivo = "bloqueio ou desafio anti-robô"
                if bloqueios >= LIMITE_BLOQUEIOS_SEGUIDOS:
                    raise BloqueioDeAcesso(f"{motivo} em {endereco}, {bloqueios} vezes")
            elif codigo in (408, 429) or codigo >= 500:
                pedido = resposta.headers.get("Retry-After", "")
                espera = max(espera, int(pedido) if pedido.isdigit() else 0)   # o servidor pediu uma espera maior
            else:                                   # a página mudou, ou o portal recusa o pedido (HTTP 400, por exemplo)
                fora_do_padrao += 1
                if fora_do_padrao >= TENTATIVAS_ESTRUTURA:
                    raise EstruturaInesperada(f"{motivo} em {endereco}, {fora_do_padrao} vezes")
        if limite is not None and time.monotonic() - inicio + espera >= limite:
            print(f"  {AVISO} [tentativa {tentativa}] {motivo} em {endereco}: fim do tempo do ato ({LIMITE_POR_ATO} s)")
            dormir(espera)
            raise AtoNaoCarregado(f"{motivo}, em {tentativa} tentativa(s)")
        REGISTRO_ACESSO["tentativas_repetidas"] += 1
        print(f"  {AVISO} [tentativa {tentativa}] {motivo} em {endereco}: nova tentativa em {espera} s")
        dormir(espera)


def abrir_ato(cliente, numero):
    """A página e a ficha do ato, com LIMITE_POR_ATO segundos para as duas juntas. None: página inexistente no portal."""
    inicio = time.monotonic()
    pagina = acessar(cliente, f"{URL_ATO}{numero}", ler_pagina, limite=LIMITE_POR_ATO)
    if pagina is None:
        return None, None
    restante = max(LIMITE_POR_ATO - (time.monotonic() - inicio), 1)
    return pagina, acessar(cliente, f"{URL_FICHA}{numero}", ler_ficha, limite=restante)
```

### A.2. Leitura da lista, da ficha e da página

```python
def pedido_da_lista(governo, pagina, itens=None):
    """Corpo do pedido da lista: todos os atos do período do governo, sem nenhum outro filtro."""
    return {"TextoAcordo": "", "TipoAcordo": "", "IdTipoData": 1, "DataInicial": GOVERNOS[governo]["data_inicial"],
            "DataFinal": GOVERNOS[governo]["data_final"], "Pagina": pagina, "TamanhoPagina": itens or ITENS_POR_PAGINA}


def ler_lista(resposta):
    """Uma página da lista: {'Page', 'Count', 'TotalCount', 'TotalPages', 'Items'}."""
    dados = resposta.json()
    return dados if isinstance(dados.get("Items"), list) and "TotalCount" in dados else None


def ler_ficha(resposta):
    """Os dados do ato que alimentam a página dele no portal."""
    dados = resposta.json()
    return dados if isinstance(dados, dict) and "outras" in (dados.get("acordo") or {}) else None


def ler_pagina(resposta):
    """A página do ato, sem os textos que não se veem e com o marcador no lugar dos campos vazios do portal."""
    pagina = BeautifulSoup(resposta.text, "lxml")
    if not (pagina.h1 and pagina.select_one(SELETORES["identificacao"])):
        return None
    for enfeite in pagina.select(SELETORES["enfeites"]):   # iniciais da bandeira e textos para leitor de tela
        enfeite.decompose()
    for vazio in pagina.select(SELETORES["vazio"]):        # "—" ou "Dados indisponíveis"
        vazio.string = NAO_INFORMADO
    for valor in pagina.select(SELETORES["valor"]):        # campo em branco ou só com um traço
        if not any(c.isalnum() for c in valor.get_text()):
            valor.string = NAO_INFORMADO
    return pagina
```

### A.3. Identificação integral e conferência

```python
LARGURA_ZERO = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"))


def normalizar(texto):
    """Só as normalizações da seção 4.8 da skill."""
    return " ".join(unicodedata.normalize("NFC", texto or "").translate(LARGURA_ZERO).split())


def texto_de(elemento):
    """Texto visível de um elemento da página; se não houver nada, o marcador."""
    return (normalizar(elemento.get_text(" ")) if elemento else "") or NAO_INFORMADO


def nome_completo(item):
    """País com o nome oficial, ou signatário com o cargo: China (República Popular da China)."""
    nome, detalhe = item.select_one(".pp-envolvido__nome"), item.select_one(".pp-envolvido__oficial")
    if nome is None:                                       # signatário sem nome no portal: o marcador já está no lugar
        return texto_de(item)
    return texto_de(nome) + (f" ({texto_de(detalhe)})" if detalhe else "")


def ler_identificacao(pagina):
    """Toda a seção "Identificação" do ato, campo por campo, com os rótulos e a ordem do portal."""
    secao, campos, autoridade = pagina.select_one(SELETORES["identificacao"]), {}, ""
    for bloco in secao.select(".pp-kv, .pp-partes-multi"):
        if "pp-partes-multi" in bloco["class"]:            # quadro dos multilaterais em que o Brasil é depositário
            partes = []
            for linha in bloco.select(".pp-partes-multi__linha"):
                parte = {"Parte": nome_completo(linha)}
                for legenda in linha.select(".pp-legenda"):
                    rotulo = texto_de(legenda)
                    legenda.extract()
                    parte[rotulo] = None
                colunas = linha.find_all("div", recursive=False)[1:]
                partes.append(dict(zip(parte, [parte["Parte"], *map(texto_de, colunas)], strict=True)))
            campos[texto_de(bloco.select_one(".pp-partes-multi__cab"))] = partes
            continue
        rotulo, valor = texto_de(bloco.select_one(".pp-kv__rotulo")), bloco.select_one(".pp-kv__valor")
        if rotulo.startswith("Autoridade Signatária"):
            autoridade = rotulo
        elif rotulo == "Cargo":                            # o portal repete "Cargo"; aqui o campo diz de quem é
            rotulo = autoridade.replace("Autoridade Signatária", "Cargo")
        if rotulo in campos:
            raise EstruturaInesperada(f"rótulo repetido na Identificação: {rotulo}")
        itens = valor.select(".pp-envolvido__texto, .pp-signatario")
        campos[rotulo] = "; ".join(map(nome_completo, itens)) or texto_de(valor)

    vinculados = []                                        # quadro "Atos vinculados", quando existe
    for bloco in secao.select(".pp-vinculos__bloco"):
        vinculo = normalizar(bloco.select_one(".pp-vinculos__legenda").get_text()).rstrip(":")
        titulos = [texto_de(coluna) for coluna in bloco.select("thead th")]
        for linha in bloco.select("tbody tr"):
            colunas = dict(zip(titulos, map(texto_de, linha.select("td")), strict=True))
            colunas.pop("Ações", None)                     # só o botão que abre o ato em outra aba
            vinculados.append({"Vínculo": vinculo, **colunas})
        for elo in bloco.select(".pp-cadeia__elo"):
            situacao = [texto_de(etiqueta) for etiqueta in elo.select(".pp-chip")]
            vinculados.append({"Vínculo": vinculo, "Tipo de Vínculo": texto_de(elo.select_one(".pp-cadeia__rotulo")),
                               "Nº": texto_de(elo.select_one(".pp-cadeia__numero")),
                               "Nome do Ato": texto_de(elo.select_one(".pp-cadeia__titulo")),
                               **({"Situação": " · ".join(situacao)} if situacao else {}),
                               "Data do Ato": texto_de(elo.select_one(".pp-cadeia__data"))})
    if vinculados:
        campos["Atos vinculados"] = vinculados
    return campos


def valores(dado):
    """Todos os textos de um campo, inclusive os que estão em listas e quadros (sem a legenda "Vínculo")."""
    if isinstance(dado, dict):
        return [v for chave, item in dado.items() if chave != "Vínculo" for v in valores(item)]
    return [v for item in dado for v in valores(item)] if isinstance(dado, list) else [dado]


def conferir_identificacao(pagina, campos):
    """A seção inteira, na ordem do portal, tem de estar no registro: mesmas letras e números, nem mais nem menos.
    Fora da conta ficam só os rótulos (conferidos em número), os títulos dos quadros e o botão de cada linha."""
    secao = BeautifulSoup(str(pagina.select_one(SELETORES["identificacao"])), "lxml")
    rotulos = len(secao.select(".pp-kv__rotulo, .pp-partes-multi"))
    for fora in secao.select(".pp-secao__cab, .pp-kv__rotulo, .pp-partes-multi__cab, .pp-legenda, .pp-sobretitulo, "
                             ".pp-vinculos__legenda, thead, .pp-tabela__col-acoes"):
        fora.decompose()

    def letras(texto):
        return "".join(c for c in normalizar(texto) if c.isalnum())

    if len(campos) - ("Atos vinculados" in campos) != rotulos:
        raise FalhaDeIntegralidade(f"a página tem {rotulos} campos, e o registro, {len(campos)}")
    if letras(secao.get_text(" ")) != letras(" ".join(valores(campos))):
        raise FalhaDeIntegralidade("o texto da Identificação não é idêntico ao da página")
```

### A.4. Montagem do ato e comparação das três leituras

```python
def data_br(iso):
    """2026-12-16 -> 16/12/2026, como o portal mostra."""
    return "/".join(reversed(iso[:10].split("-"))) if iso else NAO_INFORMADO


def ler_partes(ficha):
    """Com quem o ato foi celebrado: países, blocos, organizações e órgãos, cada parte uma vez."""
    partes = {}
    for parte in ficha["acordo"]["outras"]:
        partes.setdefault(parte["id"], {"nome": normalizar(parte["nome"]) or NAO_INFORMADO,
                                        "nome_oficial": normalizar(parte["oficial"]) or NAO_INFORMADO,
                                        "tipo": TIPOS_DE_PARTE.get(parte["categoria"], NAO_INFORMADO)})
    return list(partes.values()) or [{"nome": NAO_INFORMADO, "nome_oficial": NAO_INFORMADO, "tipo": NAO_INFORMADO}]


def partes_da_lista(item):
    """As partes como a lista as escreve ("ALADI, Argentina"), para o ato sem ficha: sem nome oficial nem tipo."""
    nomes = re.split(r", (?![a-zà-ÿ])", normalizar(item["OutrasPartes"]))
    return [{"nome": nome or NAO_INFORMADO, "nome_oficial": NAO_INFORMADO, "tipo": NAO_INFORMADO}
            for nome in dict.fromkeys(nomes)]


def ler_pdfs(pagina):
    """Um link por idioma: o português sempre primeiro, e os demais na ordem do portal."""
    botoes = [a for a in pagina.select(SELETORES["pdfs"]) if CAMINHO_PDF in a["href"]]
    links = {texto_de(a): SITE + a["href"] for a in botoes}
    if len(links) != len(botoes):
        raise EstruturaInesperada("dois PDFs com o mesmo nome no ato")
    return dict(sorted(links.items(), key=lambda link: link[0] != "PDF em Português")) or {"PDF": NAO_INFORMADO}


def campos_ausentes(ato):
    """Nomes dos campos do registro em que há `não informado`."""
    ausentes = [c for c in ("titulo", "data_celebracao", "data_celebracao_brasil", "status") if ato[c] == NAO_INFORMADO]
    ausentes += ["partes"] * (ato["partes"][0]["nome"] == NAO_INFORMADO)
    ausentes += ["links_pdf"] * (NAO_INFORMADO in ato["conteudo"]["links_pdf"].values())
    return ausentes + [f"identificacao: {campo}" for campo, valor in ato["conteudo"]["identificacao"].items()
                       if NAO_INFORMADO in valores(valor)]


def montar_ato(item, pagina, ficha):
    """O registro do ato no banco, com as três leituras: a lista (item), a página e a ficha.
    Sem página (HTTP 404/410 persistente), fica o que a lista traz, e o resto é `não informado`."""
    identificacao, links = {"Identificação": NAO_INFORMADO}, {"PDF": NAO_INFORMADO}
    if pagina:
        identificacao, links = ler_identificacao(pagina), ler_pdfs(pagina)
        conferir_identificacao(pagina, identificacao)
    ato = {
        "numero_serie": str(item["Id"]),
        "titulo": normalizar(item["Titulo"]) or NAO_INFORMADO,
        "partes": ler_partes(ficha) if ficha else partes_da_lista(item),
        "data_celebracao": data_br(item["DataCelebracao"]),
        "data_celebracao_brasil": identificacao.get("Data de celebração pelo Brasil",
                                                    identificacao.get("Data da celebração", NAO_INFORMADO)),
        "status": normalizar(item["Vigencia"]) or NAO_INFORMADO,
        "link": f"{SITE}{URL_ATO}{item['Id']}",
        "conteudo": {"links_pdf": links, "identificacao": identificacao},
    }
    return ato | {"campos_nao_informados": campos_ausentes(ato)}


def divergencias(ato, pagina, ficha):
    """O que não coincide entre a lista, a página e a ficha do mesmo ato (deve ser vazio)."""
    pares = {"numero_serie": (ato["numero_serie"], ato["conteudo"]["identificacao"].get("Nº de Série")),
             "titulo (página)": (ato["titulo"], texto_de(pagina.h1)),
             "status (página)": (ato["status"], texto_de(pagina.select(SELETORES["etiquetas"])[-1]))}
    if ficha:
        acordo = ficha["acordo"]
        pdfs = {SITE + CAMINHO_PDF + str(i["pdf"]["id"]) for i in acordo["idiomasAutenticos"] if i["pdf"]}
        pares |= {"titulo (ficha)": (ato["titulo"], normalizar(acordo["titulo"]) or NAO_INFORMADO),
                  "status (ficha)": (ato["status"], normalizar(acordo["vigenciaLabel"]) or NAO_INFORMADO),
                  "links_pdf (ficha)": (set(ato["conteudo"]["links_pdf"].values()) - {NAO_INFORMADO}, pdfs)}
    return {campo: par for campo, par in pares.items() if par[0] != par[1]}
```
