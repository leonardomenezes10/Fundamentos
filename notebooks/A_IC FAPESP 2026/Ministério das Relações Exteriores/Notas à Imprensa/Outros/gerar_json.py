#!/usr/bin/env python3
"""Notas à Imprensa do MRE, governo Bolsonaro, 2019 e 2020: bancos JSON gerados a partir do CSV.

Comando do pesquisador de 14/12/2026 (prompt anexado à conversa). As notas de 2019 e 2020 não estão
públicas no site do MRE, e o pesquisador as reuniu no CSV `notas_mre_2019_2020.csv`, nesta pasta
(489 notas: 317 de 2019 e 172 de 2020). O Excel, de onde o CSV veio, cortou em 32.765 caracteres os
8 corpos mais longos. Este script:

  Regra 1  copia as 481 notas íntegras sem nenhuma alteração (título, data, corpo e link, caractere
           por caractere) e para com erro se alguma delas sair diferente do CSV;
  Regra 2  nas notas 2020-013 e 2020-073, em que o corte caiu na tradução que vem depois do texto em
           português, retira a tradução e mantém só o português, que está íntegro;
  Regra 3  nas notas 2019-170, 2019-287, 2019-304, 2020-125, 2020-141 e 2020-148, preserva o corpo do
           CSV e acrescenta depois dele o texto que falta, baixado das fontes indicadas no prompt, na
           ordem, até a primeira que funciona. Fonte em português em que o trecho final do corpo é
           encontrado: o complemento é colado logo depois do último caractere do corpo, sem marcador.
           Fonte em português sem esse trecho: marcador e texto desde o início do parágrafo ou artigo do
           corte. Fonte em inglês: o texto não é traduzido; vem depois de um marcador, do início do
           parágrafo do corte até o fim do documento, com os anexos. Sem fonte que funcione, o corpo
           fica como está, com a observação de corpo incompleto.

Grava notas_mre_2019.json e notas_mre_2020.json na pasta `Governo Bolsonaro`, ao lado desta, e
relatorio_alteracoes.md nesta pasta (`Outros`; organização em pastas: comando de 15/12/2026).

Uso, de dentro desta pasta:
    python gerar_json.py [--pasta-fontes PASTA]

--pasta-fontes: pasta nova ou vazia, fora do repositório, onde os arquivos baixados ficam guardados
para auditoria; sem ela, o script cria uma pasta temporária e informa onde ela está. A Internet só é
acessada para as fontes da Regra 3, uma requisição por vez, com pausa de 3 s entre elas.
"""

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import warnings
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup, NavigableString, XMLParsedAsHTMLWarning
from bs4.element import PreformattedString

warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

# ==========================================================================
# CONFIGURAÇÃO (prompt do pesquisador)
# ==========================================================================
PASTA = Path(__file__).resolve().parent
ARQUIVO_CSV = PASTA / "notas_mre_2019_2020.csv"
PASTA_BANCOS = PASTA.parent / "Governo Bolsonaro"
SAIDAS = {"2019": PASTA_BANCOS / "notas_mre_2019.json", "2020": PASTA_BANCOS / "notas_mre_2020.json"}
RELATORIO = PASTA / "relatorio_alteracoes.md"
TOTAIS_ESPERADOS = {"2019": 317, "2020": 172}
LIMITE_EXCEL = 32765                  # caracteres: tamanho em que o Excel cortou os corpos longos
CAMPOS = ("titulo", "data", "corpo", "link")

# Lista fechada de ids que podem ser alterados (Regra 1): qualquer outra nota é cópia literal do CSV
IDS_TRADUCAO = {"2020-013", "2020-073"}
IDS_COMPLEMENTO = {"2019-170", "2019-287", "2019-304", "2020-125", "2020-141", "2020-148"}
IDS_ALTERAVEIS = IDS_TRADUCAO | IDS_COMPLEMENTO

# Regra 2: corte no marcador da tradução, inclusive; o que fica é conferido pelo tamanho e pelo final
REGRA_2 = {
    "2020-013": {"marcador": "*** [versão em inglês]", "tamanho": 27329,
                 "final": "a calorosa hospitalidade conferida a ele e sua delegação."},
    "2020-073": {"marcador": "COMUNICADO CONJUNTO DE PRESIDENTES DE LOS ESTADOS PARTES DEL MERCOSUR",
                 "tamanho": 15941,
                 "final": "que contribuam para mitigar o impacto da pandemia na região."},
}
OBS_REGRA_2 = ("Removida a tradução (inglês/espanhol), que estava cortada na origem pelo limite de 32.765 "
               "caracteres do Excel. Mantida apenas a versão em português, íntegra.")
OBS_SEM_FONTE = ("Corpo incompleto: cortado em 32.765 caracteres na origem; não foi possível obter o texto "
                 "completo")

