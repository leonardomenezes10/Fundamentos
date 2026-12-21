# Relatório das alterações — Notas à Imprensa do MRE, governo Bolsonaro, 2019 e 2020

Gerado por `gerar_json.py` em 14/12/2026, 22:33 (horário de Brasília), por comando do pesquisador de 14/12/2026, a partir de `notas_mre_2019_2020.csv` (SHA-256 `7e8c17a931744996317e0c88a2edf4dc973c643142bdc023391612821db6cde9`; 489 notas: 317 de 2019 e 172 de 2020).

Arquivos gerados: `notas_mre_2019.json` (317 notas; SHA-256 `5b9802638d876ef0226195ee37ae72341030dfcf189d9f90ef4df6e51b9ed80d`); `notas_mre_2020.json` (172 notas; SHA-256 `5179926fa0c6fb354022ca5cad9d5e9164d81fa85dd7cbbd8f91c6baa0ad0cba`).

O Excel cortou em 32.765 caracteres o corpo de 8 notas. As outras 481 foram copiadas sem nenhuma alteração (seção de verificações). Só as 8 notas abaixo foram alteradas, e só elas têm o campo `observacao` nos JSON.

## Resumo

| id | Data | Título | O que foi feito | Fonte do complemento | Idioma | Corpo antes | Corpo depois |
|---|---|---|---|---|---|---:|---:|
| 2019-170 | 29/06/2019 | Declaração de Osaka dos Líderes do G20 | nenhuma fonte utilizável: corpo mantido (Regra 3) | — | — | 32.765 | 32.765 |
| 2019-287 | 14/11/2019 | XI Cúpula do BRICS – Declaração de Brasília | complementada em inglês, com marcador (Regra 3) | worldjpn.net | inglês | 32.765 | 57.797 |
| 2019-304 | 05/12/2019 | MERCOSUL – Documentos adotados na Cúpula do Vale dos Vinhedos – Bento Gonçalves, 5 de de… | complementada, junção direta (Regra 3) | documentos.mercosur.int (2 PDFs) | português | 32.765 | 37.188 |
| 2020-013 | 25/01/2020 | Comunicado Conjunto Brasil-Índia por ocasião da Visita de Estado do Presidente da Repúbl… | tradução cortada retirada (Regra 2) | — | — | 32.765 | 27.329 |
| 2020-073 | 02/07/2020 | Comunicado Conjunto de Presidentes dos Estados Partes do MERCOSUL e Estados Associados -… | tradução cortada retirada (Regra 2) | — | — | 32.765 | 15.941 |
| 2020-125 | 20/10/2020 | Texto do Protocolo ao Acordo de Comércio e Cooperação Econômica entre o Governo da Repúb… | complementada, junção direta (Regra 3) | planalto.gov.br | português | 32.765 | 93.253 |
| 2020-141 | 17/11/2020 | Declaração de Moscou da XII Cúpula do BRICS | complementada em inglês, com marcador (Regra 3) | worldjpn.net | inglês | 32.765 | 78.450 |
| 2020-148 | 22/11/2020 | Declaração de Líderes do G20 da Cúpula de Riade – 22/11/2020 | complementada em inglês, com marcador (Regra 3) | worldjpn.net | inglês | 32.765 | 39.997 |

## As 8 notas alteradas

### 2019-170 — Declaração de Osaka dos Líderes do G20

- **Data:** 29/06/2019
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-osaka-dos-lideres-do-g20
- **Tamanho do corpo:** 32.765 → 32.765 caracteres.
- **Fontes tentadas, na ordem do prompt:**

  1. https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-osaka-dos-lideres-do-g20 (português) — falhou: conteúdo restrito: a página redireciona para o login do portal
  2. https://www.mofa.go.jp/policy/economy/g20_summit/osaka19/en/documents/final_g20_osaka_leaders_declaration.html (inglês) — falhou: HTTP 403

- **O que foi feito:** nenhuma das fontes indicadas pôde ser usada, e o corpo ficou como está no CSV, sem invenção, resumo ou tradução de texto (Regra 3, item 6).
- **Observação gravada:** Corpo incompleto: cortado em 32.765 caracteres na origem; não foi possível obter o texto completo
- **Últimos 200 caracteres do corpo (onde o corte ocorreu):**

```text
ndo Global para o combate à AIDS, Tuberculose e Malária. 33. Vamos acelerar os esforços com base na Abordagem Única de Saúde para combater a resistência antimicrobiana (AMR). Reconhecendo o relatório 
```

