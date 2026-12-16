"""Ferramentas da Análise Brasil-China nas notas do MFA, o Ministério das Relações Exteriores da China.

Código de apoio das duas skills e do notebook desta pasta. O pesquisador não precisa abri-lo.

O que ele faz: conta, separa o texto para leitura, copia as notas sem mudar nada, confere e mostra.
O que ele NÃO faz: decidir. Quem decide o bloco de cada nota (etapa 2) é o agente, lendo a nota, e a palavra final é do
pesquisador. O conteúdo das notas fica em inglês, como o MFA publicou; nada é traduzido.

Uso pelo agente, de dentro desta pasta, com o Python do ambiente .venv:

    python ferramentas.py situacao                  o que já foi feito, com a conferência de tudo
    python ferramentas.py triagem                   etapa 1: separa os casos a conferir e prepara o arquivo de decisões
    python ferramentas.py ler 24 [25 ...]           mostra uma nota inteira, pelo id do banco
    python ferramentas.py gravar-selecao ARQUIVO    etapa 1: confere as decisões e grava o resultado
    python ferramentas.py leitura-blocos            etapa 2: prepara a leitura das notas selecionadas
    python ferramentas.py gravar-blocos ARQUIVO     etapa 2: confere os blocos e grava o resultado

Este arquivo é igual nas pastas dos dois governos. Mudou em uma, muda na outra.
"""
import argparse
import csv
import hashlib
import json
import platform
import re
import sys
import tempfile
import textwrap
import unicodedata
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

# ======================================================================================================================
# 1. CONFIGURAÇÃO: pasta, banco e marcas procuradas no texto (skill_1_seleção.md, seções 1 e 3)
# ======================================================================================================================
VERSAO = "1.0"
PASTA = Path(__file__).resolve().parent
PASTA_GOVERNO, PASTA_MFA = PASTA.parent, PASTA.parent.parent
RELATORIOS = PASTA / "Relatórios"

GOVERNOS = {"Governo Bolsonaro": {"nome": "Bolsonaro", "cor": "#2171B5", "anos": [2019, 2020, 2021, 2022]},
            "Governo Lula III": {"nome": "Lula III", "cor": "#D7301F", "anos": [2023, 2024, 2025, 2026]}}
_nfc = lambda texto: unicodedata.normalize("NFC", texto)
_lugar = tuple(_nfc(p) for p in PASTA.parts[-4:])
if (_lugar[0], _lugar[1], _lugar[3]) != ("A_IC FAPESP 2026", "Ministry of Foreign Affairs of China",
                                         "Análise Brasil-China") or _lugar[2] not in GOVERNOS:
    raise RuntimeError("Este arquivo só funciona em 'A_IC FAPESP 2026/Ministry of Foreign Affairs of China/Governo …/"
                       f"Análise Brasil-China' (está em: {PASTA}).")
GOVERNO, COR, ANOS = (GOVERNOS[_lugar[2]][c] for c in ("nome", "cor", "anos"))
PERIODO = f"{ANOS[0]}-{ANOS[-1]}"
BANCO = PASTA_GOVERNO / f"nota_mfa({PERIODO}).json"             # banco da Etapa 01: somente leitura
ARQUIVO_NOTAS = PASTA / f"notas_brasil_china_mfa({PERIODO}).json"
ARQUIVO_BLOCOS = PASTA / f"blocos_brasil_china_mfa({PERIODO}).json"
NOTEBOOK_GERAL = PASTA / f"Análise_Brasil_China_MFA_{GOVERNO.replace(' ', '_')}_({PERIODO}).ipynb"
relatorio = lambda etapa, ext: RELATORIOS / f"relatorio_{etapa}_mfa({PERIODO}).{ext}"

# Marcas procuradas no texto, em inglês. Brazil e Brazilian contam juntos (skill_análise.md, seção 3.4).
RX_BRASIL = re.compile(r"Brazil|BRAZIL")
RX_BRICS = re.compile(r"(?i:BRICS)")
RX_IA = re.compile(r"(?<!\w)(?:(?i:artificial intelligence)|AI)(?!\w)")
NOTA_DA_PAGINA = "Nota da página do Brasil no site do MFA"
LIMITE_BLOCOS = 1200                                            # palavras; nota mais longa é lida por partes (skill 2)

# Nomes de referência da skill 2, seção 3.2: ponto de partida dos blocos e vocabulário dos temas secundários
TEMAS_DE_REFERENCIA = [
    "Head-of-State Diplomacy", "Ministerial and Diplomatic Dialogue", "Multilateral Cooperation and Global Governance",
    "Peace, Security and Hotspot Issues", "Culture and People-to-People Exchanges",
    "Congratulations, Condolences and Protocol", "Trade, Investment and Infrastructure",
    "Science, Technology and Artificial Intelligence", "Climate and Green Development",
]


class Problema(Exception):
    """Erro previsto: a ferramenta para, explica e não grava nada."""


# ======================================================================================================================
# 2. LEITURA DO BANCO E DO TEXTO
# ======================================================================================================================
MESES_EN = {m: i for i, m in enumerate(("January February March April May June July August September October November "
                                        "December").split(), 1)}
fmt_data = lambda d: f"{d:%d/%m/%Y}"
fmt_int = lambda n: f"{int(n):,}".replace(",", ".")
fmt_pct = lambda x: f"{x:.1f}%".replace(".", ",")
plural = lambda n, um, varios: f"{fmt_int(n)} {um if n == 1 else varios}"
_BANCO_LIDO = {}                                                # evita reler o mesmo arquivo; se ele mudar, lê de novo


def data_da_nota(texto):
    """'October 27, 2026' -> data. No banco, a data fica como o site a mostra."""
    mes, dia, ano = re.fullmatch(r"([A-Z][a-z]+) (\d{1,2}), (\d{4})", texto).groups()
    return date(int(ano), MESES_EN[mes], int(dia))


def ler_banco():
    """Lê o banco, só para leitura. As notas vêm da mais antiga para a mais recente, com o `id` do banco (1 = a mais
    recente); `registro` guarda cada nota exatamente como está no banco. `repete` traz o id da nota de mesmo texto."""
    if not BANCO.exists():
        raise Problema(f"{BANCO.name} não está em '{PASTA_GOVERNO.name}'. O banco é gerado pela skill_extração.md.")
    versao = (BANCO.stat().st_mtime_ns, BANCO.stat().st_size)
    if _BANCO_LIDO.get("versao") == versao:
        return _BANCO_LIDO["banco"]
    bruto = BANCO.read_bytes()
    dados = json.loads(bruto.decode("utf-8"))
    coleta, registros = dados["coleta"], dados["notas"]
    if coleta["status"] != "concluída" or coleta["notas_extraidas"] != len(registros) or coleta["governo"] != GOVERNO:
        raise Problema(f"{BANCO.name}: a coleta não está concluída, o número de notas não bate ou o governo é outro.")
    if not coleta["idioma"].startswith("inglês"):
        raise Problema(f"{BANCO.name}: o idioma do banco não é o inglês.")
    passagem = next(p for p in reversed(coleta["passagens"]) if p["passagem"] == 1)
    fim = min(date(ANOS[-1], 12, 31), date.fromisoformat(passagem["fim"][:10]) - timedelta(days=1))
    textos, notas = {}, []
    for r in registros:                                         # na ordem do banco: de cada texto repetido, fica o primeiro
        corpo = re.sub(r"\s+", " ", " ".join(r["paragrafos"])).strip()
        tudo, quando = "\n".join([r["titulo"], *r["paragrafos"]]), data_da_nota(r["data"])
        notas.append({"id": r["id"], "ano": quando.year, "data": quando, "titulo": r["titulo"], "link": r["link"],
                      "paragrafos": r["paragrafos"], "registro": r, "repete": textos.get(corpo),
                      "cita_brasil": bool(RX_BRASIL.search(tudo)), "brics_no_titulo": bool(RX_BRICS.search(r["titulo"])),
                      "mencoes_a_ia": len(RX_IA.findall(tudo))})
        textos.setdefault(corpo, r["id"])
    if len({n["link"] for n in notas}) != len(notas) or {n["ano"] for n in notas} - set(ANOS):
        raise Problema(f"{BANCO.name}: há link repetido ou nota fora do período.")
    incompleto = fim < date(ANOS[-1], 12, 31)
    banco = {"arquivo": BANCO.name, "sha256": hashlib.sha256(bruto).hexdigest(), "notas": notas[::-1], "fim": fim,
             "incompleto": incompleto,
             "periodo": f"01/01/{ANOS[0]} a {fmt_data(fim)}" + (f" ({ANOS[-1]} incompleto)" if incompleto else "")}
    _BANCO_LIDO.update(versao=versao, banco=banco)
    return banco