# Regra 3: fontes de cada nota, na ordem do prompt. "inicio" é a expressão que marca, na fonte, o início
# do parágrafo (ou artigo, ou item) em que o corte ocorreu; "ancora", quando há, é um ponto anterior a
# partir do qual esse início é procurado. "ponto" descreve esse início em palavras.
GOVBR = "https://www.gov.br/mre/pt-br/canais_atendimento/imprensa/notas-a-imprensa"
FONTES = {
    "2019-170": [
        {"tipo": "govbr", "idioma": "português", "url": f"{GOVBR}/2019/declaracao-de-osaka-dos-lideres-do-g20",
         "inicio": r"^33\.\s", "ponto": "o parágrafo 33"},
        {"tipo": "mofa", "idioma": "inglês", "paragrafo": 33, "inicio": r"^33\.\s", "ponto": "o parágrafo 33",
         "url": "https://www.mofa.go.jp/policy/economy/g20_summit/osaka19/en/documents/"
                "final_g20_osaka_leaders_declaration.html"},
    ],
    "2019-287": [
        {"tipo": "govbr", "idioma": "português", "url": f"{GOVBR}/2019/declaracao-de-brasilia-11-cupula-do-brics",
         "inicio": r"^54\.\s", "ponto": "o parágrafo 54"},
        {"tipo": "worldjpn", "idioma": "inglês", "paragrafo": 54, "inicio": r"^54\.\s", "ponto": "o parágrafo 54",
         "url": "https://worldjpn.net/documents/texts/BRICS/20191114.D1E.html"},
    ],
    "2019-304": [
        {"tipo": "govbr", "idioma": "português",
         "url": f"{GOVBR}/2019/mercosul-documentos-adotados-na-cupula-do-vale-dos-vinhedos-bento-goncalves-5-de-"
                "dezembro-de-2019",
         "ancora": r"^DECLARAÇÃO PRESIDENCIAL SOBRE ILÍCITOS", "inicio": r"^10\.(\s|$)",
         "ponto": "o item 10 da Declaração Presidencial sobre Ilícitos Transfronteiriços no MERCOSUL"},
        {"tipo": "mercosul", "idioma": "português", "inicio": r"^10\.(\s|$)",
         "ponto": "o item 10 da Declaração Presidencial sobre Ilícitos Transfronteiriços no MERCOSUL",
         "url": "https://documentos.mercosur.int/simfiles/declaraciones/75391_DECLARA%C3%87%C3%83O%20PRESIDENCIAL"
                "%20SOBRE%20IL%C3%8DCITOS%20TRANSFRONTEIRI%C3%87OS%20NO%20MERCOSUL_PT.pdf",
         # o nome do arquivo fala em "Caminho das Missões", mas o conteúdo é a Declaração sobre o Caminho
         # dos Jesuítas na América do Sul, o sexto documento listado no início da nota
         "url_2": "https://documentos.mercosur.int/simfiles/declaraciones/75392_DECLARA%C3%87%C3%83O%20PRESIDENCIAL"
                  "%20SOBRE%20O%20CAMINHO%20DAS%20MISS%C3%95ES%20_PT.pdf",
         "titulo_2": "DECLARAÇÃO PRESIDENCIAL SOBRE O CAMINHO DOS JESUÍTAS NA AMÉRICA DO SUL"},
    ],
    "2020-125": [
        {"tipo": "govbr", "idioma": "português",
         "url": f"{GOVBR}/2020/texto-do-protocolo-ao-acordo-de-comercio-e-cooperacao-economica-entre-o-governo-da-"
                "republica-federativa-do-brasil-e-o-governo-dos-estados-unidos-da-america-relacionado-a-regras-"
                "comerciais-e-de-transparencia",
         "ancora": r"^ANEXO I\b", "inicio": r"^Artigo 14\b", "ponto": "o Artigo 14 do Anexo I"},
        {"tipo": "planalto", "idioma": "português",
         "url": "https://planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/D11092.htm",
         "ancora": r"^ANEXO I$", "inicio": r"^Artigo 14$", "ponto": "o Artigo 14 do Anexo I",
         "nota_fonte": "texto oficial do Protocolo promulgado pelo Decreto nº 11.092/2022"},
        {"tipo": "ustr", "idioma": "inglês", "ancora": r"^ANNEX I\b", "inicio": r"^Article 14\b",
         "ponto": "o Article 14 do Annex I",
         "url": "https://ustr.gov/sites/default/files/files/agreements/tifa/ATEC%20US-Brazil%20Protocol.pdf"},
    ],
    "2020-141": [
        {"tipo": "govbr", "idioma": "português", "url": f"{GOVBR}/2020/declaracao-de-moscou-da-xii-cupula-do-brics",
         "inicio": r"^48\.\s", "ponto": "o parágrafo 48"},
        {"tipo": "worldjpn", "idioma": "inglês", "paragrafo": 48, "inicio": r"^48\.\s", "ponto": "o parágrafo 48",
         "url": "https://worldjpn.net/documents/texts/BRICS/20201117.D1E.html"},
    ],
    "2020-148": [
        {"tipo": "govbr", "idioma": "português",
         "url": f"{GOVBR}/2020/declaracao-de-lideres-do-g20-da-cupula-de-riade-2013-16-e-17-11-2020",
         "inicio": r"^Reforçamos nossa determinação", "ponto": "o parágrafo 30 (sem número na versão em português)"},
        {"tipo": "worldjpn", "idioma": "inglês", "paragrafo": 30, "inicio": r"^30\.\s", "ponto": "o parágrafo 30",
         "url": "https://worldjpn.net/documents/texts/G20/20201122.D1E.html"},
    ],
}
# Início, no corpo do CSV (português), do parágrafo em que o corte ocorreu: só para a conferência do
# relatório, que mostra esse início ao lado do início do mesmo parágrafo na fonte
INICIO_NO_CSV = {"2019-170": r"(?<!\d)33\. ", "2019-287": r"(?<!\d)54\. ", "2020-141": r"(?<!\d)48\. ",
                 "2020-148": r"Reforçamos nossa determinação", "2020-125": r"Artigo 14:?\s+Orientação Administrativa",
                 "2019-304": r"(?<!\d)10\. Destacaram"}

# Acesso às fontes (prompt: cabeçalho User-Agent de navegador; skill, seção 4.6: uma requisição por vez)
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
PAUSA = 3.0                     # segundos entre duas requisições
TIMEOUT = (20, 60)              # segundos para conectar e para ler
TENTATIVAS_QUEDA = 3            # tentativas quando a conexão cai, o servidor não responde ou dá HTTP 5xx/429
MARCAS_ANTI_ROBO = ("what code is in the image", "tspd", "bobcmn")
TAMANHO_CAUDA = 150             # caracteres finais do corpo procurados na fonte em português
FUSO = ZoneInfo("America/Sao_Paulo")

# ==========================================================================
# TEXTO: normalizações permitidas (skill, seção 4.8) e extração integral (skill, Anexo A.2)
# ==========================================================================
BLOCOS_HTML = {"address", "article", "aside", "blockquote", "caption", "dd", "div", "dl", "dt",
               "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header",
               "hr", "li", "ol", "p", "pre", "section", "table", "tbody", "td", "tfoot", "th",
               "thead", "tr", "ul"}
DESCARTADOS = {"script", "style", "noscript", "template"}
LARGURA_ZERO = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"))


def agora():
    return datetime.now(FUSO).isoformat(timespec="seconds")


def normalizar(texto):
    """Só as normalizações da seção 4.8 da skill (NFC, largura zero, espaço não separável, espaços)."""
    texto = unicodedata.normalize("NFC", texto).translate(LARGURA_ZERO).replace("\xa0", " ")
    linhas = (re.sub(r"[ \t\r\f\v]+", " ", linha).strip() for linha in texto.split("\n"))
    return "\n".join(linha for linha in linhas if linha)


def espacos(texto):
    """Uma sequência de espaços, quebras de linha e U+00A0 conta como um espaço só (sem aparar as pontas)."""
    return re.sub(r"\s+", " ", texto)


def extrair_unidades(no):
    """Uma unidade por bloco de texto, na ordem do documento (a mesma função dos notebooks da pasta)."""
    unidades, atual = [], []

    def fechar():
        texto = normalizar("".join(atual))
        atual.clear()
        if texto:
            unidades.append(texto)

    def percorrer(elemento):
        for filho in elemento.children:
            if isinstance(filho, NavigableString):
                if not isinstance(filho, PreformattedString):      # comentários, CDATA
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

    percorrer(no)
    fechar()
    return unidades


def juntar(unidades):
    """Parágrafos juntados com um espaço simples, sem quebras de linha (padrão do corpo do CSV)."""
    return espacos(" ".join(unidades)).strip()


# ==========================================================================
# DOWNLOAD (uma requisição por vez; bloqueio nunca é contornado)
# ==========================================================================
class Falha(Exception):
    """A fonte não serve: a nota passa para a próxima fonte da lista."""