- **Problemas:** fonte 1: conteúdo restrito: a página redireciona para o login do portal; fonte 2: HTTP 403.

### 2019-287 — XI Cúpula do BRICS – Declaração de Brasília

- **Data:** 14/11/2019
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-brasilia-11-cupula-do-brics
- **Tamanho do corpo:** 32.765 → 57.797 caracteres.
- **Fontes tentadas, na ordem do prompt:**

  1. https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-brasilia-11-cupula-do-brics (português) — falhou: conteúdo restrito: a página redireciona para o login do portal
  2. https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html (inglês) — usada

- **O que foi feito:** texto original em inglês, sem tradução, do início do parágrafo 54, em que o corte ocorreu, até o fim do documento, depois do marcador; o corpo do CSV foi mantido inteiro antes dele.
- **Fonte usada:** https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html · **idioma do complemento:** inglês.
- **Observação gravada:** Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto original em inglês, sem tradução, extraído de https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html, do início do parágrafo 54, em que o corte ocorreu, até o fim do documento, com os anexos que a fonte traz; o texto em português anterior ao corte foi mantido, e o complemento vem depois do marcador [COMPLEMENTO – …]. Fontes anteriores não utilizáveis: https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-brasilia-11-cupula-do-brics (conteúdo restrito: a página redireciona para o login do portal).
- **Conferência do ponto de corte** (início do mesmo parágrafo no CSV e na fonte):

  No corpo do CSV:

```text
54. Reconhecemos a Nova Revolução Industrial (NIR) como uma oportunidade crítica de desenvolvimento, da qual todos os países devem se beneficiar igualmente, ao mesmo tempo em que notamos os desafios por ela trazidos. Tomamos nota, com satisfação, do progresso na impl
```

  Na fonte:

```text
54. We recognize the New Industrial Revolution (NIR) as a critical development opportunity from which all countries must benefit equally, while acknowledging the challenges it brings. We note with satisfaction the progress in the implementation of the Johannesburg Summit decision to commence the ful
```

  Bloco anterior a ele na fonte:

```text
53. We welcome the outcomes of the 5th Meeting of the BRICS Ministers of Communication. We will continue to strengthen joint activities among BRICS countries, create new cooperation opportunities and 
```

- **200 caracteres antes do ponto de junção (fim do corpo do CSV):**

```text
idade crítica de desenvolvimento, da qual todos os países devem se beneficiar igualmente, ao mesmo tempo em que notamos os desafios por ela trazidos. Tomamos nota, com satisfação, do progresso na impl
```

- **200 caracteres depois do ponto de junção (começo do complemento):**

```text
 [COMPLEMENTO – texto original em inglês extraído de https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html, a partir do parágrafo 54:] 54. We recognize the New Industrial Revolution (NIR) as a 
```

- **Fim do corpo final (200 caracteres; última parte da fonte):**

```text
-science Projects - 4-6 December 2019 (Shanghai) 3.6th Meeting of BRICS Sherpas/Sous-Sherpas - 12-13 December 2019 (Brasília) In total, 116 meetings will have been held under Brazil´s BRICS Chairship.
```

- **Problemas:** fonte 1 não utilizável (conteúdo restrito: a página redireciona para o login do portal).

### 2019-304 — MERCOSUL – Documentos adotados na Cúpula do Vale dos Vinhedos – Bento Gonçalves, 5 de dezembro de 2019

- **Data:** 05/12/2019
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/mercosul-documentos-adotados-na-cupula-do-vale-dos-vinhedos-bento-goncalves-5-de-dezembro-de-2019
- **Tamanho do corpo:** 32.765 → 37.188 caracteres.
- **Fontes tentadas, na ordem do prompt:**

  1. https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/mercosul-documentos-adotados-na-cupula-do-vale-dos-vinhedos-bento-goncalves-5-de-dezembro-de-2019 (português) — falhou: conteúdo restrito: a página redireciona para o login do portal
  2. https://documentos.mercosur.int/simfiles/declaraciones/75391_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20IL%C3%8DCITOS%20TRANSFRONTEIRI%C3%87OS%20NO%20MERCOSUL_PT.pdf (português) — usada
     + https://documentos.mercosur.int/simfiles/declaraciones/75392_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20O%20CAMINHO%20DAS%20MISS%C3%95ES%20_PT.pdf (português) — usada: Declaração sobre o Caminho dos Jesuítas, inteira