def nota_do_banco(identificador):
    n = next((n for n in ler_banco()["notas"] if n["id"] == int(identificador)), None)
    if n is None:
        raise Problema(f"Não há nota de id {identificador} no banco. Os ids vão de 1 a {len(ler_banco()['notas'])}.")
    return n


def texto_para_leitura(nota, limite):
    """Texto que o agente lê. Nota acima do limite vem por partes: abertura, títulos internos, trechos que citam o Brasil
    ou a inteligência artificial e fim. O que foi omitido é sempre indicado."""
    trechos = [t for p in nota["paragrafos"] for t in p.split("\n") if t.strip()]
    tamanho, ultimo = [len(t.split()) for t in trechos], len(trechos) - 1
    total = sum(tamanho)
    if total <= limite:
        return f"leitura integral ({fmt_int(total)} palavras)", "\n\n".join(trechos)
    internos = [i for i, t in enumerate(trechos) if tamanho[i] <= 14 and not t.rstrip().endswith((".", ";", ":", ","))]
    fila = [*range(min(5, len(trechos))), ultimo, *internos,
            *(i for i, t in enumerate(trechos) if RX_IA.search(t)), *(i for i, t in enumerate(trechos) if RX_BRASIL.search(t))]
    escolhidos, usadas = set(), 0
    for i in fila:
        if i not in escolhidos and usadas + tamanho[i] <= limite:
            escolhidos.add(i)
            usadas += tamanho[i]
    linhas, anterior = [], -1
    for i in [*sorted(escolhidos), ultimo + 1]:
        if i > anterior + 1:
            linhas.append(f"[… {plural(i - anterior - 1, 'trecho omitido', 'trechos omitidos')} …]")
        if i <= ultimo:
            linhas.append(trechos[i])
        anterior = i
    return (f"leitura por partes ({fmt_int(usadas)} de {fmt_int(total)} palavras; a nota inteira: python ferramentas.py ler "
            f"{nota['id']})"), "\n\n".join(linhas)


# ======================================================================================================================
# 3. ETAPA 1: casos a conferir e gravação das notas que entram na análise
# ======================================================================================================================
COLUNAS_SELECAO = ["id", "data", "titulo", "situacao", "motivo", "revisao_necessaria", "ponto_a_revisar", "cita_o_brasil",
                   "brics_no_titulo", "mencoes_a_ia", "decidido_por", "link"]


def ler_json(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def gravar_texto(caminho, texto):
    """Grava de uma vez só: se algo falhar no meio, o arquivo anterior continua inteiro."""
    caminho.parent.mkdir(parents=True, exist_ok=True)
    provisorio = caminho.with_name(caminho.name + ".parcial")
    provisorio.write_text(texto, encoding="utf-8")
    provisorio.replace(caminho)


def gravar_json(caminho, conteudo):
    gravar_texto(caminho, json.dumps(conteudo, ensure_ascii=False, indent=2) + "\n")


def gravar_csv(caminho, linhas, colunas):
    """CSV para Excel: UTF-8 com BOM e ponto e vírgula."""
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas, delimiter=";")
        escritor.writeheader()
        escritor.writerows(linhas)