class Baixador:
    def __init__(self, pasta):
        self.pasta = pasta
        self.sessao = requests.Session()
        self.sessao.headers.update({
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/pdf;q=0.8,*/*;q=0.7",
            "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
        })
        self.ultima = None
        self.registros = []

    def baixar(self, url, nota):
        """Baixa a URL, grava o bruto na pasta das fontes e devolve o registro do download."""
        registro = {"nota": nota, "url": url, "quando": agora(), "tentativas": 0}
        self.registros.append(registro)
        while True:
            if self.ultima is not None:
                espera = PAUSA - (time.monotonic() - self.ultima)
                if espera > 0:
                    time.sleep(espera)
            registro["tentativas"] += 1
            try:
                resposta = self.sessao.get(url, timeout=TIMEOUT, allow_redirects=True)
            except (requests.ConnectionError, requests.Timeout) as erro:
                self.ultima = time.monotonic()
                if registro["tentativas"] < TENTATIVAS_QUEDA:
                    print(f"    ⚠ {type(erro).__name__} em {url}: nova tentativa em {PAUSA:.0f} s")
                    continue
                motivo = f"{type(erro).__name__} em {registro['tentativas']} tentativas"
                registro["resultado"] = f"falhou: {motivo}"
                raise Falha(motivo)
            self.ultima = time.monotonic()
            if (resposta.status_code == 429 or resposta.status_code >= 500) and registro["tentativas"] < TENTATIVAS_QUEDA:
                print(f"    ⚠ HTTP {resposta.status_code} em {url}: nova tentativa em {PAUSA:.0f} s")
                continue
            break
        conteudo = resposta.content
        indice = len(self.registros)
        extensao = "pdf" if conteudo[:5] == b"%PDF-" else "html"
        arquivo = self.pasta / f"{indice:02d}_{nota}_{urlsplit(url).netloc}.{extensao}"
        arquivo.write_bytes(conteudo)
        registro.update({"status": resposta.status_code, "url_final": resposta.url, "bytes": len(conteudo),
                         "content_type": resposta.headers.get("content-type", ""),
                         "sha256": hashlib.sha256(conteudo).hexdigest(), "arquivo": str(arquivo)})
        if resposta.status_code != 200:
            registro["resultado"] = f"falhou: HTTP {resposta.status_code}"
            raise Falha(f"HTTP {resposta.status_code}")
        return registro, conteudo


def marcar(registro, resultado):
    registro["resultado"] = resultado


# ==========================================================================
# LEITURA DE CADA TIPO DE FONTE: devolve as unidades de texto do documento
# ==========================================================================
def sopa_html(conteudo, codificacao=None):
    texto = conteudo.decode(codificacao) if codificacao else conteudo
    return BeautifulSoup(texto, "lxml")


def ler_govbr(conteudo, registro):
    """Página da nota no gov.br: corpo em div#parent-fieldname-text (alternativa: rnews:articleBody)."""
    if "require_login" in registro["url_final"] or "acl_users" in registro["url_final"]:
        raise Falha("conteúdo restrito: a página redireciona para o login do portal")
    minusculas = conteudo.decode("utf-8", "replace").lower()
    if any(marca in minusculas for marca in MARCAS_ANTI_ROBO):
        raise Falha("página de desafio anti-robô (não contornada)")
    sopa = sopa_html(conteudo, "utf-8")
    corpo = sopa.select_one("div#parent-fieldname-text") or sopa.select_one('div[property="rnews:articleBody"]')
    if corpo is None:
        raise Falha("corpo da nota não encontrado na página")
    return extrair_unidades(corpo)


def ler_worldjpn(conteudo, registro):
    """Base "The World and Japan": o documento começa depois do bloco "[Full text]"."""
    sopa = sopa_html(conteudo, "utf-8")
    unidades = extrair_unidades(sopa.body)
    inicio = next((i for i, u in enumerate(unidades) if u.startswith("[Full text]")), None)
    if inicio is None:
        raise Falha("bloco [Full text] não encontrado")
    return unidades[inicio + 1:]


def ler_mofa(conteudo, registro):
    """Página do MOFA (Japão): do parágrafo 1 ao último parágrafo numerado (fora menus e rodapé)."""
    sopa = sopa_html(conteudo)
    conteiner = sopa.select_one("#maincontents") or sopa.select_one("main") or sopa.body
    unidades = extrair_unidades(conteiner)
    numeradas = [i for i, u in enumerate(unidades) if re.match(r"^\d{1,2}\.\s", u)]
    if not numeradas:
        raise Falha("parágrafos numerados não encontrados")
    return unidades[:numeradas[-1] + 1]


def ler_planalto(conteudo, registro):
    """Decreto no Planalto (Windows-1252): só o texto do Protocolo, que vem depois dos artigos do decreto."""
    sopa = sopa_html(conteudo, "cp1252")
    unidades = extrair_unidades(sopa.body)
    inicio = next((i for i, u in enumerate(unidades)
                   if u.startswith("PROTOCOLO AO ACORDO DE COMÉRCIO E COOPERAÇÃO ECONÔMICA")), None)
    if inicio is None:
        raise Falha("texto do Protocolo não encontrado na página do decreto")
    unidades = unidades[inicio:]
    while unidades and re.fullmatch(r"\*+", unidades[-1]):      # marca de fim de página do Planalto
        unidades.pop()
    return unidades


def linhas_do_pdf(caminho):
    """Texto do PDF pelo pdftotext: linhas na ordem de leitura, sem números de página soltos;
    hifenização de fim de linha desfeita sem alterar as palavras."""
    saida = subprocess.run(["pdftotext", "-enc", "UTF-8", str(caminho), "-"], capture_output=True, check=True)
    linhas = [normalizar(linha) for linha in saida.stdout.decode("utf-8").replace("\f", "\n").split("\n")]
    linhas = [linha for linha in linhas if linha and not re.fullmatch(r"(?i)(\d{1,3}|page \d+( of \d+)?)", linha)]
    texto_inteiro = " ".join(linhas).lower()
    resultado, hifens = [], []
    for linha in linhas:
        if resultado and re.search(r"[^\W\d_]-$", resultado[-1]) and re.match(r"[^\W\d_]", linha):
            anterior, primeira = resultado[-1].split()[-1], linha.split()[0]
            unida = anterior[:-1] + primeira
            # sílaba partida pela quebra (a palavra unida aparece em outro lugar do texto): sai o hífen;
            # palavra composta (bem-estar): o hífen fica
            if re.search(r"(?<!\w)" + re.escape(unida.lower()) + r"(?!\w)", texto_inteiro):
                resultado[-1] = resultado[-1][:-1] + linha
                hifens.append(f"{anterior}|{primeira} → {unida}")
            else:
                resultado[-1] = resultado[-1] + linha
                hifens.append(f"{anterior}|{primeira} → {anterior}{primeira}")
            continue
        resultado.append(linha)
    return resultado, hifens


def ler_pdf(conteudo, registro):
    if conteudo[:5] != b"%PDF-":
        raise Falha("o arquivo baixado não é um PDF")
    linhas, hifens = linhas_do_pdf(Path(registro["arquivo"]))
    registro["hifenizacao"] = hifens
    if not linhas:
        raise Falha("PDF sem texto extraível")
    return linhas


# ==========================================================================
# JUNÇÃO DO COMPLEMENTO
# ==========================================================================
def achar_inicio(unidades, fonte):
    """Índice da unidade em que começa o parágrafo (artigo, item) do corte, ou None."""
    comeco = 0
    if fonte.get("ancora"):
        comeco = next((i for i, u in enumerate(unidades) if re.search(fonte["ancora"], u)), None)
        if comeco is None:
            return None
    return next((i for i in range(comeco, len(unidades)) if re.search(fonte["inicio"], unidades[i])), None)


def complemento_portugues(corpo, texto_fonte):
    """Complemento colado logo depois do corpo: o que vem, na fonte, depois dos últimos ~150 caracteres
    do corpo, procurados com espaços normalizados. Devolve (complemento, ocorrências do trecho)."""
    cauda = espacos(corpo[-TAMANHO_CAUDA:])
    ocorrencias = texto_fonte.count(cauda)
    if ocorrencias != 1:
        return None, ocorrencias
    return texto_fonte[texto_fonte.index(cauda) + len(cauda):], 1


def conferir_trecho_anterior(corpo, texto_fonte):
    """Quantos caracteres do fim do corpo (espaços normalizados) coincidem com a fonte, contados de trás para
    a frente a partir do ponto de junção. Mostra a fidelidade da fonte ao texto que o CSV já tinha."""
    cauda = espacos(corpo[-TAMANHO_CAUDA:])
    a, b = espacos(corpo), texto_fonte[:texto_fonte.index(cauda) + len(cauda)]
    iguais = 0
    while iguais < min(len(a), len(b)) and a[-1 - iguais] == b[-1 - iguais]:
        iguais += 1
    conferencia = {"iguais": iguais, "corpo": len(a), "fonte_antes": len(b)}
    if iguais < min(len(a), len(b)):
        conferencia["csv"] = a[max(0, len(a) - iguais - 70):len(a) - iguais + 30]
        conferencia["fonte"] = b[max(0, len(b) - iguais - 70):len(b) - iguais + 30]
    return conferencia


def com_marcador(corpo, marcador, texto):
    """Corpo preservado + marcador + texto. O espaço antes do marcador é omitido se o corpo já termina
    com espaço, para não deixar dois espaços seguidos."""
    separador = "" if corpo[-1:].isspace() else " "
    return corpo + separador + marcador + " " + texto


def complementar(id_nota, linha, baixador, pasta_fontes):
    """Regra 3: tenta as fontes na ordem e para na primeira que funciona."""
    corpo = linha["corpo"]
    tentativas = []
    for numero, fonte in enumerate(FONTES[id_nota], start=1):
        url = fonte["url"]
        print(f"  Fonte {numero} ({fonte['tipo']}, {fonte['idioma']}): {url}")
        tentativa = {"numero": numero, "fonte": fonte, "resultado": None, "registros": []}
        tentativas.append(tentativa)
        try:
            registro, conteudo = baixador.baixar(url, id_nota)
            tentativa["registros"].append(registro)
            if fonte["tipo"] == "govbr":
                unidades = ler_govbr(conteudo, registro)
            elif fonte["tipo"] == "worldjpn":
                unidades = ler_worldjpn(conteudo, registro)
            elif fonte["tipo"] == "mofa":
                unidades = ler_mofa(conteudo, registro)
            elif fonte["tipo"] == "planalto":
                unidades = ler_planalto(conteudo, registro)
            else:                                                  # mercosul, ustr: PDF
                unidades = ler_pdf(conteudo, registro)
            texto_fonte = juntar(unidades)
            inicio = achar_inicio(unidades, fonte)
            resultado = {"fonte": fonte, "numero": numero, "registros": tentativa["registros"],
                         "texto_inicio_fonte": juntar(unidades[inicio:])[:300] if inicio is not None else None,
                         "anterior_ao_inicio": unidades[inicio - 1][:200] if inicio else None}
            de, em = "d" + fonte["ponto"], "n" + fonte["ponto"]    # "do parágrafo 48", "no parágrafo 48"

            if fonte["idioma"] == "português":
                complemento, ocorrencias = complemento_portugues(corpo, texto_fonte)
                if complemento is not None:
                    # O complemento começa logo depois do trecho final do corpo: no meio de uma palavra
                    # ("aspe" + "ctos"), depois do espaço com que o corpo termina ou com o espaço que separa a
                    # última palavra inteira do corpo da seguinte. Por isso, só o fim dele é aparado.
                    novo = corpo + complemento.rstrip()
                    resultado["juncao"] = "direta"
                    resultado["detalhe_juncao"] = (
                        f"os últimos {TAMANHO_CAUDA} caracteres do corpo do CSV foram encontrados uma única vez na "
                        f"fonte, com espaços normalizados, {em}; o texto que vem depois deles na fonte foi colado logo "
                        "após o último caractere do corpo, sem marcador, com os parágrafos juntados por um espaço")
                    resultado["trecho_anterior"] = conferir_trecho_anterior(corpo, texto_fonte)
                else:
                    if inicio is None:
                        raise Falha(f"o trecho final do corpo aparece {ocorrencias} vez(es) na fonte, e o início {de} "
                                    "não foi encontrado")
                    marcador = f"[COMPLEMENTO extraído de {url}, a partir {de}:]"
                    novo = com_marcador(corpo, marcador, juntar(unidades[inicio:]))
                    resultado["juncao"] = "marcador"
                    resultado["detalhe_juncao"] = (
                        f"o trecho final do corpo aparece {ocorrencias} vez(es) na fonte (redação diferente); depois do "
                        f"marcador, o texto da fonte desde o início {de}, em que o corte ocorreu")
                resultado["ponto_juncao"] = len(corpo)
                if fonte["tipo"] == "mercosul":
                    # Declaração sobre o Caminho dos Jesuítas, inteira, depois da Declaração sobre Ilícitos
                    print(f"  Fonte {numero}, segundo documento: {fonte['url_2']}")
                    try:
                        registro_2, conteudo_2 = baixador.baixar(fonte["url_2"], id_nota)
                        tentativa["registros"].append(registro_2)
                        segundo = juntar(ler_pdf(conteudo_2, registro_2))
                        if not segundo.startswith(fonte["titulo_2"]):
                            raise Falha(f"o PDF não começa pelo título {fonte['titulo_2']!r}")
                        marcar(registro_2, "usada: Declaração sobre o Caminho dos Jesuítas, inteira")
                        base = novo.rstrip()
                        resultado["ponto_juncao_2"] = len(base) + 1
                        novo = base + " " + segundo
                    except Falha as erro:
                        resultado["problema_2"] = f"Declaração sobre o Caminho dos Jesuítas não obtida: {erro}"
                        print(f"    ⚠ {resultado['problema_2']}")
            else:
                if inicio is None:
                    raise Falha(f"início {de} não encontrado na fonte")
                marcador = (f"[COMPLEMENTO – texto original em inglês extraído de {url}, a partir "
                            + (f"do parágrafo {fonte['paragrafo']}" if "paragrafo" in fonte else de) + ":]")
                novo = com_marcador(corpo, marcador, juntar(unidades[inicio:]))
                resultado["juncao"] = "marcador (inglês)"
                resultado["detalhe_juncao"] = (
                    f"texto original em inglês, sem tradução, do início {de}, em que o corte ocorreu, até o fim do "
                    "documento, depois do marcador; o corpo do CSV foi mantido inteiro antes dele")
                resultado["ponto_juncao"] = len(corpo)
            marcar(registro, "usada")
            tentativa["resultado"] = "usada"
            resultado["tentativas"] = tentativas
            resultado["corpo"] = novo
            print(f"    ✓ usada: junção {resultado['juncao']} · corpo de {milhar(len(corpo))} para {milhar(len(novo))} "
                  "caracteres")
            return resultado
        except Falha as erro:
            tentativa["resultado"] = f"falhou: {erro}"
            if tentativa["registros"] and not tentativa["registros"][-1].get("resultado"):
                marcar(tentativa["registros"][-1], f"falhou: {erro}")
            print(f"    ✗ {erro}")
    return {"fonte": None, "tentativas": tentativas, "corpo": corpo}


def observacao_regra_3(resultado):
    if resultado["fonte"] is None:
        return OBS_SEM_FONTE
    fonte = resultado["fonte"]
    falhas = [t for t in resultado["tentativas"] if t["resultado"] != "usada"]
    origem = f"{fonte['url']}" + (f" ({fonte['nota_fonte']})" if fonte.get("nota_fonte") else "")
    if fonte["tipo"] == "mercosul":
        origem = (f"{fonte['url']} (Declaração Presidencial sobre Ilícitos Transfronteiriços no MERCOSUL) e "
                  f"{fonte['url_2']} (Declaração Presidencial sobre o Caminho dos Jesuítas na América do Sul; o nome "
                  "do arquivo fala em \"Caminho das Missões\")")
    if resultado["juncao"] == "direta":
        texto = (f"Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto que "
                 f"faltava, em português, extraído de {origem}, a partir do ponto exato do corte, n{fonte['ponto']}: "
                 "o trecho final do corpo foi encontrado na fonte, e o complemento foi colado logo depois dele, sem "
                 "marcador.")
        if fonte["tipo"] == "mercosul":
            texto += (" Em seguida, acrescentada inteira a Declaração Presidencial sobre o Caminho dos Jesuítas na "
                      "América do Sul, a partir do título em maiúsculas, como os outros documentos da nota.")
    elif resultado["juncao"] == "marcador":
        texto = (f"Corpo cortado em 32.765 caracteres na origem (limite do Excel). O trecho final do corpo não aparece "
                 f"igual na fonte; depois do marcador [COMPLEMENTO …], texto em português extraído de {origem}, desde o "
                 f"início d{fonte['ponto']}, em que o corte ocorreu (parte desse trecho repete o fim do corpo).")
    else:
        texto = (f"Corpo cortado em 32.765 caracteres na origem (limite do Excel). Complementado com o texto original "
                 f"em inglês, sem tradução, extraído de {origem}, do início d{fonte['ponto']}, em que o corte "
                 "ocorreu, até o fim do documento, com os anexos que a fonte traz; o texto em português anterior ao "
                 "corte foi mantido, e o complemento vem depois do marcador [COMPLEMENTO – …].")
    if falhas:
        texto += " Fontes anteriores não utilizáveis: " + "; ".join(
            f"{t['fonte']['url']} ({t['resultado'].removeprefix('falhou: ')})" for t in falhas) + "."
    if resultado.get("problema_2"):
        texto += " " + resultado["problema_2"] + "."
    return texto


# ==========================================================================
# GRAVAÇÃO E VERIFICAÇÕES
# ==========================================================================
def gravar_json_temporario(destino, dados):
    descritor, temporario = tempfile.mkstemp(dir=destino.parent, prefix=f".{destino.name}.", suffix=".tmp")
    with os.fdopen(descritor, "w", encoding="utf-8", newline="\n") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)
        arquivo.write("\n")
    return Path(temporario)


def verificar(linhas_csv, bancos_relidos, alteracoes):
    """Verificações finais do prompt, sobre os JSON relidos do disco. Devolve [(nome, ok, detalhe[, ressalva])]."""
    resultados = []                     # (nome, ok, detalhe[, ressalva])
    por_ano = {ano: [l for l in linhas_csv if l["ano"] == ano] for ano in SAIDAS}

    detalhes, ok = [], True
    for ano, notas in bancos_relidos.items():
        linhas = por_ano[ano]
        mesma_ordem = len(notas) == len(linhas) and all(
            (n["titulo"], n["data"], n["link"]) == (l["titulo"], l["data"], l["link"]) for n, l in zip(notas, linhas))
        ok &= len(notas) == TOTAIS_ESPERADOS[ano] and mesma_ordem
        detalhes.append(f"{SAIDAS[ano].name}: {len(notas)} notas (esperadas {TOTAIS_ESPERADOS[ano]}), "
                        f"{'na mesma ordem do CSV' if mesma_ordem else 'FORA DA ORDEM DO CSV'}")
    resultados.append(("1. Total e ordem das notas", ok, "; ".join(detalhes)))

    diferentes, intactas = [], 0
    for ano, notas in bancos_relidos.items():
        for nota, linha in zip(notas, por_ano[ano]):
            if linha["id"] in IDS_ALTERAVEIS:
                continue
            intactas += 1
            if nota != {campo: linha[campo] for campo in CAMPOS}:
                diferentes.append(linha["id"])
    esperadas = sum(TOTAIS_ESPERADOS.values()) - len(IDS_ALTERAVEIS)
    resultados.append(("2. Regra 1: notas íntegras idênticas ao CSV, campo a campo",
                       intactas == esperadas and not diferentes,
                       f"{intactas} notas fora de IDS_ALTERAVEIS comparadas (esperadas {esperadas}); diferentes: "
                       f"{', '.join(diferentes) or 'nenhuma'}"))

    alteradas = {linha["id"]: nota for ano, notas in bancos_relidos.items()
                 for nota, linha in zip(notas, por_ano[ano]) if linha["id"] in IDS_ALTERAVEIS}
    csv_por_id = {linha["id"]: linha for linha in linhas_csv}
    detalhes, ok = [], True
    for id_nota, regra in REGRA_2.items():
        corpo = alteradas[id_nota]["corpo"]
        certo = len(corpo) == regra["tamanho"] and corpo.endswith(regra["final"])
        ok &= certo
        detalhes.append(f"{id_nota}: {milhar(len(corpo))} caracteres (esperados {milhar(regra['tamanho'])}), termina em "
                        f"\"…{regra['final'][-40:]}\": {'sim' if corpo.endswith(regra['final']) else 'NÃO'}")
    resultados.append(("3. Regra 2: tamanho e final das notas sem a tradução", ok, "; ".join(detalhes)))

    detalhes, ok, sem_fonte = [], True, []
    for id_nota in sorted(IDS_COMPLEMENTO):
        corpo, original = alteradas[id_nota]["corpo"], csv_por_id[id_nota]["corpo"]
        preserva = corpo.startswith(original)
        if alteracoes[id_nota]["fonte"] is not None:
            ok &= preserva and len(corpo) > len(original)
            estado = f"startswith = {preserva}, {milhar(len(original))} → {milhar(len(corpo))} caracteres"
        else:
            # Regra 3, item 6: sem fonte que funcione, o corpo fica como está (não fica mais longo)
            ok &= corpo == original and alteradas[id_nota].get("observacao") == OBS_SEM_FONTE
            sem_fonte.append(id_nota)
            estado = (f"startswith = {preserva}, corpo igual ao do CSV ({milhar(len(original))} caracteres), sem "
                      "complemento: nenhuma fonte utilizável (Regra 3, item 6)")
        detalhes.append(f"{id_nota}: {estado}")
    ressalva = (f"{len(sem_fonte)} nota(s) sem complemento ({', '.join(sem_fonte)}), como prevê o item 6 da Regra 3"
                if sem_fonte else "")
    resultados.append(("4. Regra 3: corpo do CSV preservado no início e complementado", ok, "; ".join(detalhes),
                       ressalva))

    campos_ok = all(list(nota) == list(CAMPOS) + (["observacao"] if linha["id"] in IDS_ALTERAVEIS else [])
                    for ano, notas in bancos_relidos.items() for nota, linha in zip(notas, por_ano[ano]))
    mesmos_metadados = all(alteradas[i][c] == csv_por_id[i][c] for i in IDS_ALTERAVEIS for c in ("titulo", "data", "link"))
    resultados.append(("5. Campos", campos_ok and mesmos_metadados,
                       "titulo, data, corpo e link, nesta ordem, em todas as notas; observacao só nas 8 alteradas, "
                       "depois deles; título, data e link das 8 alteradas iguais aos do CSV"))
    resultados.append(("6. Os JSON abrem com json.load", True,
                       ", ".join(f"{SAIDAS[ano].name} (UTF-8)" for ano in bancos_relidos)))
    return resultados


# ==========================================================================
# RELATÓRIO
# ==========================================================================
def bloco(texto):
    return "```text\n" + texto.replace("```", "`\u200b``") + "\n```"


def milhar(n):
    return f"{n:,}".replace(",", ".")


def escrever_relatorio(linhas_csv, alteracoes, verificacoes, baixador, hashes, pasta_fontes, sha_csv, inicio):
    csv_por_id = {linha["id"]: linha for linha in linhas_csv}
    data_br = lambda iso: f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}"
    partes = [
        "# Relatório das alterações — Notas à Imprensa do MRE, governo Bolsonaro, 2019 e 2020",
        "",
        f"Gerado por `gerar_json.py` em {datetime.fromisoformat(inicio):%d/%m/%Y, %H:%M} (horário de Brasília), por "
        "comando do pesquisador de 14/12/2026, a partir de `notas_mre_2019_2020.csv` "
        f"(SHA-256 `{sha_csv}`; {milhar(len(linhas_csv))} notas: "
        f"{sum(l['ano'] == '2019' for l in linhas_csv)} de 2019 e {sum(l['ano'] == '2020' for l in linhas_csv)} de 2020).",
        "",
        "Arquivos gerados: " + "; ".join(f"`{SAIDAS[ano].name}` ({TOTAIS_ESPERADOS[ano]} notas; SHA-256 `{hashes[ano]}`)"
                                          for ano in SAIDAS) + ".",
        "",
        f"O Excel cortou em {milhar(LIMITE_EXCEL)} caracteres o corpo de 8 notas. As outras 481 foram copiadas sem "
        "nenhuma alteração (seção de verificações). Só as 8 notas abaixo foram alteradas, e só elas têm o campo "
        "`observacao` nos JSON.",
        "",
        "## Resumo",
        "",
        "| id | Data | Título | O que foi feito | Fonte do complemento | Idioma | Corpo antes | Corpo depois |",
        "|---|---|---|---|---|---|---:|---:|",
    ]
    ordem = sorted(IDS_ALTERAVEIS)
    for id_nota in ordem:
        a, linha = alteracoes[id_nota], csv_por_id[id_nota]
        titulo = linha["titulo"] if len(linha["titulo"]) <= 90 else linha["titulo"][:88] + "…"
        if id_nota in IDS_TRADUCAO:
            feito, fonte, idioma = "tradução cortada retirada (Regra 2)", "—", "—"
        elif a["fonte"] is None:
            feito, fonte, idioma = "nenhuma fonte utilizável: corpo mantido (Regra 3)", "—", "—"
        else:
            feito = {"direta": "complementada, junção direta (Regra 3)",
                     "marcador": "complementada, com marcador (Regra 3)",
                     "marcador (inglês)": "complementada em inglês, com marcador (Regra 3)"}[a["juncao"]]
            fonte = urlsplit(a["fonte"]["url"]).netloc + ("" if a["fonte"]["tipo"] != "mercosul" else " (2 PDFs)")
            idioma = a["fonte"]["idioma"]
        partes.append(f"| {id_nota} | {data_br(linha['data'])} | {titulo.replace('|', '/')} | {feito} | {fonte} | "
                      f"{idioma} | {milhar(len(linha['corpo']))} | {milhar(len(a['corpo_final']))} |")
    partes += ["", "## As 8 notas alteradas", ""]

    for id_nota in ordem:
        a, linha = alteracoes[id_nota], csv_por_id[id_nota]
        original, final = linha["corpo"], a["corpo_final"]
        partes += [f"### {id_nota} — {linha['titulo']}", "", f"- **Data:** {data_br(linha['data'])}",
                   f"- **Link:** {linha['link']}"]
        if id_nota in IDS_TRADUCAO:
            regra = REGRA_2[id_nota]
            corte = original.find(regra["marcador"])
            partes += [
                f"- **O que foi feito:** o corte de {milhar(LIMITE_EXCEL)} caracteres caiu na tradução que vem depois do "
                f"texto em português. O corpo foi cortado a partir do marcador `{regra['marcador']}`, inclusive "
                f"(posição {milhar(corte)}), e os espaços do fim foram retirados (`rstrip`"
                + (", que também retira o espaço não separável U+00A0 antes do marcador" if "\xa0" in original[corte - 5:corte] else "")
                + "). O texto em português, anterior ao marcador, ficou sem nenhuma alteração.",
                "- **Fonte:** nenhuma (nada foi acrescentado).",
                f"- **Tamanho do corpo:** {milhar(len(original))} → {milhar(len(final))} caracteres "
                f"(esperado: {milhar(regra['tamanho'])}).",
                f"- **Observação gravada:** {OBS_REGRA_2}",
                "- **200 caracteres antes do corte (fim do texto mantido):**", "", bloco(original[max(0, len(final) - 200):len(final)]), "",
                "- **200 caracteres depois do corte (começo do trecho retirado):**", "", bloco(original[corte:corte + 200]), "",
                "- **Problemas:** nenhum.", ""]
            continue
        partes += [f"- **Tamanho do corpo:** {milhar(len(original))} → {milhar(len(final))} caracteres."]
        tentativas = a["tentativas"]
        partes += ["- **Fontes tentadas, na ordem do prompt:**", ""]
        for t in tentativas:
            fonte = t["fonte"]
            partes.append(f"  {t['numero']}. {fonte['url']} ({fonte['idioma']}) — {t['resultado']}")
            if fonte.get("url_2") and t["resultado"] == "usada":
                partes.append(f"     + {fonte['url_2']} (português) — "
                              + (a.get("problema_2") or "usada: Declaração sobre o Caminho dos Jesuítas, inteira"))
        partes.append("")
        if a["fonte"] is None:
            partes += [
                "- **O que foi feito:** nenhuma das fontes indicadas pôde ser usada, e o corpo ficou como está no CSV, "
                "sem invenção, resumo ou tradução de texto (Regra 3, item 6).",
                f"- **Observação gravada:** {OBS_SEM_FONTE}",
                "- **Últimos 200 caracteres do corpo (onde o corte ocorreu):**", "", bloco(original[-200:]), "",
                "- **Problemas:** " + "; ".join(f"fonte {t['numero']}: {t['resultado'].removeprefix('falhou: ')}"
                                                 for t in tentativas) + ".", ""]
            continue
        fonte = a["fonte"]
        partes += [f"- **O que foi feito:** {a['detalhe_juncao']}.",
                   f"- **Fonte usada:** {fonte['url']}" + (f" ({fonte['nota_fonte']})" if fonte.get("nota_fonte") else "")
                   + (f" e {fonte['url_2']}" if fonte.get("url_2") else "") + f" · **idioma do complemento:** {fonte['idioma']}.",
                   f"- **Observação gravada:** {a['observacao']}"]
        if a.get("inicio_csv") or a.get("texto_inicio_fonte"):
            partes += ["- **Conferência do ponto de corte** (início do mesmo parágrafo no CSV e na fonte):", ""]
            if a.get("inicio_csv"):
                partes += ["  No corpo do CSV:", "", bloco(a["inicio_csv"]), ""]
            if a.get("texto_inicio_fonte"):
                partes += ["  Na fonte:", "", bloco(a["texto_inicio_fonte"]), ""]
                if a.get("anterior_ao_inicio"):
                    partes += ["  Bloco anterior a ele na fonte:", "", bloco(a["anterior_ao_inicio"]), ""]
        if a.get("trecho_anterior"):
            c = a["trecho_anterior"]
            if c["iguais"] >= c["fonte_antes"]:
                partes += [f"- **Conferência do texto anterior ao corte:** com os espaços normalizados, todo o texto da "
                           f"fonte anterior ao ponto de junção ({milhar(c['fonte_antes'])} caracteres, desde o começo do "
                           "documento) é idêntico ao trecho final do corpo do CSV.", ""]
            elif c["iguais"] >= c["corpo"]:
                partes += [f"- **Conferência do texto anterior ao corte:** com os espaços normalizados, o corpo inteiro do "
                           f"CSV ({milhar(c['corpo'])} caracteres) é idêntico ao texto da fonte que termina no ponto de "
                           "junção.", ""]
            else:
                partes += [f"- **Conferência do texto anterior ao corte:** com os espaços normalizados, os últimos "
                           f"{milhar(c['iguais'])} caracteres do corpo do CSV (de {milhar(c['corpo'])}) são idênticos aos "
                           "da fonte imediatamente antes do ponto de junção. Antes deles, a primeira diferença (de trás "
                           "para a frente; a diferença fica entre o 70º e o 71º caractere de cada trecho):", "",
                           "  No CSV:", "", bloco(c["csv"]), "", "  Na fonte:", "", bloco(c["fonte"]), ""]
        ponto = a["ponto_juncao"]
        partes += ["- **200 caracteres antes do ponto de junção (fim do corpo do CSV):**", "", bloco(final[ponto - 200:ponto]), "",
                   "- **200 caracteres depois do ponto de junção (começo do complemento):**", "", bloco(final[ponto:ponto + 200]), ""]
        if a.get("ponto_juncao_2"):
            ponto_2 = a["ponto_juncao_2"]
            partes += ["- **Segunda junção (fim da Declaração sobre Ilícitos e começo da Declaração sobre o Caminho dos "
                       "Jesuítas), 200 caracteres antes e 200 depois:**", "", bloco(final[ponto_2 - 200:ponto_2]), "",
                       bloco(final[ponto_2:ponto_2 + 200]), ""]
        partes += ["- **Fim do corpo final (200 caracteres; última parte da fonte):**", "", bloco(final[-200:]), ""]
        hifens = [h for t in tentativas for r in t["registros"] for h in r.get("hifenizacao", [])]
        problemas = [f"fonte {t['numero']} não utilizável ({t['resultado'].removeprefix('falhou: ')})"
                     for t in tentativas if t["resultado"] != "usada"]
        if hifens:
            problemas.append("hifenização de fim de linha desfeita no PDF: " + "; ".join(hifens))
        if a.get("problema_2"):
            problemas.append(a["problema_2"])
        partes += ["- **Problemas:** " + ("; ".join(problemas) if problemas else "nenhum") + ".", ""]

    partes += ["## Arquivos baixados", "",
               f"Gravados para auditoria em `{pasta_fontes}`, fora do repositório (pasta temporária, que pode ser "
               "apagada pelo sistema). Cabeçalho `User-Agent` de navegador, como pede o prompt; uma requisição por vez, "
               f"com pausa de {PAUSA:.0f} s; bloqueios e páginas de login não foram contornados.", "",
               "| # | Nota | URL pedida | HTTP | Endereço final | Bytes | SHA-256 | Resultado |",
               "|---|---|---|---|---|---:|---|---|"]
    for i, r in enumerate(baixador.registros, start=1):
        final_url = r.get("url_final", "—")
        if len(final_url) > 90:
            final_url = final_url[:88] + "…"
        partes.append(f"| {i} | {r['nota']} | {r['url']} | {r.get('status', '—')} | {final_url} | "
                      f"{milhar(r['bytes']) if 'bytes' in r else '—'} | `{r.get('sha256', '—')[:16]}…` | "
                      f"{r.get('resultado', '—')} |")
    partes += ["", "## Verificações", "", "| Verificação | Resultado | Detalhe |", "|---|---|---|"]
    for nome, ok, detalhe, *ressalva in verificacoes:
        estado = ("OK" if ok else "FALHA") + (f", com ressalva: {ressalva[0]}" if ressalva and ressalva[0] else "")
        partes.append(f"| {nome} | {estado} | {detalhe} |")
    partes.append("")
    RELATORIO.write_text("\n".join(partes), encoding="utf-8")


# ==========================================================================
# EXECUÇÃO
# ==========================================================================
def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--pasta-fontes", type=Path, default=None,
                        help="pasta nova ou vazia, fora do repositório, para os arquivos baixados")
    args = parser.parse_args()
    inicio = agora()

    # Um acesso por vez ao site do MRE: com uma coleta em andamento (trava de banco na pasta de um governo), não roda
    travas = sorted(PASTA.parent.glob("Governo */nota_mre(*).json.trava"))
    if travas:
        sys.exit(f"Há coleta em andamento na pasta do MRE ({', '.join(t.name for t in travas)}). Rode este script "
                 "depois que ela terminar: ele também acessa o gov.br.")

    raiz = next((p for p in (PASTA, *PASTA.parents) if (p / ".git").exists()), PASTA)
    pasta_fontes = (args.pasta_fontes or Path(tempfile.mkdtemp(prefix="fontes_notas_mre_2019_2020_"))).resolve()
    if pasta_fontes == raiz or raiz in pasta_fontes.parents:
        sys.exit(f"A pasta das fontes tem de ficar fora do repositório ({raiz}).")
    pasta_fontes.mkdir(parents=True, exist_ok=True)
    if any(pasta_fontes.iterdir()):
        sys.exit(f"A pasta das fontes ({pasta_fontes}) tem de estar vazia: os arquivos baixados ficam numa pasta própria.")

    csv.field_size_limit(10**9)
    bruto_csv = ARQUIVO_CSV.read_bytes()
    with ARQUIVO_CSV.open(encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        assert leitor.fieldnames == ["id", "titulo", "data", "corpo", "link", "ano"], leitor.fieldnames
        linhas_csv = list(leitor)
    print(f"CSV: {ARQUIVO_CSV.name} · {len(linhas_csv)} notas · SHA-256 {hashlib.sha256(bruto_csv).hexdigest()}")
    assert {l["id"] for l in linhas_csv} >= IDS_ALTERAVEIS
    cortadas = sorted(l["id"] for l in linhas_csv if len(l["corpo"]) >= LIMITE_EXCEL)
    assert cortadas == sorted(IDS_ALTERAVEIS), f"Notas com {LIMITE_EXCEL} caracteres diferentes da lista fechada: {cortadas}"

    print(f"Arquivos baixados: {pasta_fontes}")
    baixador = Baixador(pasta_fontes)
    alteracoes, bancos = {}, {ano: [] for ano in SAIDAS}
    for linha in linhas_csv:
        nota = {campo: linha[campo] for campo in CAMPOS}
        id_nota = linha["id"]
        if id_nota in IDS_TRADUCAO:
            regra = REGRA_2[id_nota]
            assert linha["corpo"].count(regra["marcador"]) == 1, f"{id_nota}: marcador ausente ou repetido"
            nota["corpo"] = linha["corpo"][:linha["corpo"].find(regra["marcador"])].rstrip()
            nota["observacao"] = OBS_REGRA_2
            alteracoes[id_nota] = {"corpo_final": nota["corpo"]}
            print(f"{id_nota} (Regra 2): tradução retirada · {len(linha['corpo'])} → {len(nota['corpo'])} caracteres")
        elif id_nota in IDS_COMPLEMENTO:
            print(f"{id_nota} (Regra 3): {linha['titulo'][:90]}")
            resultado = complementar(id_nota, linha, baixador, pasta_fontes)
            nota["corpo"] = resultado["corpo"]
            nota["observacao"] = observacao_regra_3(resultado)
            resultado["corpo_final"] = nota["corpo"]
            resultado["observacao"] = nota["observacao"]
            achado = re.search(INICIO_NO_CSV[id_nota], linha["corpo"])
            resultado["inicio_csv"] = linha["corpo"][achado.start():achado.start() + 300] if achado else None
            alteracoes[id_nota] = resultado
        bancos[linha["ano"]].append(nota)

    # Os JSON vão primeiro para arquivos temporários; só substituem os definitivos se todas as verificações,
    # feitas sobre eles relidos do disco, passarem (Regra 1: uma nota íntegra diferente do CSV para tudo)
    temporarios = {ano: gravar_json_temporario(SAIDAS[ano], notas) for ano, notas in bancos.items()}
    try:
        relidos = {ano: json.loads(caminho.read_text(encoding="utf-8")) for ano, caminho in temporarios.items()}
        verificacoes = verificar(linhas_csv, relidos, alteracoes)
        regra_1 = next(v for v in verificacoes if v[0].startswith("2. Regra 1"))
        if not regra_1[1]:
            raise SystemExit("ERRO: há nota íntegra diferente do CSV (Regra 1). Nada foi gravado.\n" + regra_1[2])
        falhas = [v[0] for v in verificacoes if not v[1]]
        if falhas:
            raise SystemExit(f"ERRO: verificação com falha ({', '.join(falhas)}). Nada foi gravado.")
        hashes = {}
        for ano, caminho in temporarios.items():
            os.replace(caminho, SAIDAS[ano])
            SAIDAS[ano].chmod(0o644)
            hashes[ano] = hashlib.sha256(SAIDAS[ano].read_bytes()).hexdigest()
    finally:
        for caminho in temporarios.values():
            if caminho.exists():
                caminho.unlink()

    escrever_relatorio(linhas_csv, alteracoes, verificacoes, baixador, hashes, pasta_fontes,
                       hashlib.sha256(bruto_csv).hexdigest(), inicio)
    RELATORIO.chmod(0o644)
    print("\nVerificações:")
    for nome, ok, detalhe, *ressalva in verificacoes:
        print(f"  {'OK   ' if ok else 'FALHA'} {nome}: {detalhe}"
              + (f" [ressalva: {ressalva[0]}]" if ressalva and ressalva[0] else ""))
    print(f"\nGravados: {', '.join(p.name for p in SAIDAS.values())} e {RELATORIO.name}")


if __name__ == "__main__":
    main()