- **O que foi feito:** os últimos 150 caracteres do corpo do CSV foram encontrados uma única vez na fonte, com espaços normalizados, no item 10 da Declaração Presidencial sobre Ilícitos Transfronteiriços no MERCOSUL; o texto que vem depois deles na fonte foi colado logo após o último caractere do corpo, sem marcador, com os parágrafos juntados por um espaço.
- **Fonte usada:** https://documentos.mercosur.int/simfiles/declaraciones/75391_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20IL%C3%8DCITOS%20TRANSFRONTEIRI%C3%87OS%20NO%20MERCOSUL_PT.pdf e https://documentos.mercosur.int/simfiles/declaraciones/75392_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20O%20CAMINHO%20DAS%20MISS%C3%95ES%20_PT.pdf · **idioma do complemento:** português.
- **Observação gravada:** Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto que faltava, em português, extraído de https://documentos.mercosur.int/simfiles/declaraciones/75391_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20IL%C3%8DCITOS%20TRANSFRONTEIRI%C3%87OS%20NO%20MERCOSUL_PT.pdf (Declaração Presidencial sobre Ilícitos Transfronteiriços no MERCOSUL) e https://documentos.mercosur.int/simfiles/declaraciones/75392_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20O%20CAMINHO%20DAS%20MISS%C3%95ES%20_PT.pdf (Declaração Presidencial sobre o Caminho dos Jesuítas na América do Sul; o nome do arquivo fala em "Caminho das Missões"), a partir do ponto exato do corte, no item 10 da Declaração Presidencial sobre Ilícitos Transfronteiriços no MERCOSUL: o trecho final do corpo foi encontrado na fonte, e o complemento foi colado logo depois dele, sem marcador. Em seguida, acrescentada inteira a Declaração Presidencial sobre o Caminho dos Jesuítas na América do Sul, a partir do título em maiúsculas, como os outros documentos da nota. Fontes anteriores não utilizáveis: https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/mercosul-documentos-adotados-na-cupula-do-vale-dos-vinhedos-bento-goncalves-5-de-dezembro-de-2019 (conteúdo restrito: a página redireciona para o login do portal).
- **Conferência do ponto de corte** (início do mesmo parágrafo no CSV e na fonte):

  No corpo do CSV:

```text
10. Destacaram a 
```

  Na fonte:

```text
10. Destacaram a necessidade de fomentar a cooperação entre forças de segurança pública dos Estados Partes do MERCOSUL, incluindo o intercâmbio de informações para fins de inteligência e de boas práticas, com vistas a combater o crime organizado transnacional. 11. Recordaram a relevância do Sistema 
```

  Bloco anterior a ele na fonte:

```text
de marco para a cooperação policial.
```

- **Conferência do texto anterior ao corte:** com os espaços normalizados, todo o texto da fonte anterior ao ponto de junção (2.893 caracteres, desde o começo do documento) é idêntico ao trecho final do corpo do CSV.

- **200 caracteres antes do ponto de junção (fim do corpo do CSV):**

```text
es do MERCOSUL”, o qual impacta positivamente a vida dos cidadãos do bloco, ao reforçar a segurança nas regiões de fronteira pelo estabelecimento de marco para a cooperação policial. 10. Destacaram a 
```

- **200 caracteres depois do ponto de junção (começo do complemento):**

```text
necessidade de fomentar a cooperação entre forças de segurança pública dos Estados Partes do MERCOSUL, incluindo o intercâmbio de informações para fins de inteligência e de boas práticas, com vistas a
```

- **Segunda junção (fim da Declaração sobre Ilícitos e começo da Declaração sobre o Caminho dos Jesuítas), 200 caracteres antes e 200 depois:**

```text
 e a mobilizar diferentes setores de seus governos para continuar a debater o tema e a tornar incessantes os esforços de prevenção e de repressão dos ilícitos transfronteiriços no âmbito do MERCOSUL. 
```

```text
DECLARAÇÃO PRESIDENCIAL SOBRE O CAMINHO DOS JESUÍTAS NA AMÉRICA DO SUL Os Presidentes da República Argentina, Mauricio Macri; da República Federativa do Brasil, Jair Messias Bolsonaro; da República do
```

- **Fim do corpo final (200 caracteres; última parte da fonte):**