def ler_csv(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def precisa_conferir(nota):
    """Casos que o agente lê na etapa 1: conteúdo repetido e nota que não traz Brazil nem Brazilian."""
    return nota["repete"] is not None or not nota["cita_brasil"]


def triagem(temp):
    """Etapa 1, começo: separa os casos a conferir. Todas as outras notas entram, porque já tratam de Brasil e China."""
    banco = ler_banco()
    gravadas = {x["link"]: x for x in ler_csv(relatorio("selecao", "csv"))} if ARQUIVO_NOTAS.exists() else {}
    # além dos dois casos, voltam as decisões que o pesquisador já tomou sobre outras notas
    casos = [n for n in banco["notas"] if precisa_conferir(n)
             or gravadas.get(n["link"], {}).get("decidido_por") == "pesquisador"]
    texto, decisoes = [f"# Etapa 1, leitura: MFA {PERIODO}, governo {GOVERNO}\n",
                       f"{plural(len(casos), 'caso', 'casos')} a conferir. As outras {len(banco['notas']) - len(casos)} notas "
                       "entram sem leitura prévia: o MFA as publicou na página do Brasil.\n"], []
    for n in casos:
        antes = gravadas.get(n["link"], {})
        qual = (f"texto igual ao da nota de id {n['repete']}" if n["repete"] is not None
                else "não traz Brazil nem Brazilian" if not n["cita_brasil"] else "decisão do pesquisador")
        texto.append(f"---\n\n## id {n['id']} · {fmt_data(n['data'])} · {qual}\n\n**{n['titulo']}**\n\n"
                     + "\n\n".join(texto_para_leitura(n, LIMITE_BLOCOS)) + "\n")
        repetida = n["repete"] is not None
        decisoes.append({
            "id": n["id"], "titulo": n["titulo"],
            "decisao": antes.get("situacao") or ("descartada" if repetida else "selecionada"),
            "motivo": antes.get("motivo") or (f"Conteúdo repetido: o texto é igual ao da nota de id {n['repete']}." if repetida
                                              else ""),
            "ponto_a_revisar": antes.get("ponto_a_revisar", ""), "decidido_por": antes.get("decidido_por") or "agente"})
    leitura, arquivo = temp / f"leitura_{PERIODO}.md", temp / f"decisoes_{PERIODO}.json"
    gravar_texto(leitura, "\n".join(texto) + "\n")
    gravar_json(arquivo, {"etapa": "1, seleção", "periodo": PERIODO, "comando_do_pesquisador": "", "notas": decisoes})
    repetidas = sum(n["repete"] is not None for n in banco["notas"])
    print(f"{PERIODO}: {plural(len(banco['notas']), 'nota', 'notas')} no banco, {banco['periodo']}\n"
          f"  {repetidas:>3} com conteúdo repetido\n  {sum(not n['cita_brasil'] for n in banco['notas']):>3} sem Brazil nem "
          f"Brazilian: o agente lê\n  Leitura:  {leitura}\n  Decisões: {arquivo}")


def gravar_selecao(arquivo, substituir=False):
    """Etapa 1, fim: confere as decisões, grava o JSON das notas que entram na análise e o relatório, e atualiza o
    notebook."""
    conteudo, banco = ler_json(arquivo), ler_banco()
    if ARQUIVO_NOTAS.exists() and not substituir:
        raise Problema(f"{ARQUIVO_NOTAS.name} já existe. Para trocá-lo, por comando do pesquisador, use --substituir. Nada "
                       "foi gravado.")
    existentes, erros, decisoes = {n["id"]: n for n in banco["notas"]}, [], {}
    if conteudo.get("periodo") != PERIODO:
        erros.append(f"o arquivo é de {conteudo.get('periodo')}, e esta pasta é de {PERIODO}")
    for d in conteudo["notas"]:
        quem = f"id {d.get('id')}"
        if d.get("id") not in existentes:
            erros.append(f"{quem}: não existe no banco")
            continue
        if d["id"] in decisoes:
            erros.append(f"{quem}: aparece duas vezes")
        if d.get("decisao") not in ("selecionada", "descartada"):
            erros.append(f"{quem}: 'decisao' deve ser 'selecionada' ou 'descartada'")
        if len(d.get("motivo", "").strip()) < 20:
            erros.append(f"{quem}: 'motivo' vazio ou curto demais")
        if d.get("decidido_por") not in ("agente", "pesquisador"):
            erros.append(f"{quem}: 'decidido_por' deve ser 'agente' ou 'pesquisador'")
        elif d.get("decisao") == "descartada" and d["decidido_por"] == "agente" and existentes[d["id"]]["repete"] is None:
            erros.append(f"{quem}: só o pesquisador retira uma nota que não é repetida")
        elif (d.get("decisao") == "selecionada" and d["decidido_por"] == "agente" and not existentes[d["id"]]["cita_brasil"]
              and not d.get("ponto_a_revisar", "").strip()):
            erros.append(f"{quem}: nota sem Brazil nem Brazilian precisa de 'ponto_a_revisar', até o pesquisador confirmar")
        decisoes[d["id"]] = d
    if faltam := [f"id {n['id']}" for n in banco["notas"] if precisa_conferir(n) and n["id"] not in decisoes]:
        erros.append(f"faltam no arquivo casos a conferir: {', '.join(faltam)}")
    if len(conteudo.get("comando_do_pesquisador", "").strip()) < 10:
        erros.append("falta o 'comando_do_pesquisador', com as palavras dele")
    if erros:
        raise Problema("Nada foi gravado. Corrija o arquivo de decisões:\n  - " + "\n  - ".join(erros))

    linhas, selecionadas = [], []
    for n in banco["notas"]:
        d = decisoes.get(n["id"], {"decisao": "selecionada", "motivo": NOTA_DA_PAGINA, "decidido_por": ""})
        revisar = d.get("ponto_a_revisar", "").strip()
        linha = {"id": n["id"], "data": fmt_data(n["data"]), "titulo": n["titulo"], "situacao": d["decisao"],
                 "motivo": d["motivo"].strip(), "revisao_necessaria": "Sim" if revisar else "Não", "ponto_a_revisar": revisar,
                 "cita_o_brasil": "Sim" if n["cita_brasil"] else "Não",
                 "brics_no_titulo": "Sim" if n["brics_no_titulo"] else "Não", "mencoes_a_ia": n["mencoes_a_ia"],
                 "decidido_por": d["decidido_por"], "link": n["link"]}
        linhas.append(linha)
        if d["decisao"] == "selecionada":
            selecionadas.append({**n["registro"], "selecao": {"ano": n["ano"], **{
                c: linha[c] for c in COLUNAS_SELECAO[4:-1]}}})
    conta = lambda condicao: sum(map(bool, map(condicao, linhas)))
    repetidas = {n["id"] for n in banco["notas"] if n["repete"] is not None}
    fora, entra = (lambda x: x["situacao"] == "descartada"), (lambda x: x["situacao"] == "selecionada")
    estatisticas = {
        "total_de_notas_analisadas": len(linhas), "mencionam_o_brasil": conta(lambda x: x["cita_o_brasil"] == "Sim"),
        "selecionadas": len(selecionadas), "descartadas": conta(fora),
        "descartadas_por_conteudo_repetido": conta(lambda x: fora(x) and x["id"] in repetidas),
        "retiradas_por_comando": conta(lambda x: fora(x) and x["id"] not in repetidas),
        "selecionadas_com_brics_no_titulo": conta(lambda x: entra(x) and x["brics_no_titulo"] == "Sim"),
        "selecionadas_que_mencionam_ia": conta(lambda x: entra(x) and x["mencoes_a_ia"]),
        "pedem_revisao": conta(lambda x: x["ponto_a_revisar"]),
        "selecionadas_por_ano": {str(a): conta(lambda x: entra(x) and x["data"].endswith(str(a))) for a in ANOS}}
    origem = {"gravado_em": datetime.now().isoformat(timespec="minutes"),
              "comando_do_pesquisador": conteudo["comando_do_pesquisador"].strip(), "mudancas": []}
    if ARQUIVO_NOTAS.exists():                                  # o primeiro comando fica; a troca entra em "mudancas"
        antes, agora = ler_json(ARQUIVO_NOTAS), origem
        ids_antes, ids_agora = ({n["link"]: n["id"] for n in lista} for lista in (antes["notas"], selecionadas))
        origem = {c: antes["selecao"][c] for c in origem}
        origem["mudancas"].append({"gravado_em": agora["gravado_em"], "comando_do_pesquisador": agora["comando_do_pesquisador"],
                                   "entraram": [v for k, v in ids_agora.items() if k not in ids_antes],
                                   "sairam": [v for k, v in ids_antes.items() if k not in ids_agora]})
    gravar_json(ARQUIVO_NOTAS, {
        "selecao": {
            "conteudo": f"Notas do MFA da China sobre o Brasil, {PERIODO}, que entram na análise Brasil-China (etapa 1)",
            "governo": GOVERNO, "periodo": PERIODO, "idioma": "inglês (nada é traduzido)", "banco": banco["arquivo"],
            "sha256_do_banco": banco["sha256"], "periodo_do_banco": banco["periodo"],
            "skill": f"skill_1_seleção.md, versão {VERSAO}", **origem, "estatisticas": estatisticas},
        "notas": selecionadas})
    gravar_csv(relatorio("selecao", "csv"), linhas, COLUNAS_SELECAO)
    gravar_texto(relatorio("selecao", "md"), relatorio_da_selecao())
    executar_notebook(NOTEBOOK_GERAL)
    print("\n" + re.sub(r"[*#]", "", md_resumo()).strip() + "\n\n" + "\n".join(conferir()[1]))


# ======================================================================================================================
# 4. ETAPA 2: leitura das notas e gravação dos blocos temáticos
# ======================================================================================================================
COLUNAS_BLOCOS = ["tema", "tema_em_portugues", "id", "data", "titulo", "temas_secundarios", "palavras_chave", "motivo",
                  "revisao_necessaria", "ponto_a_revisar", "menciona_ia", "decidido_por", "link"]


def selecao():
    """Conteúdo do JSON de notas selecionadas."""
    if not ARQUIVO_NOTAS.exists():
        raise Problema("A etapa 1 ainda não foi feita. A etapa 2 usa só notas já selecionadas e não roda a etapa 1 por conta "
                       "própria: é preciso o comando do pesquisador.")
    return ler_json(ARQUIVO_NOTAS)


def notas_selecionadas_do_banco():
    """Notas selecionadas, da mais antiga para a mais recente, no formato desta ferramenta."""
    dentro = {n["link"]: n["selecao"] for n in selecao()["notas"]}
    return [{**n, "selecao": dentro[n["link"]]} for n in ler_banco()["notas"] if n["link"] in dentro]


def pasta_do_outro_governo():
    nome = next(g for g in GOVERNOS if g != _lugar[2])
    return PASTA_MFA / nome / PASTA.name


def blocos_do_outro_governo():
    arquivos = sorted(pasta_do_outro_governo().glob("blocos_brasil_china_mfa(*).json"))
    return [t for a in arquivos for t in ler_json(a)["temas"]]


def leitura_blocos(temp):
    """Etapa 2, começo: reúne as notas selecionadas num arquivo de leitura e prepara o dos blocos."""
    notas = notas_selecionadas_do_banco()
    texto = [f"# Etapa 2, leitura: MFA {PERIODO}, governo {GOVERNO}\n",
             f"{plural(len(notas), 'nota selecionada', 'notas selecionadas')} para agrupar em blocos temáticos, pelas regras da "
             "skill_2_blocos_temáticos.md, seção 3.\n"]
    temas = ler_json(ARQUIVO_BLOCOS)["temas"] if ARQUIVO_BLOCOS.exists() else []
    gravadas = {n["link"]: {"tema": t["tema"], **n["classificacao"]} for t in temas for lista in t["anos"].values() for n in lista}
    for n in notas:
        marcas = [f"cita artificial intelligence/AI {plural(n['mencoes_a_ia'], 'vez', 'vezes')}"] if n["mencoes_a_ia"] else []
        modo, corpo = texto_para_leitura(n, LIMITE_BLOCOS)
        texto.append(f"---\n\n## id {n['id']} · {fmt_data(n['data'])}\n\n**{n['titulo']}**\n\n"
                     f"{' · '.join([modo, *marcas])}\n\n{corpo}\n")
    if outros := blocos_do_outro_governo():
        texto.append("---\n\n# Blocos já usados no outro governo\n\nMesmo tema, mesmo nome.\n\n"
                     + "\n".join(f"- **{t['tema']}** ({t['tema_em_portugues']}): {t['descricao']}" for t in outros))
    leitura, arquivo = temp / f"leitura_blocos_{PERIODO}.md", temp / f"blocos_{PERIODO}.json"
    gravar_texto(leitura, "\n".join(texto) + "\n")
    anterior = lambda n, campo, vazio: gravadas.get(n["link"], {}).get(campo, vazio)
    modelo = [{c: t[c] for c in ("tema", "tema_em_portugues", "descricao")} for t in temas]
    gravar_json(arquivo, {
        "etapa": "2, blocos temáticos", "periodo": PERIODO, "comando_do_pesquisador": "", "sintese": "",
        "blocos": modelo or [{"tema": "", "tema_em_portugues": "", "descricao": ""}],
        "notas": [{"id": n["id"], "titulo": n["titulo"], "tema": anterior(n, "tema", ""),
                   "temas_secundarios": anterior(n, "temas_secundarios", []),
                   "palavras_chave": anterior(n, "palavras_chave", []), "motivo": anterior(n, "motivo", ""),
                   "ponto_a_revisar": anterior(n, "ponto_a_revisar", ""),
                   "decidido_por": anterior(n, "decidido_por", "agente")} for n in notas]})
    prontas = sum(n["link"] in gravadas for n in notas)
    print(f"{plural(len(notas), 'nota selecionada', 'notas selecionadas')} de {PERIODO}\n  Leitura: {leitura}\n"
          f"  Blocos:  {arquivo}" + (f"\n  {prontas} já tinham bloco e vieram preenchidas" if prontas else ""))


def gravar_blocos(arquivo, substituir=False):
    """Etapa 2, fim: confere os blocos, grava o JSON (tema → ano → notas) e o relatório, e atualiza o notebook."""
    conteudo = ler_json(arquivo)
    if ARQUIVO_BLOCOS.exists() and not substituir:
        raise Problema(f"{ARQUIVO_BLOCOS.name} já existe. Para trocá-lo, por comando do pesquisador, use --substituir. Nada foi "
                       "gravado.")
    notas = {n["id"]: n for n in notas_selecionadas_do_banco()}
    temas = {b.get("tema", "").strip(): {c: b.get(c, "").strip() for c in ("tema_em_portugues", "descricao")}
             for b in conteudo["blocos"]}
    erros, vistas = [], set()
    if conteudo.get("periodo") != PERIODO:
        erros.append(f"o arquivo é de {conteudo.get('periodo')}, e esta pasta é de {PERIODO}")
    if len(temas) != len(conteudo["blocos"]):
        erros.append("há dois blocos com o mesmo nome")
    erros += [f"bloco '{t or '(sem nome)'}': falta o nome em inglês, o nome em português ou a descrição"
              for t, b in temas.items() if not t or not b["tema_em_portugues"] or len(b["descricao"]) < 20]
    for d in conteudo["notas"]:
        quem = f"id {d.get('id')}"
        if d.get("id") not in notas:
            erros.append(f"{quem}: não está entre as notas selecionadas")
            continue
        if d["id"] in vistas:
            erros.append(f"{quem}: aparece duas vezes")
        vistas.add(d["id"])
        tema = d.get("tema", "").strip()
        if tema not in temas:
            erros.append(f"{quem}: o tema '{tema}' não está na lista de blocos")
        erros += [f"{quem}: o tema secundário '{t}' repete o bloco da nota ou não é nome de bloco nem de referência (skill 2, 3.2)"
                  for t in d.get("temas_secundarios", []) if t == tema or t not in (*temas, *TEMAS_DE_REFERENCIA)]
        corpo = "\n".join([notas[d["id"]]["titulo"], *notas[d["id"]]["paragrafos"]]).lower()
        erros += [f"{quem}: a palavra-chave '{p}' não está no texto da nota"
                  for p in d.get("palavras_chave", []) if p.lower() not in corpo]
        if not 2 <= len(d.get("palavras_chave", [])) <= 5:
            erros.append(f"{quem}: 'palavras_chave' deve ter de 2 a 5 termos tirados da nota")
        if len(d.get("motivo", "").strip()) < 20:
            erros.append(f"{quem}: 'motivo' vazio ou curto demais")
        if d.get("decidido_por") not in ("agente", "pesquisador"):
            erros.append(f"{quem}: 'decidido_por' deve ser 'agente' ou 'pesquisador'")
    if faltam := [f"id {n}" for n in notas if n not in vistas]:
        erros.append(f"notas selecionadas sem bloco: {', '.join(faltam)}")
    usados = Counter(d.get("tema", "").strip() for d in conteudo["notas"])
    erros += [f"bloco '{t}': nenhuma nota" for t in temas if t and not usados[t]]
    if len(conteudo.get("comando_do_pesquisador", "").strip()) < 10:
        erros.append("falta o 'comando_do_pesquisador', com as palavras dele")
    if len(conteudo.get("sintese", "").strip()) < 80:
        erros.append("falta a 'sintese' dos blocos")
    if erros:
        raise Problema("Nada foi gravado. Corrija o arquivo de blocos:\n  - " + "\n  - ".join(erros))

    decisoes, saida, linhas = {d["id"]: d for d in conteudo["notas"]}, [], []
    for numero, (tema, quantas) in enumerate(sorted(usados.items(), key=lambda x: (-x[1], x[0])), 1):
        por_ano = {}
        for n in notas.values():
            d = decisoes[n["id"]]
            if d["tema"].strip() != tema:
                continue
            revisar = d.get("ponto_a_revisar", "").strip()
            classificacao = {"temas_secundarios": d.get("temas_secundarios", []), "palavras_chave": d["palavras_chave"],
                             "motivo": d["motivo"].strip(),
                             "revisao_necessaria": "Sim" if revisar else "Não", "ponto_a_revisar": revisar,
                             "menciona_ia": "Sim" if n["mencoes_a_ia"] else "Não", "decidido_por": d["decidido_por"]}
            por_ano.setdefault(str(n["ano"]), []).append({
                "titulo": n["titulo"], "paragrafos": n["paragrafos"], "data": n["registro"]["data"], "id": n["id"],
                "link": n["link"], "classificacao": classificacao})
            linhas.append({"tema": tema, "tema_em_portugues": temas[tema]["tema_em_portugues"], "id": n["id"],
                           "data": fmt_data(n["data"]), "titulo": n["titulo"], "link": n["link"], **classificacao,
                           **{c: "; ".join(classificacao[c]) for c in ("temas_secundarios", "palavras_chave")}})
        saida.append({"numero": numero, "tema": tema, **temas[tema], "total_de_notas": quantas,
                      "porcentagem": round(100 * quantas / len(notas), 1), "anos": por_ano})
    origem = {"gravado_em": datetime.now().isoformat(timespec="minutes"),
              "comando_do_pesquisador": conteudo["comando_do_pesquisador"].strip(), "mudancas": []}
    if ARQUIVO_BLOCOS.exists():                                 # o primeiro comando fica; a troca entra em "mudancas"
        antes, agora = ler_json(ARQUIVO_BLOCOS), origem
        tema_antes = {n["link"]: t["tema"] for t in antes["temas"] for lista in t["anos"].values() for n in lista}
        origem = {c: antes["blocos"][c] for c in origem}
        origem["mudancas"].append({
            "gravado_em": agora["gravado_em"], "comando_do_pesquisador": agora["comando_do_pesquisador"],
            "notas_que_mudaram_de_bloco": [
                f"id {x['id']}: {tema_antes.get(x['link'], 'não estava')} → {x['tema']}"
                for x in linhas if tema_antes.get(x["link"]) != x["tema"]]})
    gravar_json(ARQUIVO_BLOCOS, {
        "blocos": {
            "conteudo": f"Notas do MFA da China sobre o Brasil, {PERIODO}, organizadas em blocos temáticos (etapa 2): tema → "
                        "ano → título, parágrafos e data. As notas do MFA não têm número: `id` é a posição no banco",
            "governo": GOVERNO, "anos": ANOS, "idioma": "inglês (nada é traduzido)", "total_de_notas": len(notas),
            "total_de_blocos": len(saida), "origem": {"arquivo": ARQUIVO_NOTAS.name, "sha256": sha_de(ARQUIVO_NOTAS)},
            "skill": f"skill_2_blocos_temáticos.md, versão {VERSAO}", **origem, "sintese": conteudo["sintese"].strip()},
        "temas": saida})
    gravar_csv(relatorio("blocos", "csv"), linhas, COLUNAS_BLOCOS)
    gravar_texto(relatorio("blocos", "md"), relatorio_dos_blocos())
    executar_notebook(NOTEBOOK_GERAL)
    for t in saida:
        print(f"{t['total_de_notas']:>4}  {fmt_pct(t['porcentagem']):>6}  {t['tema']} ({t['tema_em_portugues']})")
    avisos = [f"{t['tema']}: só {plural(t['total_de_notas'], 'nota', 'notas')}" for t in saida if t["total_de_notas"] < 3] \
        + [f"{t['tema']}: mais da metade das notas" for t in saida if t["porcentagem"] > 50] \
        + ([] if 4 <= len(saida) <= 8 else [f"{len(saida)} blocos, fora da faixa de 4 a 8"])
    if avisos:
        print("\nRever antes de entregar (skill 2, seção 3.4): " + "; ".join(avisos))
    print("\n" + "\n".join(conferir()[1]))


# ======================================================================================================================
# 5. CONFERÊNCIA: os arquivos gravados contra o banco
# ======================================================================================================================
sha_de = lambda caminho: hashlib.sha256(caminho.read_bytes()).hexdigest()


def conferir():
    """Refaz as contas e compara cada texto gravado com o banco. Devolve (tudo certo?, linhas do resultado)."""
    problemas, banco = [], ler_banco()
    if ARQUIVO_NOTAS.exists():
        gravado = selecao()
        e, originais = gravado["selecao"]["estatisticas"], {n["link"]: n["registro"] for n in banco["notas"]}
        if gravado["selecao"]["sha256_do_banco"] != banco["sha256"]:
            problemas.append(f"o banco mudou depois da seleção ({banco['arquivo']} tem agora {len(banco['notas'])} notas). Refazer "
                             "a etapa 1, por comando")
        else:
            problemas += [f"id {n['id']}: o texto gravado não é igual ao do banco" for n in gravado["notas"]
                          if {k: v for k, v in n.items() if k != "selecao"} != originais.get(n["link"])]
        if not (e["total_de_notas_analisadas"] == e["selecionadas"] + e["descartadas"]
                and e["descartadas"] == e["descartadas_por_conteudo_repetido"] + e["retiradas_por_comando"]
                and e["selecionadas"] == len(gravado["notas"]) == sum(e["selecionadas_por_ano"].values())):
            problemas.append("os totais da seleção não fecham")
        tabela = relatorio("selecao", "csv")
        if not tabela.exists() or not relatorio("selecao", "md").exists():
            problemas.append("falta um relatório da seleção em Relatórios/")
        elif {x["link"] for x in ler_csv(tabela) if x["situacao"] == "selecionada"} != {n["link"] for n in gravado["notas"]}:
            problemas.append("o relatório e o JSON não têm as mesmas notas selecionadas")
    if ARQUIVO_BLOCOS.exists():
        d = ler_json(ARQUIVO_BLOCOS)
        if not ARQUIVO_NOTAS.exists() or sha_de(ARQUIVO_NOTAS) != d["blocos"]["origem"]["sha256"]:
            problemas.append(f"{ARQUIVO_BLOCOS.name}: a seleção mudou depois dos blocos. Refazer a etapa 2, por comando")
        dentro = [n for t in d["temas"] for lista in t["anos"].values() for n in lista]
        textos = {n["link"]: (n["titulo"], n["paragrafos"], n["registro"]["data"]) for n in banco["notas"]}
        if len({n["link"] for n in dentro}) != len(dentro) or len(dentro) != d["blocos"]["total_de_notas"]:
            problemas.append(f"{ARQUIVO_BLOCOS.name}: há nota repetida ou faltando")
        problemas += [f"{ARQUIVO_BLOCOS.name}: a nota de id {n['id']} não é igual ao banco" for n in dentro
                      if textos.get(n["link"]) not in (None, (n["titulo"], n["paragrafos"], n["data"]))]
    outra = pasta_do_outro_governo() / Path(__file__).name
    if outra.exists() and outra.read_bytes() != Path(__file__).read_bytes():
        problemas.append("ferramentas.py está diferente nas pastas dos dois governos. As duas cópias têm de ser iguais")
    if problemas:
        return False, ["Conferência: há o que resolver"] + [f"  - {p}" for p in problemas]
    return True, ["Conferência: tudo certo" + ("" if ARQUIVO_NOTAS.exists() else " (nada gravado ainda)")]


# ======================================================================================================================
# 6. RELATÓRIOS: os mesmos textos aparecem nos relatórios e no notebook
# ======================================================================================================================
CABECALHO = ("Iniciação Científica *As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência "
             "Artificial* (FAPESP, Processo nº 2026/04597-1) · Etapa {} da Análise Brasil-China\n")


def md(texto):
    """Texto das notas dentro do Markdown: os sinais de formatação aparecem como estão."""
    return re.sub(r"([\\|*_\[\]<>`$#~])", r"\\\1", str(texto).replace("\n", " ")).strip()


def tabela_md(colunas, linhas):
    return "\n".join(["| " + " | ".join(colunas) + " |", "|" + "---|" * len(colunas)]
                     + ["| " + " | ".join(str(c) for c in linha) + " |" for linha in linhas])


elo = lambda titulo, link: f"[{md(titulo)}]({link})"
_quando = lambda iso: f"{datetime.fromisoformat(iso):%d/%m/%Y, %Hh%M}"
_gravacao = lambda d: f"gravado em {_quando(d['gravado_em'])}" + (
    f", alterado em {_quando(d['mudancas'][-1]['gravado_em'])}" if d["mudancas"] else "")
_rotulo = lambda ano: f"{ano}*" if ler_banco()["incompleto"] and ano == ANOS[-1] else str(ano)


def md_resumo(nivel=3):
    """O quadro pedido pelo pesquisador, adaptado às notas do MFA."""
    s = selecao()["selecao"]
    e = s["estatisticas"]
    linhas = [
        f"{'#' * nivel} 📊 Resumo das Estatísticas Gerais · MFA {PERIODO}\n",
        f"- **Total de Notas Analisadas no Dataset:** {fmt_int(e['total_de_notas_analisadas'])}",
        f"- **Total de Notas que Mencionam o Brasil (Brazil/Brazilian):** {fmt_int(e['mencionam_o_brasil'])}",
        f"- **Total de Notas SELECIONADAS (Relevantes para a Pesquisa):** {fmt_int(e['selecionadas'])}",
        f"- **Total de Notas DESCARTADAS:** {fmt_int(e['descartadas'])}",
        f"  - **Descartadas por Conteúdo Repetido:** {fmt_int(e['descartadas_por_conteudo_repetido'])}",
        f"  - **Retiradas por Comando do Pesquisador:** {fmt_int(e['retiradas_por_comando'])}\n"]
    return "\n".join(linhas) + (
        f"\nDas selecionadas, {plural(e['selecionadas_com_brics_no_titulo'], 'traz', 'trazem')} o BRICS no título e "
        f"{plural(e['selecionadas_que_mencionam_ia'], 'menciona', 'mencionam')} a inteligência artificial. "
        + (f"{plural(e['pedem_revisao'], 'decisão pede', 'decisões pedem')} a revisão do pesquisador. "
           if e["pedem_revisao"] else "Nenhuma decisão pede a revisão do pesquisador. ")
        + f"Período do banco: {s['periodo_do_banco']}.")


def md_por_ano():
    """Notas selecionadas em cada ano, com as que trazem o BRICS no título e as que mencionam a inteligência artificial."""
    notas = selecao()["notas"]
    conta = lambda ano, condicao: sum(n["selecao"]["ano"] == ano and bool(condicao(n["selecao"])) for n in notas)
    medidas = [("**Notas selecionadas**", lambda s: True), ("com o BRICS no título", lambda s: s["brics_no_titulo"] == "Sim"),
               ("que mencionam a inteligência artificial", lambda s: s["mencoes_a_ia"])]
    linhas = []
    for nome, condicao in medidas:
        valores = [conta(a, condicao) for a in ANOS]
        linhas.append([nome, *valores, sum(valores)])
    return tabela_md(["", *map(_rotulo, ANOS), "Total"], linhas) + (
        f"\n\n\\* {ANOS[-1]} incompleto no banco: até {fmt_data(ler_banco()['fim'])}." if ler_banco()["incompleto"] else "")


def md_selecionadas():
    return tabela_md(["Ano", "Id", "Data", "Título", "Menções a IA"], [
        [n["ano"], n["id"], fmt_data(n["data"]), elo(n["titulo"], n["link"]), n["mencoes_a_ia"] or "—"]
        for n in notas_selecionadas_do_banco()])


def md_revisao():
    linhas = [[x["id"], x["data"], elo(x["titulo"], x["link"]), x["situacao"], md(x["motivo"]), md(x["ponto_a_revisar"]) or "—"]
              for x in ler_csv(relatorio("selecao", "csv")) if x["revisao_necessaria"] == "Sim" or x["situacao"] == "descartada"]
    return tabela_md(["Id", "Data", "Título", "Situação", "Motivo", "O que decidir"], linhas) if linhas \
        else "Nenhuma nota ficou em dúvida nem saiu da análise."


def relatorio_da_selecao():
    s = selecao()["selecao"]
    partes = [
        f"# Notas da relação Brasil-China: MFA da China, {PERIODO}\n", CABECALHO.format(1),
        f"Governo {GOVERNO} · {_gravacao(s)} · {s['skill']}  \nComando do pesquisador: “{md(s['comando_do_pesquisador'])}”\n",
        md_resumo(2) + "\n", "## Notas por ano\n", md_por_ano() + "\n",
        "## Para a decisão do pesquisador\n", md_revisao() + "\n", "## Notas que entram na análise\n", md_selecionadas() + "\n",
        "## Como foi feito\n",
        "1. **Sem peneira de assunto.** O MFA publicou todas estas notas na página do Brasil, e elas já tratam da relação com a "
        "China. Por isso entram todas, menos as de conteúdo repetido.\n"
        "2. **Conteúdo repetido:** de duas notas com o mesmo texto, fica a primeira do banco.\n"
        "3. **Notas sem *Brazil* nem *Brazilian*:** o agente leu cada uma e a deixou para a decisão do pesquisador.\n"
        "4. **Cópia** das notas para o JSON, em inglês e sem mudar nada, e conferência com o banco.\n",
        f"Banco: `{s['banco']}`, {s['periodo_do_banco']}, SHA-256 `{s['sha256_do_banco']}`. As notas do MFA não têm número: o *id* "
        f"é a posição no banco, e 1 é a mais recente. A situação de cada nota está em `{relatorio('selecao', 'csv').name}`."]
    if s["mudancas"]:
        ids = lambda lista: ", ".join(f"id {i}" for i in lista) or "—"
        partes += ["\n## Mudanças desde a primeira versão\n", tabela_md(
            ["Data", "Comando do pesquisador", "Entraram", "Saíram"],
            [[_quando(m["gravado_em"]), f"“{md(m['comando_do_pesquisador'])}”", ids(m["entraram"]), ids(m["sairam"])]
             for m in s["mudancas"]])]
    return "\n".join(partes) + "\n"


def md_quadro_de_blocos():
    """Bloco temático | Descrição | Quantidade | % do total, do maior para o menor."""
    return tabela_md(["Bloco Temático", "Em português", "Descrição / Eixo Central", "Qtd. Notas", "% do Total"], [
        [f"**{md(t['tema'])}**", md(t["tema_em_portugues"]), md(t["descricao"]), f"**{t['total_de_notas']}**",
         fmt_pct(t["porcentagem"])] for t in ler_json(ARQUIVO_BLOCOS)["temas"]])


def md_outros_temas():
    """O que o quadro não mostra: os temas secundários e as notas que citam a inteligência artificial."""
    notas = [(t["tema"], n["classificacao"]) for t in ler_json(ARQUIVO_BLOCOS)["temas"] for lista in t["anos"].values()
             for n in lista]
    lista = lambda contagem: "; ".join(f"{md(t)}, {n}" for t, n in contagem.most_common())
    secundarios = Counter(s for _, c in notas for s in c["temas_secundarios"])
    ia = Counter(tema for tema, c in notas if c["menciona_ia"] == "Sim")
    return ("**Temas secundários**, pelo número de notas em que aparecem além do bloco principal: "
            + (f"{lista(secundarios)}." if secundarios else "nenhum.") + "\n\n**Inteligência artificial.** "
            + (f"{plural(ia.total(), 'nota cita', 'notas citam')} o tema, por bloco: {lista(ia)}." if ia
               else "Nenhuma nota cita o tema."))


def md_bloco(t, completo=True):
    """As notas de um bloco, ano a ano."""
    linhas = []
    for ano, notas in t["anos"].items():
        for n in notas:
            c = n["classificacao"]
            linha = [ano, n["id"], fmt_data(data_da_nota(n["data"])), elo(n["titulo"], n["link"])]
            linhas.append(linha + ([md("; ".join(c["temas_secundarios"])) or "—", md(", ".join(c["palavras_chave"])),
                                    md(c["motivo"]), c["revisao_necessaria"]] if completo else []))
    colunas = ["Ano", "Id", "Data", "Título"] + (
        ["Temas secundários", "Palavras-chave", "Por que está neste bloco", "Revisão"] if completo else [])
    return f"{md(t['tema_em_portugues'])}. {md(t['descricao'])}\n\n" + tabela_md(colunas, linhas)


def relatorio_dos_blocos():
    d = ler_json(ARQUIVO_BLOCOS)
    b = d["blocos"]
    duvidas = [[n["id"], md(t["tema"]), elo(n["titulo"], n["link"]), md(n["classificacao"]["ponto_a_revisar"])]
               for t in d["temas"] for lista in t["anos"].values() for n in lista if n["classificacao"]["ponto_a_revisar"]]
    partes = [
        f"# Blocos temáticos das notas da relação Brasil-China: MFA da China, {PERIODO}\n", CABECALHO.format(2),
        f"Governo {GOVERNO} · {_gravacao(b)} · {b['skill']}  \nComando do pesquisador: “{md(b['comando_do_pesquisador'])}”\n",
        f"## Quadro dos blocos\n\n{plural(b['total_de_notas'], 'nota', 'notas')} em "
        f"{plural(b['total_de_blocos'], 'bloco', 'blocos')}. Cada nota está em um bloco só.\n", md_quadro_de_blocos(),
        "\nAs porcentagens são arredondadas e podem não somar exatamente 100%.\n", md_outros_temas() + "\n",
        f"**Síntese do agente.** {b['sintese']}\n", "## Para a decisão do pesquisador\n",
        (tabela_md(["Id", "Bloco", "Título", "O que decidir"], duvidas) if duvidas else "Nenhuma nota ficou em dúvida.") + "\n",
        "## Notas de cada bloco\n"]
    for t in d["temas"]:
        partes.append(f"### {t['numero']}. {md(t['tema'])} ({plural(t['total_de_notas'], 'nota', 'notas')})\n\n{md_bloco(t)}\n")
    partes.append("## Como foi feito\n\nO agente leu as notas selecionadas na etapa 1, em inglês, definiu os blocos e pôs cada nota "
                  "no bloco do seu assunto principal, pelas regras da `skill_2_blocos_temáticos.md`. Nota com mais de 1.200 "
                  "palavras foi lida por partes: abertura, títulos internos, trechos sobre o Brasil e a inteligência artificial e "
                  f"fim. Os outros assuntos estão em \"temas secundários\". Arquivo de origem: `{b['origem']['arquivo']}`.")
    if b["mudancas"]:
        partes += ["\n## Mudanças desde a primeira versão\n", tabela_md(
            ["Data", "Comando do pesquisador", "Notas que mudaram de bloco"],
            [[_quando(m["gravado_em"]), f"“{md(m['comando_do_pesquisador'])}”",
              "<br>".join(map(md, m["notas_que_mudaram_de_bloco"])) or "—"] for m in b["mudancas"]])]
    return "\n".join(partes) + "\n"


# ======================================================================================================================
# 7. EXECUÇÃO DO NOTEBOOK
# ======================================================================================================================
def executar_notebook(caminho):
    """Executa um notebook desta pasta do começo ao fim e grava as saídas. Se uma célula falhar, o arquivo não muda."""
    import nbformat
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError
    if not caminho.exists():
        print(f"{caminho.name} não existe nesta pasta: não foi atualizado.")
        return
    nb = nbformat.read(caminho, as_version=4)
    try:
        NotebookClient(nb, timeout=900, kernel_name="python3", record_timing=False,
                       extra_arguments=["--IPKernelApp.log_level=40"], resources={"metadata": {"path": str(PASTA)}}).execute()
    except CellExecutionError as erro:
        print(f"{caminho.name}: uma célula falhou e o notebook ficou como estava.\n{str(erro)[-900:]}")
        return
    nbformat.write(nb, caminho)
    print(f"{caminho.name}: executado.")


# ======================================================================================================================
# 8. VISUALIZAÇÃO: funções chamadas pelas células do notebook
# ======================================================================================================================
TINTA, TINTA_2, CINZA_LINHA, GRADE = "#1A1A1A", "#555555", "#BDBDBD", "#E6E6E6"
COR_GOVERNO = {g["nome"]: g["cor"] for g in GOVERNOS.values()}  # azul Bolsonaro, vermelho Lula III
COR_PAIS = {"Brazil": "#2E9E4F", "United States": "#1F3F8F", "China": "#B2182B", "European Union": "#EDB120"}
CORES_DE_CATEGORIAS = ["#E69F00", "#009E73", "#6E2C8F", "#56B4E9", "#8C510A"]
LARGURA_FIG = 25 / 2.54                                         # 25 cm
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.labelsize": 10, "axes.labelcolor": TINTA_2,
    "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "xtick.color": TINTA_2, "ytick.color": TINTA_2,
    "axes.edgecolor": CINZA_LINHA, "axes.linewidth": 0.8, "figure.dpi": 110, "savefig.dpi": 300,
    "figure.facecolor": "white", "axes.facecolor": "white"})