```text
Turismo e Cultura sobre o referido Caminho, considerados os ganhos econômicos e culturais decorrentes de sua implementação, e instruíram seus governos a prosseguir nos esforços para sua concretização.
```

- **Problemas:** fonte 1 não utilizável (conteúdo restrito: a página redireciona para o login do portal).

### 2020-013 — Comunicado Conjunto Brasil-Índia por ocasião da Visita de Estado do Presidente da República Federativa do Brasil à Índia (25-27 de janeiro de 2020)

- **Data:** 25/01/2020
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/comunicado-conjunto-brasil-india-por-ocasiao-da-visita-de-estado-do-presidente-da-republica-federativa-do-brasil-a-india-25-27-de-janeiro-de-2020
- **O que foi feito:** o corte de 32.765 caracteres caiu na tradução que vem depois do texto em português. O corpo foi cortado a partir do marcador `*** [versão em inglês]`, inclusive (posição 27.330), e os espaços do fim foram retirados (`rstrip`). O texto em português, anterior ao marcador, ficou sem nenhuma alteração.
- **Fonte:** nenhuma (nada foi acrescentado).
- **Tamanho do corpo:** 32.765 → 27.329 caracteres (esperado: 27.329).
- **Observação gravada:** Removida a tradução (inglês/espanhol), que estava cortada na origem pelo limite de 32.765 caracteres do Excel. Mantida apenas a versão em português, íntegra.
- **200 caracteres antes do corte (fim do texto mantido):**

```text
ra especial concedida a ele e ao povo da República Federativa do Brasil por ocasião das celebrações do 71º Dia da República da Índia, bem como a calorosa hospitalidade conferida a ele e sua delegação.
```

- **200 caracteres depois do corte (começo do trecho retirado):**

```text
*** [versão em inglês] India-Brazil Joint Statement during the State Visit of the President of the Federative Republic of Brazil to India (25-27 January 2020) The President of the Federative Republic 
```

- **Problemas:** nenhum.

### 2020-073 — Comunicado Conjunto de Presidentes dos Estados Partes do MERCOSUL e Estados Associados - Assunção, 2 de julho de 2020

- **Data:** 02/07/2020
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/comunicado-conjunto-de-presidente-dos-estados-partes-do-mercosul-e-estados-associados-assuncao-2-de-julho-de-2020
- **O que foi feito:** o corte de 32.765 caracteres caiu na tradução que vem depois do texto em português. O corpo foi cortado a partir do marcador `COMUNICADO CONJUNTO DE PRESIDENTES DE LOS ESTADOS PARTES DEL MERCOSUR`, inclusive (posição 15.944), e os espaços do fim foram retirados (`rstrip`, que também retira o espaço não separável U+00A0 antes do marcador). O texto em português, anterior ao marcador, ficou sem nenhuma alteração.
- **Fonte:** nenhuma (nada foi acrescentado).
- **Tamanho do corpo:** 32.765 → 15.941 caracteres (esperado: 15.941).
- **Observação gravada:** Removida a tradução (inglês/espanhol), que estava cortada na origem pelo limite de 32.765 caracteres do Excel. Mantida apenas a versão em português, íntegra.
- **200 caracteres antes do corte (fim do texto mantido):**

```text
ível técnico de autoridades de saúde e coordenações nacionais, bem como de caráter político, para intercambiar experiências e boas práticas que contribuam para mitigar o impacto da pandemia na região.
```

- **200 caracteres depois do corte (começo do trecho retirado):**

```text
COMUNICADO CONJUNTO DE PRESIDENTES DE LOS ESTADOS PARTES DEL MERCOSUR Y ESTADOS ASOCIADOS   Los Presidentes de la República Argentina, Alberto Fernández; de la República Federativa de Brasil, Jair Mes
```

- **Problemas:** nenhum.

### 2020-125 — Texto do Protocolo ao Acordo de Comércio e Cooperação Econômica entre o Governo da República Federativa do Brasil e o Governo dos Estados Unidos da América Relacionado a Regras Comerciais e de Transparência