EXEMPLOS = {1: "“Execute a skill 1 nas notas do MFA do governo {}.”", 2: "“Execute a skill 2 nas notas do MFA do governo {}.”"}


def mostrar_md(texto):
    from IPython.display import Markdown, display
    display(Markdown(texto))


def _aguardando(etapa):
    mostrar_md(f"*Aguardando o comando do pesquisador para a etapa {etapa}. Exemplo: {EXEMPLOS[etapa].format(GOVERNO)}*")


def situacao():
    """Quadro do que já foi feito e conferência dos arquivos gravados."""
    linhas = [["1. Seleção", "*Aguardando comando*", "—"], ["2. Blocos temáticos", "*Aguardando comando*", "—"]]
    if ARQUIVO_NOTAS.exists():
        s = selecao()["selecao"]
        e = s["estatisticas"]
        linhas[0][1:] = [f"**{e['selecionadas']}** de {e['total_de_notas_analisadas']} notas · {_gravacao(s)}",
                         f"`{ARQUIVO_NOTAS.name}`"]
    if ARQUIVO_BLOCOS.exists():
        b = ler_json(ARQUIVO_BLOCOS)["blocos"]
        linhas[1][1:] = [f"**{b['total_de_blocos']}** blocos, {b['total_de_notas']} notas · {_gravacao(b)}",
                         f"`{ARQUIVO_BLOCOS.name}`"]
    certo, resultado = conferir()
    mostrar_md(f"**MFA, governo {GOVERNO}, {PERIODO}**\n\n" + tabela_md(["Etapa", "Situação", "Arquivo"], linhas)
               + "\n\n" + ("" if certo else "⚠️ ") + "\n".join(resultado))