- **Data:** 20/10/2020
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/texto-do-protocolo-ao-acordo-de-comercio-e-cooperacao-economica-entre-o-governo-da-republica-federativa-do-brasil-e-o-governo-dos-estados-unidos-da-america-relacionado-a-regras-comerciais-e-de-transparencia
- **Tamanho do corpo:** 32.765 → 93.253 caracteres.
- **Fontes tentadas, na ordem do prompt:**

  1. https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/texto-do-protocolo-ao-acordo-de-comercio-e-cooperacao-economica-entre-o-governo-da-republica-federativa-do-brasil-e-o-governo-dos-estados-unidos-da-america-relacionado-a-regras-comerciais-e-de-transparencia (português) — falhou: conteúdo restrito: a página redireciona para o login do portal
  2. https://planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/D11092.htm (português) — usada

- **O que foi feito:** os últimos 150 caracteres do corpo do CSV foram encontrados uma única vez na fonte, com espaços normalizados, no Artigo 14 do Anexo I; o texto que vem depois deles na fonte foi colado logo após o último caractere do corpo, sem marcador, com os parágrafos juntados por um espaço.
- **Fonte usada:** https://planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/D11092.htm (texto oficial do Protocolo promulgado pelo Decreto nº 11.092/2022) · **idioma do complemento:** português.
- **Observação gravada:** Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto que faltava, em português, extraído de https://planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/D11092.htm (texto oficial do Protocolo promulgado pelo Decreto nº 11.092/2022), a partir do ponto exato do corte, no Artigo 14 do Anexo I: o trecho final do corpo foi encontrado na fonte, e o complemento foi colado logo depois dele, sem marcador. Fontes anteriores não utilizáveis: https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/texto-do-protocolo-ao-acordo-de-comercio-e-cooperacao-economica-entre-o-governo-da-republica-federativa-do-brasil-e-o-governo-dos-estados-unidos-da-america-relacionado-a-regras-comerciais-e-de-transparencia (conteúdo restrito: a página redireciona para o login do portal).
- **Conferência do ponto de corte** (início do mesmo parágrafo no CSV e na fonte):

  No corpo do CSV:

```text
Artigo 14:  Orientação Administrativa  Cada Parte deverá adotar ou manter procedimento administrativo por meio do qual uma repartição aduaneira em seu território possa solicitar que a autoridade apropriada na administração aduaneira forneça orientação acerca da devida aplicação de leis, regulamentos
```

  Na fonte:

```text
Artigo 14 Orientação Administrativa 1. Cada Parte deverá adotar ou manter procedimento administrativo por meio do qual uma repartição aduaneira em seu território possa solicitar que a autoridade apropriada na administração aduaneira forneça orientação acerca da devida aplicação de leis, regulamentos
```

  Bloco anterior a ele na fonte:

```text
6. Cada Parte deverá permitir que os comerciantes apresentem, por meio eletrônico, as petições de revisão ou de recurso administrativo a serem analisadas pelas autoridades aduaneiras.
```

- **Conferência do texto anterior ao corte:** com os espaços normalizados, os últimos 305 caracteres do corpo do CSV (de 31.915) são idênticos aos da fonte imediatamente antes do ponto de junção. Antes deles, a primeira diferença (de trás para a frente; a diferença fica entre o 70º e o 71º caractere de cada trecho):

  No CSV:

```text
e de a transação ser prospectiva, pendente ou já haver sido completada. A autoridade apropriada de u
```

  Na fonte:

```text
e a transação ser prospectiva, pendente ou já haver sido completada. 2. A autoridade apropriada de u
```

- **200 caracteres antes do ponto de junção (fim do corpo do CSV):**

```text
 caso o tratamento aduaneiro adotado ou proposto pela repartição aduaneira para a transação seja inconsistente com o tratamento aduaneiro adotado para transações que sejam idênticas em todos seus aspe
```

- **200 caracteres depois do ponto de junção (começo do complemento):**

```text
ctos materiais, inclusive por outra repartição aduaneira no território da Parte. 3. Cada Parte deverá disponibilizar em um sítio eletrônico gratuito e publicamente acessível a orientação fornecida em 
```

- **Fim do corpo final (200 caracteres; última parte da fonte):**

```text
lação dessa Parte e conforme aplicado na área pertinente do direito nessa Parte; ou c. qualquer outro indivíduo de uma Parte definida como "funcionário público" de acordo com a legislação dessa Parte.
```

- **Problemas:** fonte 1 não utilizável (conteúdo restrito: a página redireciona para o login do portal).

### 2020-141 — Declaração de Moscou da XII Cúpula do BRICS