def resumo_geral():
    """Os números do Resumo das Estatísticas Gerais e as notas de cada ano."""
    mostrar_md(f"{md_resumo()}\n\n{md_por_ano()}") if ARQUIVO_NOTAS.exists() else _aguardando(1)


def notas_selecionadas():
    mostrar_md(md_selecionadas()) if ARQUIVO_NOTAS.exists() else _aguardando(1)


def notas_para_revisao():
    mostrar_md(md_revisao()) if ARQUIVO_NOTAS.exists() else _aguardando(1)


# --- Figuras ---
def estilo_eixos(ax, grade="x"):
    """Sem moldura em cima e à direita; grade fina no eixo dos valores."""
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    if grade:
        ax.grid(axis=grade, color=GRADE, linewidth=0.8)
        ax.set_axisbelow(True)
    ax.tick_params(length=3, color=CINZA_LINHA)


def quebrar(texto, largura):
    """Quebra um nome longo em linhas de tamanho parecido, sem deixar uma palavra sozinha no fim."""
    linhas = lambda w: textwrap.wrap(texto, w, break_on_hyphens=False)
    return next("\n".join(linhas(w)) for w in range(largura // 2, largura + 1) if len(linhas(w)) == len(linhas(largura)))


def finalizar(fig, titulo, subtitulo, legenda=None, gravar=None):
    """Título e subtítulo no alto, à esquerda, e legenda abaixo deles. A figura só vai para Relatórios/figuras/ (PNG a 300
    dpi e PDF) com gravar='nome', por comando do pesquisador, e nunca por cima de outra."""
    altura, sub = fig.get_figheight(), textwrap.fill(subtitulo, 126)
    n = sub.count("\n") + 1
    fig.tight_layout(rect=(0, 0, 1, 1 - (0.54 + 0.21 * n + (0.36 if legenda else 0)) / altura))
    y = 1 - 0.14 / altura
    fig.text(0.01, y, titulo, ha="left", va="top", fontsize=13, fontweight="bold", color=TINTA)
    y -= 0.32 / altura
    fig.text(0.01, y, sub, ha="left", va="top", fontsize=10, color=TINTA_2, linespacing=1.4)
    if legenda:
        fig.legend(handles=legenda, loc="upper left", bbox_to_anchor=(0.005, y - (0.21 * n + 0.06) / altura),
                   ncol=len(legenda), frameon=False, fontsize=9.5, handlelength=1.5, columnspacing=1.8)
    if gravar:
        pasta = RELATORIOS / "figuras"
        pasta.mkdir(parents=True, exist_ok=True)
        if (pasta / f"{gravar}.png").exists():
            raise Problema(f"{gravar}.png já existe em Relatórios/figuras/: use outro nome.")
        for extensao in ("png", "pdf"):
            fig.savefig(pasta / f"{gravar}.{extensao}", bbox_inches="tight")
    plt.show()


def figura_no_tempo(gravar=None):
    """Um círculo por nota selecionada, no mês de publicação. Vazado: nota com o BRICS no título. Cheio: as outras."""
    if not ARQUIVO_NOTAS.exists():
        return _aguardando(1)
    posicao = lambda ano, mes: 12 * (ano - ANOS[0]) + mes - 1
    pilhas = Counter()
    fig, ax = plt.subplots(figsize=(LARGURA_FIG, 3))
    for n in sorted(notas_selecionadas_do_banco(), key=lambda n: (n["ano"], n["data"].month, n["brics_no_titulo"])):
        x = posicao(n["ano"], n["data"].month)
        pilhas[x] += 1
        ax.scatter(x, pilhas[x], s=66, facecolor="white" if n["brics_no_titulo"] else COR, edgecolor=COR, linewidth=1.6, zorder=3)
    maximo, fim = max(pilhas.values()), ler_banco()["fim"]
    if ler_banco()["incompleto"]:                               # meses sem dados ou cobertos só em parte
        ultimo = 12 * len(ANOS) - 0.5
        ax.axvspan(posicao(fim.year, fim.month) - 0.5, ultimo, color="#F2F2F2", zorder=0, linewidth=0)
        ax.text(ultimo, 1.02, f"banco até {fim:%d/%m}", transform=ax.get_xaxis_transform(), ha="right", va="bottom",
                fontsize=9, color=TINTA_2)
    ax.set_xticks([posicao(a, m) for a in ANOS for m in (1, 4, 7, 10)],
                  [f"{MESES[m - 1]}\n{a}" if m == 1 else MESES[m - 1] for a in ANOS for m in (1, 4, 7, 10)])
    for ano in ANOS[1:]:
        ax.axvline(posicao(ano, 1) - 0.5, color=CINZA_LINHA, linewidth=0.8, zorder=1)
    ax.set_xlim(-0.7, 12 * len(ANOS) - 0.3)
    ax.set_ylim(0.3, maximo + 0.7)
    passo = 1 if maximo <= 8 else 2
    ax.set_yticks(range(passo, maximo + 1, passo))
    ax.set_ylabel("Notas no mês")
    estilo_eixos(ax, "y")
    fig.set_figheight(max(3.2, 2.15 + 0.19 * maximo))
    circulo = lambda cheio, nome: Line2D([], [], marker="o", linestyle="", markersize=8.5, markeredgewidth=1.6,
                                         markeredgecolor=COR, markerfacecolor=COR if cheio else "white", label=nome)
    finalizar(fig, "Quando o MFA publicou as notas sobre o Brasil",
              f"Notas do MFA da China, governo {GOVERNO}, {PERIODO}. Cada círculo é uma nota; a pilha é o total do mês.",
              [circulo(False, "BRICS no título"), circulo(True, "Outras notas")], gravar)


def quadro_de_blocos():
    if not ARQUIVO_BLOCOS.exists():
        return _aguardando(2)
    b = ler_json(ARQUIVO_BLOCOS)["blocos"]
    mostrar_md(f"**MFA, {PERIODO}: {b['total_de_notas']} notas em {b['total_de_blocos']} blocos**\n\n{md_quadro_de_blocos()}"
               f"\n\nCada nota está em um bloco só. Porcentagens arredondadas.\n\n{md_outros_temas()}\n\n**Síntese do agente.** "
               f"{b['sintese']}")


def figura_blocos(gravar=None):
    """À esquerda, o total de notas de cada bloco; à direita, as notas de cada bloco em cada ano."""
    if not ARQUIVO_BLOCOS.exists():
        return _aguardando(2)
    d = ler_json(ARQUIVO_BLOCOS)
    temas = d["temas"]
    grade = [[len(t["anos"].get(str(a), [])) for a in ANOS] for t in temas]
    topo = max(map(max, grade))
    fig, (barras, mapa) = plt.subplots(1, 2, figsize=(LARGURA_FIG, 0.52 * len(temas) + 1.55), sharey=True,
                                       gridspec_kw={"width_ratios": [1.15, 0.28 + 0.24 * len(ANOS)]})
    totais = [t["total_de_notas"] for t in temas]
    barras.barh(range(len(temas)), totais, height=0.48, color=COR)
    for y, total in enumerate(totais):
        barras.text(total + max(totais) * 0.015, y, str(total), va="center", fontsize=10, color=TINTA)
    barras.set_yticks(range(len(temas)), [quebrar(t["tema"], 36) for t in temas])
    barras.set_ylim(len(temas) - 0.5, -0.5)
    barras.set_xlim(0, max(totais) * 1.1)
    barras.xaxis.get_major_locator().set_params(integer=True)
    barras.set_xlabel("Total de notas")
    estilo_eixos(barras)
    barras.tick_params(axis="y", length=0)
    escala = LinearSegmentedColormap.from_list("governo", ["#F7F7F7", COR])
    mapa.pcolormesh([x - 0.5 for x in range(len(ANOS) + 1)], [y - 0.5 for y in range(len(temas) + 1)], grade, cmap=escala,
                    vmin=0, vmax=topo, edgecolors="white", linewidth=2.5)
    for y, linha in enumerate(grade):
        for x, valor in enumerate(linha):
            mapa.text(x, y, str(valor) if valor else "–", ha="center", va="center", fontsize=10,
                      color="white" if valor > 0.75 * topo else TINTA if valor else TINTA_2)
    somas = [sum(linha[x] for linha in grade) for x in range(len(ANOS))]
    mapa.set_xticks(range(len(ANOS)), [f"{_rotulo(a)}\n({plural(s, 'nota', 'notas')})" for a, s in zip(ANOS, somas)])
    mapa.set_xlabel("Notas por ano")
    mapa.tick_params(length=0)
    for lado in mapa.spines.values():
        lado.set_visible(False)
    finalizar(fig, "Blocos temáticos das notas do MFA sobre o Brasil",
              f"Notas do MFA da China, governo {GOVERNO}, {PERIODO}: {d['blocos']['total_de_notas']} notas, cada uma em um bloco só."
              + (" * Ano incompleto." if ler_banco()["incompleto"] else ""), gravar=gravar)


def notas_por_bloco(completo=False):
    """Lista das notas de cada bloco, ano a ano. completo=True: com os temas secundários e o motivo."""
    if not ARQUIVO_BLOCOS.exists():
        return _aguardando(2)
    nome = relatorio("blocos", "md").name
    mostrar_md("\n\n".join(f"#### {t['numero']}. {md(t['tema'])} · {plural(t['total_de_notas'], 'nota', 'notas')}\n\n"
                           f"{md_bloco(t, completo)}" for t in ler_json(ARQUIVO_BLOCOS)["temas"])
               + f"\n\nMotivo de cada nota: [`{nome}`](Relatórios/{nome})")


# ======================================================================================================================
# 9. ETAPA 3: dados e buscas para as análises pedidas pelo pesquisador
# ======================================================================================================================
def carregar_notas():
    """Tabela com uma linha por nota selecionada. `texto` é o corpo em inglês, como está no banco."""
    if not ARQUIVO_NOTAS.exists():
        _aguardando(1)
        return pd.DataFrame()
    onde = {}
    if ARQUIVO_BLOCOS.exists():
        onde = {n["link"]: (t["tema"], t["tema_em_portugues"], n["classificacao"]["temas_secundarios"])
                for t in ler_json(ARQUIVO_BLOCOS)["temas"] for lista in t["anos"].values() for n in lista}
    tabela = pd.DataFrame([{
        "id": n["id"], "ano": n["ano"], "data": pd.Timestamp(n["data"]), "titulo": n["titulo"],
        "bloco": onde.get(n["link"], (None,))[0], "bloco_em_portugues": onde.get(n["link"], (None, None))[1],
        "temas_secundarios": onde.get(n["link"], (None, None, []))[2], "brics_no_titulo": n["brics_no_titulo"],
        "mencoes_a_ia": n["mencoes_a_ia"], "texto": "\n".join(n["paragrafos"]), "link": n["link"]}
        for n in notas_selecionadas_do_banco()])
    mostrar_md(f"`NOTAS` tem {plural(len(tabela), 'nota selecionada', 'notas selecionadas')} de {PERIODO}, em inglês, "
               + ("com o bloco temático de cada uma." if onde else "ainda sem bloco temático: a etapa 2 não foi feita."))
    return tabela


def buscar(*termos, notas=None, janela=90):
    """Cada vez que um termo aparece no título ou no corpo, com o contexto. Termos em inglês; palavra inteira; sigla exige
    maiúsculas; nome próprio exige inicial maiúscula. Para o Brasil, usar sempre buscar("Brazil", "Brazilian")."""
    notas = carregar_notas() if notas is None else notas
    def expressao(t):
        if t.isupper():
            return re.escape(t)
        return re.escape(t[0]) + f"(?i:{re.escape(t[1:])})" if t[0].isupper() else f"(?i:{re.escape(t)})"
    rx = re.compile(r"(?<!\w)(?:" + "|".join(expressao(t) for t in sorted(termos, key=len, reverse=True)) + r")(?!\w)")
    linhas = [{"id": n.id, "data": fmt_data(n.data), "bloco": n.bloco, "onde": onde,
               "antes": texto[max(0, m.start() - janela):m.start()].replace("\n", " "), "termo": m.group(0),
               "depois": texto[m.end():m.end() + janela].replace("\n", " ")}
              for n in notas.itertuples() for onde, texto in (("título", n.titulo), ("corpo", n.texto))
              for m in rx.finditer(texto)]
    return pd.DataFrame(linhas, columns=["id", "data", "bloco", "onde", "antes", "termo", "depois"])


def ler_nota(identificador):
    """Mostra uma nota inteira, pelo id do banco, selecionada ou não."""
    n = nota_do_banco(identificador)
    print(f"id {n['id']} · {fmt_data(n['data'])}\n{n['titulo']}\n{n['link']}\n\n" + "\n\n".join(n["paragrafos"]))


def registro():
    """Comandos das etapas 1 e 2, com data e arquivo, e dados da execução."""
    gravados = ([("1", ARQUIVO_NOTAS.name, selecao()["selecao"])] if ARQUIVO_NOTAS.exists() else []) \
        + ([("2", ARQUIVO_BLOCOS.name, ler_json(ARQUIVO_BLOCOS)["blocos"])] if ARQUIVO_BLOCOS.exists() else [])
    linhas = [[_quando(c["gravado_em"]), etapa, f"“{md(c['comando_do_pesquisador'])}”", f"`{nome}`"]
              for c, etapa, nome in sorted(((c, etapa, nome) for etapa, nome, d in gravados for c in (d, *d["mudancas"])),
                                           key=lambda x: x[0]["gravado_em"])]
    b = ler_banco()
    mostrar_md((tabela_md(["Data", "Etapa", "Comando do pesquisador", "Resultado"], linhas) if linhas
                else "*Nenhum comando das etapas 1 e 2 ainda.*")
               + f"\n\n**Banco lido:** `{b['arquivo']}`, {len(b['notas'])} notas, {b['periodo']}, SHA-256 `{b['sha256'][:16]}…`\n\n"
                 f"Executado em {datetime.now():%d/%m/%Y, %Hh%M} · ferramentas.py {VERSAO} · Python {platform.python_version()} · "
                 f"pandas {pd.__version__}")


# ======================================================================================================================
# 10. LINHA DE COMANDO
# ======================================================================================================================
def _linha_de_comando():
    leitor = argparse.ArgumentParser(prog="ferramentas.py", description=__doc__.split("\n")[0])
    comandos = leitor.add_subparsers(dest="comando", required=True)
    comandos.add_parser("situacao")
    provisoria = Path(tempfile.gettempdir()) / "analise_brasil_china" / f"mfa_{GOVERNO.lower().replace(' ', '_')}"
    for nome in ("triagem", "leitura-blocos"):
        comandos.add_parser(nome).add_argument("--temp", type=Path, default=provisoria, help="pasta dos arquivos provisórios")
    comandos.add_parser("ler").add_argument("notas", nargs="+", type=int)
    for nome in ("gravar-selecao", "gravar-blocos"):
        c = comandos.add_parser(nome)
        c.add_argument("arquivo", type=Path)
        c.add_argument("--substituir", action="store_true")
    pedido = leitor.parse_args()
    if pedido.comando == "situacao":
        print("Etapa 1: " + (f"{len(selecao()['notas'])} notas selecionadas" if ARQUIVO_NOTAS.exists() else "aguardando comando"))
        print("Etapa 2: " + (ARQUIVO_BLOCOS.name if ARQUIVO_BLOCOS.exists() else "aguardando comando"))
        print("\n".join(conferir()[1]))
    elif pedido.comando == "triagem":
        triagem(pedido.temp)
    elif pedido.comando == "ler":
        for i, nota in enumerate(pedido.notas):
            print("\n" + "-" * 80 + "\n" if i else "", end="")
            ler_nota(nota)
    elif pedido.comando == "gravar-selecao":
        gravar_selecao(pedido.arquivo, pedido.substituir)
    elif pedido.comando == "leitura-blocos":
        leitura_blocos(pedido.temp)
    else:
        gravar_blocos(pedido.arquivo, pedido.substituir)


if __name__ == "__main__":
    try:
        _linha_de_comando()
    except Problema as problema:
        sys.exit(str(problema))