- **Data:** 17/11/2020
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-moscou-da-xii-cupula-do-brics
- **Tamanho do corpo:** 32.765 → 78.450 caracteres.
- **Fontes tentadas, na ordem do prompt:**

  1. https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-moscou-da-xii-cupula-do-brics (português) — falhou: conteúdo restrito: a página redireciona para o login do portal
  2. https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html (inglês) — usada

- **O que foi feito:** texto original em inglês, sem tradução, do início do parágrafo 48, em que o corte ocorreu, até o fim do documento, depois do marcador; o corpo do CSV foi mantido inteiro antes dele.
- **Fonte usada:** https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html · **idioma do complemento:** inglês.
- **Observação gravada:** Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto original em inglês, sem tradução, extraído de https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html, do início do parágrafo 48, em que o corte ocorreu, até o fim do documento, com os anexos que a fonte traz; o texto em português anterior ao corte foi mantido, e o complemento vem depois do marcador [COMPLEMENTO – …]. Fontes anteriores não utilizáveis: https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-moscou-da-xii-cupula-do-brics (conteúdo restrito: a página redireciona para o login do portal).
- **Conferência do ponto de corte** (início do mesmo parágrafo no CSV e na fonte):

  No corpo do CSV:

```text
48. Atribuímos grande importância ao intercâmbio de informações sobre as medidas adotadas nacionalmente, bem como pacotes de estímulo de curto e médio prazos com o objetivo de mitigar efetivamente as consequências da crise atual e a plena implementação da Agenda 2030 para o Desenvolvimento Sustentáv
```

  Na fonte:

```text
48. We attach great importance to the information exchange on the nationally adopted measures as well as short-term and mid-term stimulus packages aimed at effectively mitigating the consequences of the current crisis and full implementation of the 2030 Agenda for Sustainable Development. Policy pri
```

  Bloco anterior a ele na fonte:

```text
47. We will strengthen our efforts as necessary to promptly navigate the BRICS countries towards strong, sustainable, balanced and inclusive economic development and growth in the post-COVID-19 era an
```

- **200 caracteres antes do ponto de junção (fim do corpo do CSV):**

```text
r efetivamente as consequências da crise atual e a plena implementação da Agenda 2030 para o Desenvolvimento Sustentável. As prioridades políticas em nossos países vão além dos objetivos imediatos de 
```

- **200 caracteres depois do ponto de junção (começo do complemento):**

```text
[COMPLEMENTO – texto original em inglês extraído de https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html, a partir do parágrafo 48:] 48. We attach great importance to the information exchange 
```

- **Fim do corpo final (200 caracteres; última parte da fonte):**

```text
r 2020 (VTC); 15.BRICS Forum on People-to-People and Cultural Exchanges 2020 (organized by China) – December 2020 (VTC). In total, [137] meetings will have been held under Russia's BRICS Chairmanship.
```

- **Problemas:** fonte 1 não utilizável (conteúdo restrito: a página redireciona para o login do portal).

### 2020-148 — Declaração de Líderes do G20 da Cúpula de Riade – 22/11/2020

- **Data:** 22/11/2020
- **Link:** https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-lideres-do-g20-da-cupula-de-riade-2013-16-e-17-11-2020
- **Tamanho do corpo:** 32.765 → 39.997 caracteres.
- **Fontes tentadas, na ordem do prompt:**

  1. https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-lideres-do-g20-da-cupula-de-riade-2013-16-e-17-11-2020 (português) — falhou: conteúdo restrito: a página redireciona para o login do portal
  2. https://worldjpn.net/documents/texts/G20/20201122.D1E.html (inglês) — usada

- **O que foi feito:** texto original em inglês, sem tradução, do início do parágrafo 30, em que o corte ocorreu, até o fim do documento, depois do marcador; o corpo do CSV foi mantido inteiro antes dele.
- **Fonte usada:** https://worldjpn.net/documents/texts/G20/20201122.D1E.html · **idioma do complemento:** inglês.
- **Observação gravada:** Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto original em inglês, sem tradução, extraído de https://worldjpn.net/documents/texts/G20/20201122.D1E.html, do início do parágrafo 30, em que o corte ocorreu, até o fim do documento, com os anexos que a fonte traz; o texto em português anterior ao corte foi mantido, e o complemento vem depois do marcador [COMPLEMENTO – …]. Fontes anteriores não utilizáveis: https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-lideres-do-g20-da-cupula-de-riade-2013-16-e-17-11-2020 (conteúdo restrito: a página redireciona para o login do portal).
- **Conferência do ponto de corte** (início do mesmo parágrafo no CSV e na fonte):

  No corpo do CSV:

```text
Reforçamos nossa determinação de conservar nosso meio ambiente marinho e terrestre antes da próxima Conferência das Partes (COP15) da Convenção sobre Diversidade Biológica (CDB). Lançamos a Plataforma Global do Acelerador de P&D de Recifes de Coral para conservar os recifes de coral e a Iniciativa G
```

  Na fonte:

```text
30. We strengthen our resolve to conserve our marine and terrestrial environment in advance of the upcoming Conference of the Parties (COP15) to the Convention on Biological Diversity (CBD). We launch the Global Coral Reef R&D Accelerator Platform to conserve coral reefs and the Global Initiative on
```

  Bloco anterior a ele na fonte:

```text
29. Environment, Energy, Climate: Preventing environmental degradation, conserving, sustainably using and restoring biodiversity, preserving our oceans, promoting clean air and clean water, responding
```

- **200 caracteres antes do ponto de junção (fim do corpo do CSV):**

```text
rter a degradação de solos. Com base nas iniciativas existentes, compartilhamos a ambição de alcançar uma redução, de forma voluntária, de 50 por cento de degradação do solo até 2040. Reafirmamos noss
```

- **200 caracteres depois do ponto de junção (começo do complemento):**

```text
 [COMPLEMENTO – texto original em inglês extraído de https://worldjpn.net/documents/texts/G20/20201122.D1E.html, a partir do parágrafo 30:] 30. We strengthen our resolve to conserve our marine and ter
```

- **Fim do corpo final (200 caracteres; última parte da fonte):**

```text
Saudi Arabia for hosting a successful Riyadh Summit and its contribution to the G20 process. We look forward to our next meetings in Italy in 2021, Indonesia in 2022, India in 2023 and Brazil in 2024.
```

- **Problemas:** fonte 1 não utilizável (conteúdo restrito: a página redireciona para o login do portal).

## Arquivos baixados

Gravados para auditoria em `/tmp/claude-1206/-home-lantri-leonardoferreira-codigo-Fundamentos/560e12d6-2c40-4a21-b4f1-525a7497599a/scratchpad/fontes_execucao`, fora do repositório (pasta temporária, que pode ser apagada pelo sistema). Cabeçalho `User-Agent` de navegador, como pede o prompt; uma requisição por vez, com pausa de 3 s; bloqueios e páginas de login não foram contornados.

| # | Nota | URL pedida | HTTP | Endereço final | Bytes | SHA-256 | Resultado |
|---|---|---|---|---|---:|---|---|
| 1 | 2019-170 | https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-osaka-dos-lideres-do-g20 | 200 | https://www.gov.br/mre/acl_users/credentials_cookie_auth/require_login?came_from=https%3… | 57.631 | `75e46ce8529af4d7…` | falhou: conteúdo restrito: a página redireciona para o login do portal |
| 2 | 2019-170 | https://www.mofa.go.jp/policy/economy/g20_summit/osaka19/en/documents/final_g20_osaka_leaders_declaration.html | 403 | https://www.mofa.go.jp/policy/economy/g20_summit/osaka19/en/documents/final_g20_osaka_le… | 505 | `42f9e30980a38d27…` | falhou: HTTP 403 |
| 3 | 2019-287 | https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/declaracao-de-brasilia-11-cupula-do-brics | 200 | https://www.gov.br/mre/acl_users/credentials_cookie_auth/require_login?came_from=https%3… | 57.640 | `811d7f8137dc7e39…` | falhou: conteúdo restrito: a página redireciona para o login do portal |
| 4 | 2019-287 | https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html | 200 | https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html | 60.113 | `7e21ac7b25fc4616…` | usada |
| 5 | 2019-304 | https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2019/mercosul-documentos-adotados-na-cupula-do-vale-dos-vinhedos-bento-goncalves-5-de-dezembro-de-2019 | 200 | https://www.gov.br/mre/acl_users/credentials_cookie_auth/require_login?came_from=https%3… | 57.808 | `aef8bbe80d0ab98d…` | falhou: conteúdo restrito: a página redireciona para o login do portal |
| 6 | 2019-304 | https://documentos.mercosur.int/simfiles/declaraciones/75391_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20IL%C3%8DCITOS%20TRANSFRONTEIRI%C3%87OS%20NO%20MERCOSUL_PT.pdf | 200 | https://documentos.mercosur.int/simfiles/declaraciones/75391_DECLARA%C3%87%C3%83O%20PRES… | 14.336 | `f3a197c75173d600…` | usada |
| 7 | 2019-304 | https://documentos.mercosur.int/simfiles/declaraciones/75392_DECLARA%C3%87%C3%83O%20PRESIDENCIAL%20SOBRE%20O%20CAMINHO%20DAS%20MISS%C3%95ES%20_PT.pdf | 200 | https://documentos.mercosur.int/simfiles/declaraciones/75392_DECLARA%C3%87%C3%83O%20PRES… | 47.504 | `07c77c1933ce8058…` | usada: Declaração sobre o Caminho dos Jesuítas, inteira |
| 8 | 2020-125 | https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/texto-do-protocolo-ao-acordo-de-comercio-e-cooperacao-economica-entre-o-governo-da-republica-federativa-do-brasil-e-o-governo-dos-estados-unidos-da-america-relacionado-a-regras-comerciais-e-de-transparencia | 200 | https://www.gov.br/mre/acl_users/credentials_cookie_auth/require_login?came_from=https%3… | 58.129 | `d56e13ed4a752d3f…` | falhou: conteúdo restrito: a página redireciona para o login do portal |
| 9 | 2020-125 | https://planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/D11092.htm | 200 | https://planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/d11092.htm | 235.511 | `d2f3518afbb45329…` | usada |
| 10 | 2020-141 | https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-moscou-da-xii-cupula-do-brics | 200 | https://www.gov.br/mre/acl_users/credentials_cookie_auth/require_login?came_from=https%3… | 57.646 | `d096ee508d38e58f…` | falhou: conteúdo restrito: a página redireciona para o login do portal |
| 11 | 2020-141 | https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html | 200 | https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html | 81.747 | `228ce4aaaa57960e…` | usada |
| 12 | 2020-148 | https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa/2020/declaracao-de-lideres-do-g20-da-cupula-de-riade-2013-16-e-17-11-2020 | 200 | https://www.gov.br/mre/acl_users/credentials_cookie_auth/require_login?came_from=https%3… | 57.721 | `9479cc4a9f27dce0…` | falhou: conteúdo restrito: a página redireciona para o login do portal |
| 13 | 2020-148 | https://worldjpn.net/documents/texts/G20/20201122.D1E.html | 200 | https://worldjpn.net/documents/texts/G20/20201122.D1E.html | 41.777 | `8b5581591b7d3517…` | usada |

## Verificações

| Verificação | Resultado | Detalhe |
|---|---|---|
| 1. Total e ordem das notas | OK | notas_mre_2019.json: 317 notas (esperadas 317), na mesma ordem do CSV; notas_mre_2020.json: 172 notas (esperadas 172), na mesma ordem do CSV |
| 2. Regra 1: notas íntegras idênticas ao CSV, campo a campo | OK | 481 notas fora de IDS_ALTERAVEIS comparadas (esperadas 481); diferentes: nenhuma |
| 3. Regra 2: tamanho e final das notas sem a tradução | OK | 2020-013: 27.329 caracteres (esperados 27.329), termina em "…alidade conferida a ele e sua delegação.": sim; 2020-073: 15.941 caracteres (esperados 15.941), termina em "…mitigar o impacto da pandemia na região.": sim |
| 4. Regra 3: corpo do CSV preservado no início e complementado | OK, com ressalva: 1 nota(s) sem complemento (2019-170), como prevê o item 6 da Regra 3 | 2019-170: startswith = True, corpo igual ao do CSV (32.765 caracteres), sem complemento: nenhuma fonte utilizável (Regra 3, item 6); 2019-287: startswith = True, 32.765 → 57.797 caracteres; 2019-304: startswith = True, 32.765 → 37.188 caracteres; 2020-125: startswith = True, 32.765 → 93.253 caracteres; 2020-141: startswith = True, 32.765 → 78.450 caracteres; 2020-148: startswith = True, 32.765 → 39.997 caracteres |
| 5. Campos | OK | titulo, data, corpo e link, nesta ordem, em todas as notas; observacao só nas 8 alteradas, depois deles; título, data e link das 8 alteradas iguais aos do CSV |
| 6. Os JSON abrem com json.load | OK | notas_mre_2019.json (UTF-8), notas_mre_2020.json (UTF-8) |
