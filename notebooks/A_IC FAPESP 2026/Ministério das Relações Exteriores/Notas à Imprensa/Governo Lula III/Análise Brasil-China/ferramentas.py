"""Ferramentas da Análise Brasil-China nas Notas à Imprensa do MRE.

Código de apoio das duas skills e dos notebooks desta pasta. O pesquisador não precisa abri-lo.

O que ele faz: busca, conta, separa o texto para leitura, copia as notas sem mudar nada, confere e mostra.
O que ele NÃO faz: decidir. Quem decide se uma nota entra (etapa 1) e em que bloco ela fica (etapa 2) é o agente, lendo
a nota, e a palavra final é do pesquisador.

Uso pelo agente, de dentro desta pasta, com o Python do ambiente .venv:

    python ferramentas.py situacao                        o que já foi feito, com a conferência de tudo
    python ferramentas.py triagem 2026 [2025 ...]         etapa 1: acha as notas a ler e prepara o arquivo de decisões
    python ferramentas.py ler 2026-239 [...] [--tudo]     mostra uma nota inteira (--tudo: com as traduções)
    python ferramentas.py gravar-selecao ARQUIVO [...]    etapa 1: confere as decisões e grava o resultado
    python ferramentas.py leitura-blocos 2023 2024 ...    etapa 2: separa as notas selecionadas para leitura
    python ferramentas.py gravar-blocos ARQUIVO           etapa 2: confere os blocos e grava o resultado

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
from matplotlib.patches import Patch

# ======================================================================================================================
# 1. CONFIGURAÇÃO: pasta, bancos, termos da busca e critérios (skill_1_seleção.md, seções 1, 3 e 4)
# ======================================================================================================================
VERSAO = "1.0"
AUSENTE = "(não encontrado)"                                   # marcador da extração para campo que a fonte não traz
PASTA = Path(__file__).resolve().parent
PASTA_GOVERNO, PASTA_MRE = PASTA.parent, PASTA.parent.parent
RELATORIOS = PASTA / "Relatórios"

GOVERNOS = {                                                    # bancos da Etapa 01: somente leitura
    "Governo Bolsonaro": {
        "nome": "Bolsonaro", "cor": "#2171B5", "notebook": "Análise_Brasil_China_MRE_Bolsonaro.ipynb",
        "bancos": {2019: "notas_mre_2019.json", 2020: "notas_mre_2020.json",
                   2021: "nota_mre(2021).json", 2022: "nota_mre(2022).json"}},
    "Governo Lula III": {
        "nome": "Lula III", "cor": "#D7301F", "notebook": "Análise_Brasil_China_MRE_Lula_III.ipynb",
        "bancos": {2023: "nota_mre(2023).json", 2024: "nota_mre(2024).json",
                   2025: "nota_mre(2025).json", 2026: "nota_mre(2026).json"}},
}
_nfc = lambda texto: unicodedata.normalize("NFC", texto)
_lugar = tuple(_nfc(p) for p in PASTA.parts[-5:])
if (*_lugar[:3], _lugar[4]) != ("A_IC FAPESP 2026", "Ministério das Relações Exteriores", "Notas à Imprensa",
                                "Análise Brasil-China") or _lugar[3] not in GOVERNOS:
    raise RuntimeError("Este arquivo só funciona em 'A_IC FAPESP 2026/Ministério das Relações Exteriores/"
                       f"Notas à Imprensa/Governo …/Análise Brasil-China' (está em: {PASTA}).")
GOVERNO, COR = GOVERNOS[_lugar[3]]["nome"], GOVERNOS[_lugar[3]]["cor"]
BANCOS, NOTEBOOK_GERAL = GOVERNOS[_lugar[3]]["bancos"], PASTA / GOVERNOS[_lugar[3]]["notebook"]
ANOS = list(BANCOS)

# Busca em dois níveis, na nota inteira e em qualquer língua. O nível 2 existe porque uma declaração do BRICS pode não
# escrever "China" em lugar nenhum, embora o Brasil e a China a assinem juntos.
TERMOS_DIRETOS = {
    "China": r"China|CHINA", "chinês/chinesa": r"(?i:chin[eê]s(?:a|es|as)?|chinese)", "sino-": r"(?i:sino-\w+)",
    "Pequim": r"Pequim|Beijing", "Xangai": r"Xangai|Shanghai", "Wuhan": r"Wuhan", "Xi Jinping": r"Xi Jinping",
    "Wang Yi": r"Wang Yi", "COSBAN": r"(?i:COSBAN)", "CBERS": r"CBERS",
}
TERMOS_RELACIONADOS = {
    "BRICS": r"(?i:BRICS)", "BASIC": r"BASIC", "Amigos da Paz": r"(?i:amigos da paz|friends for peace)",
    "G77": r"G-?77|(?i:grupo dos 77|group of 77)",
    "Novo Banco de Desenvolvimento": r"Novo Banco de Desenvolvimento|New Development Bank|NDB|NBD",
    "Hong Kong": r"Hong Kong", "Macau": r"Maca[uo]", "Taiwan": r"Taiwan|Taip[eé]i?", "Tibete": r"Tibete?",
    "Cantão/Shenzhen": r"Cantão|Guangdong|Shenzhen",
}
_compilar = lambda termos: {nome: re.compile(rf"(?<!\w)(?:{p})(?!\w)") for nome, p in termos.items()}
RX_DIRETOS, RX_RELACIONADOS = _compilar(TERMOS_DIRETOS), _compilar(TERMOS_RELACIONADOS)
RX_IA = re.compile(r"(?<!\w)(?:(?i:intelig[eê]ncia artificial|artificial intelligence)|IA|AI)(?!\w)")

# Critérios da skill 1, seção 3. Toda decisão aponta um deles.
CRITERIOS = {
    "A1": "Diálogo político e diplomático", "A2": "Declarações, atos e acordos",
    "A3": "Comércio, investimento e sanidade", "A4": "Pessoas, cultura, ciência, saúde e história da relação",
    "B1": "Posição conjunta em grupo restrito", "B2": "Iniciativa internacional dos dois",
    "D1": "Lista de países", "D2": "Nome, lugar ou sede", "D3": "Protocolo sem conteúdo sobre a relação",
    "D4": "Dado, agenda ou logística", "D5": "Foro amplo ou fala só do Brasil",
    "D6": "Outro assunto ou outro país",
}
RELACAO = {"A": "bilateral", "B": "em foro"}                    # via A e via B da skill 1

# Nomes de referência da skill 2, seção 3.2: ponto de partida dos blocos e vocabulário dos temas secundários
TEMAS_DE_REFERENCIA = [
    "Declarações Políticas, Visitas de Estado e Diplomacia Institucional", "Comércio Exterior, Agronegócio e Economia",
    "Cooperação Multilateral e Governança Global", "Ciência, Tecnologia, Inovação e Inteligência Artificial",
    "Defesa, Segurança Internacional e Geopolítica", "Transição Energética, Meio Ambiente e Mudança do Clima",
    "Infraestrutura, Investimentos e Finanças", "Educação, Cultura e Intercâmbio Humano",
]

# Leitura pelo agente: nota longa vem por partes (skill 1, seção 4.2)
LIMITE_SELECAO, LIMITE_BLOCOS = 2500, 1200                      # palavras
PARTE_MINIMA_PT = 0.20                                          # abaixo disso, a leitura usa o texto original


class Problema(Exception):
    """Erro previsto: a ferramenta para, explica e não grava nada."""


# --- Nomes dos arquivos ---
def periodo(anos):
    """[2023, 2024, 2025, 2026] -> '2023-2026'; [2023] -> '2023'; [2023, 2025] -> '2023,2025'."""
    anos = sorted(anos)
    if len(anos) > 1 and anos == list(range(anos[0], anos[-1] + 1)):
        return f"{anos[0]}-{anos[-1]}"
    return ",".join(map(str, anos))


arquivo_notas = lambda ano: PASTA / f"notas_brasil_china_mre({ano}).json"
arquivo_notebook = lambda ano: PASTA / f"Seleção_Brasil_China_MRE_({ano}).ipynb"
arquivo_blocos = lambda anos: PASTA / f"blocos_brasil_china_mre({periodo(anos)}).json"
relatorio_selecao = lambda ano, ext: RELATORIOS / f"relatorio_selecao_mre({ano}).{ext}"
relatorio_blocos = lambda anos, ext: RELATORIOS / f"relatorio_blocos_mre({periodo(anos)}).{ext}"


# ======================================================================================================================
# 2. LEITURA DOS BANCOS E DO TEXTO
# ======================================================================================================================
fmt_data = lambda d: f"{d:%d/%m/%Y}"
fmt_int = lambda n: f"{int(n):,}".replace(",", ".")
fmt_pct = lambda x: f"{x:.1f}%".replace(".", ",")
plural = lambda n, um, varios: f"{fmt_int(n)} {um if n == 1 else varios}"


_BANCOS_LIDOS = {}                                              # evita reler o mesmo arquivo; se ele mudar, lê de novo


def ler_banco(ano):
    """Lê o banco de um ano, só para leitura. As notas vêm da mais antiga para a mais recente, com o identificador usado
    na pasta do MRE ('2026-239'), e `registro` guarda cada nota exatamente como está no banco."""
    if ano not in BANCOS:
        raise Problema(f"{ano} não é deste governo. Anos desta pasta: {periodo(ANOS)}.")
    caminho = PASTA_GOVERNO / BANCOS[ano]
    if not caminho.exists():
        raise Problema(f"{caminho.name} não está em '{PASTA_GOVERNO.name}'. O banco é gerado pela skill_extração.md.")
    versao = (caminho.stat().st_mtime_ns, caminho.stat().st_size)
    if _BANCOS_LIDOS.get(ano, (None,))[0] == versao:
        return _BANCOS_LIDOS[ano][1]
    bruto = caminho.read_bytes()
    dados, fim = json.loads(bruto.decode("utf-8")), date(ano, 12, 31)
    do_csv = isinstance(dados, list)                            # 2019 e 2020: lista simples, da mais antiga à mais recente
    registros = dados if do_csv else dados["notas"][::-1]
    if not do_csv:
        coleta = dados["coleta"]
        if coleta["status"] != "concluída" or coleta["notas_extraidas"] != len(registros):
            raise Problema(f"{caminho.name}: a coleta não está concluída ou o número de notas não bate. A seleção não começa.")
        passagem = next(p for p in reversed(coleta["passagens"]) if p["passagem"] == 1)
        fim = min(fim, date.fromisoformat(passagem["fim"][:10]) - timedelta(days=1))
    notas = []
    for i, r in enumerate(registros, 1):
        notas.append({
            "nota": f"{ano}-{i:03d}", "ano": ano, "titulo": r["titulo"], "link": r["link"], "registro": r,
            "paragrafos": [r["corpo"]] if do_csv else r["paragrafos"], "numero": r.get("numero_nota", AUSENTE),
            "data": date.fromisoformat(r["data"]) if do_csv else datetime.strptime(r["data"], "%d/%m/%Y").date()})
    incompleto = fim < date(ano, 12, 31)
    banco = {"ano": ano, "arquivo": caminho.name, "sha256": hashlib.sha256(bruto).hexdigest(), "notas": notas,
             "incompleto": incompleto, "fim": fim,
             "periodo": f"01/01/{ano} a {fmt_data(fim)}" + (" (ano incompleto)" if incompleto else "")}
    _BANCOS_LIDOS[ano] = (versao, banco)
    return banco


# Parte em português: a mesma regra da célula 1.2 dos notebooks de análise do MRE (skill_análise.md, seção 3.2)
MARCAS_DE_LINGUA = {lingua: frozenset(palavras.split()) for lingua, palavras in {
    "português": "é são foi foram não do da dos das em na nas pelo pela pelos pelas ao aos à às um uma com os seu sua "
                 "seus suas também até já há serão isso deste desta destes destas neste nesta nesse nessa desse dessa "
                 "quando muito ainda e",
    "espanhol": "el los las y del en una unos unas al con su sus más también fue fueron es están hasta ya cuando muy "
                "sin serán hay lo",
    "inglês": "the of and to with that is are was were been by from this these those their its our we have has had will "
              "shall would should can may not which who at on an be it or in",
    "francês": "le les des et du une dans pour est sont qui avec par au aux ce cette ces leur leurs nous vous ils elles "
               "été être ont ainsi afin ne pas",
}.items()}
RX_PALAVRA = re.compile(r"[^\W\d_]+(?:[-&][^\W\d_]+)*")
RX_COLADA = re.compile(r"(?<=[a-zà-ÿ0-9)”\"’'%\]])([.!?;:])(?=[A-ZÀ-ÖØ-Þ“\"(][a-zà-ÿ])")
RX_FRASE = re.compile(r"(?<=[.!?;:])\s+(?=[A-ZÀ-ÖØ-Þ“\"(\[\d])")


def trechos_da_nota(nota):
    """Parágrafos da nota. Nas de 2019 e 2020, que vêm sem parágrafos, frases."""
    if nota["ano"] in (2019, 2020):
        return [t for t in RX_FRASE.split(RX_COLADA.sub(r"\1 ", nota["paragrafos"][0])) if t.strip()]
    return [t for p in nota["paragrafos"] for t in p.split("\n") if t.strip()]


def parte_em_portugues(nota):
    """(trechos em português, fatia das palavras da nota que está em português)."""
    trechos, linguas, tamanhos = trechos_da_nota(nota), [], []
    for trecho in trechos:
        palavras = [p.lower() for p in RX_PALAVRA.findall(re.sub(r"(?:https?://|www\.)\S+", " ", trecho))]
        pontos = sorted(((sum(p in marcas for p in palavras), lingua) for lingua, marcas in MARCAS_DE_LINGUA.items()),
                        reverse=True)
        linguas.append(pontos[0][1] if pontos[0][0] >= 2 and pontos[0][0] > 1.5 * pontos[1][0] else None)
        tamanhos.append(len(palavras))
    atual = next((lingua for lingua in linguas if lingua), "português")
    for i, lingua in enumerate(linguas):
        atual = linguas[i] = lingua or atual
    em_pt = [i for i, lingua in enumerate(linguas) if lingua == "português"]
    return [trechos[i] for i in em_pt], sum(tamanhos[i] for i in em_pt) / max(1, sum(tamanhos))


tudo_da_nota = lambda nota: "\n".join([nota["titulo"], *nota["paragrafos"]])


def achar_termos(nota):
    """Termos encontrados no título e no corpo: ({diretos: vezes}, {relacionados: vezes})."""
    texto = tudo_da_nota(nota)
    return tuple({nome: n for nome, rx in grupo.items() if (n := len(rx.findall(texto)))}
                 for grupo in (RX_DIRETOS, RX_RELACIONADOS))


def termos_por_extenso(diretos, relacionados):
    return ", ".join(f"{nome} ({n})" for nome, n in {**diretos, **relacionados}.items())


def texto_para_leitura(nota, limite, so_aberturas=False):
    """Texto que o agente lê: a parte em português, com os termos da busca entre ⟦ ⟧. Nota acima do limite vem por
    partes: abertura, trechos que citam a China, com os vizinhos, primeiros trechos com termos relacionados, títulos
    internos e fim. O que foi omitido é sempre indicado."""
    em_pt, fatia = parte_em_portugues(nota)
    trechos = em_pt if fatia >= PARTE_MINIMA_PT else trechos_da_nota(nota)
    lingua = "parte em português" if fatia >= PARTE_MINIMA_PT else "texto original, quase sem português"
    tamanho = [len(t.split()) for t in trechos]
    total, ultimo = sum(tamanho), len(trechos) - 1
    if total <= limite:
        escolhidos, modo = set(range(len(trechos))), f"leitura integral ({lingua}, {fmt_int(total)} palavras)"
    else:
        com = lambda grupo: [i for i, t in enumerate(trechos) if any(rx.search(t) for rx in grupo.values())]
        internos = [i for i, t in enumerate(trechos) if tamanho[i] <= 14 and not t.rstrip().endswith((".", ";", ":", ","))]
        fila = [*range(min(5, len(trechos))), ultimo]
        if so_aberturas:
            fila += internos + com(RX_DIRETOS)
        else:
            fila += [j for i in com(RX_DIRETOS) for j in (i - 1, i, i + 1) if 0 <= j <= ultimo]
            fila += com(RX_RELACIONADOS)[:5] + internos
        escolhidos, usadas = set(), 0
        for i in fila:
            if i not in escolhidos and usadas + tamanho[i] <= limite:
                escolhidos.add(i)
                usadas += tamanho[i]
        modo = f"leitura por partes ({lingua}: {fmt_int(usadas)} de {fmt_int(total)} palavras; a nota inteira: " \
               f"python ferramentas.py ler {nota['nota']})"
    linhas, anterior = [], -1
    for i in sorted(escolhidos):
        if i > anterior + 1:
            linhas.append(f"[… {plural(i - anterior - 1, 'trecho omitido', 'trechos omitidos')} …]")
        linhas.append(destacar(trechos[i]))
        anterior = i
    if anterior < ultimo:
        linhas.append(f"[… {plural(ultimo - anterior, 'trecho omitido', 'trechos omitidos')} …]")
    return modo, "\n\n".join(linhas)


def destacar(texto):
    """Marca os termos da busca, só para a leitura: China -> ⟦China⟧. Nada disso é gravado."""
    rx = re.compile("|".join(r.pattern for r in (*RX_DIRETOS.values(), *RX_RELACIONADOS.values())))
    return rx.sub(lambda m: f"⟦{m.group(0)}⟧", texto)


# ======================================================================================================================
# 3. ETAPA 1: triagem, decisões do agente e gravação da seleção
# ======================================================================================================================
COLUNAS_SELECAO = ["nota", "numero_nota", "data", "titulo", "situacao", "criterio", "relacao", "tema_central", "motivo",
                   "revisao_necessaria", "ponto_a_revisar", "termos_encontrados", "decidido_por", "link"]
SEM_MENCAO = "Sem menção à China nem a termos relacionados"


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


def anos_feitos():
    """Anos cuja etapa 1 já foi gravada nesta pasta."""
    return [ano for ano in ANOS if arquivo_notas(ano).exists()]


def decisoes_gravadas(pasta=PASTA):
    """Decisões de todas as seleções já gravadas numa pasta Análise Brasil-China: só as notas que foram lidas."""
    return [linha for caminho in sorted((pasta / "Relatórios").glob("relatorio_selecao_mre(*).csv"))
            for linha in ler_csv(caminho) if linha["criterio"]]


def pasta_do_outro_governo():
    nome = next(g for g in GOVERNOS if g != _lugar[3])
    return PASTA_MRE / nome / PASTA.name


def triagem(anos, temp):
    """Etapa 1, começo: percorre todas as notas dos anos pedidos e prepara, para cada ano, o arquivo de leitura e o de
    decisões. Os dois são provisórios e ficam fora da pasta da pesquisa."""
    temp.mkdir(parents=True, exist_ok=True)
    iguais = decisoes_gravadas() + decisoes_gravadas(pasta_do_outro_governo())
    for ano in anos:
        banco = ler_banco(ano)
        achadas = [(n, *achar_termos(n)) for n in banco["notas"]]
        sem = [n for n, d, r in achadas if not d and not r]
        achadas = [a for a in achadas if a[1] or a[2]]
        diretas = sum(bool(d) for _, d, _ in achadas)
        ja = {d["link"]: d for d in decisoes_gravadas() if d["nota"].startswith(f"{ano}-")}
        texto = [f"# Etapa 1, leitura: MRE {ano}, governo {GOVERNO}\n",
                 f"{plural(len(achadas), 'nota', 'notas')} para ler e decidir pelos critérios da skill_1_seleção.md, "
                 "seção 3. Os termos da busca estão entre ⟦ ⟧. Depois delas, a lista de títulos das notas sem nenhum "
                 "termo e as decisões já tomadas em outros anos.\n"]
        decisoes = []
        for n, d, r in achadas:
            modo, corpo = texto_para_leitura(n, LIMITE_SELECAO)
            anterior = ja.get(n["link"], {})
            texto.append(f"---\n\n## {n['nota']} · {fmt_data(n['data'])} · nº {n['numero']}\n\n**{n['titulo']}**\n\n"
                         f"Termos: {termos_por_extenso(d, r)}" + ("" if d else " · **não cita a China pelo nome**")
                         + f"\n\n{modo}\n" + (f"\nDecisão gravada: {anterior['situacao']}, {anterior['criterio']}. "
                                              f"{anterior['motivo']}\n" if anterior else "") + f"\n{corpo}\n")
            decisoes.append(_decisao_em_branco(n, anterior))
        fora_da_busca = [d for link, d in ja.items() if link not in {n["link"] for n, _, _ in achadas}]
        por_link = {n["link"]: n for n in banco["notas"]}
        decisoes += [_decisao_em_branco(por_link[d["link"]], d) for d in fora_da_busca if d["link"] in por_link]
        texto.append(f"---\n\n# Títulos das {fmt_int(len(sem))} notas sem nenhum termo da busca\n\n"
                     "Ler todos. Se um título sugerir a relação Brasil-China, abrir a nota (`python ferramentas.py ler "
                     "AAAA-NNN`) e, se for o caso, acrescentá-la ao arquivo de decisões.\n")
        texto += [f"- {n['nota']} · {fmt_data(n['data'])} · {n['titulo']}" for n in sem]
        outras = [d for d in iguais if not d["nota"].startswith(f"{ano}-")]
        if outras:
            texto.append("\n# Decisões já tomadas em outros anos\n\nCaso igual, decisão igual.\n")
            texto += [f"- {d['nota']} · {d['situacao']} · {d['criterio']} · {d['titulo']}" for d in outras]
        leitura, arquivo = temp / f"leitura_{ano}.md", temp / f"decisoes_{ano}.json"
        gravar_texto(leitura, "\n".join(texto) + "\n")
        gravar_json(arquivo, {"etapa": "1, seleção", "ano": ano, "comando_do_pesquisador": "", "sintese": "",
                              "notas": decisoes})
        print(f"\n{ano}: {plural(len(banco['notas']), 'nota', 'notas')} no banco, {banco['periodo']}\n"
              f"  {diretas:>4} citam a China, chineses, Pequim, Xangai etc.\n"
              f"  {len(achadas) - diretas:>4} só trazem termos relacionados (BRICS, BASIC etc.)\n"
              f"  {len(sem):>4} não trazem nenhum termo: o agente lê os títulos"
              + (f"\n  {len(ja):>4} decisões já gravadas vieram preenchidas" if ja else "")
              + f"\n  Leitura:  {leitura}\n  Decisões: {arquivo}")


def _decisao_em_branco(nota, anterior):
    selecionada = anterior.get("situacao", "")
    return {"nota": nota["nota"], "titulo": nota["titulo"], "decisao": selecionada,
            "criterio": anterior.get("criterio", ""), "tema_central": anterior.get("tema_central", ""),
            "motivo": anterior.get("motivo", ""), "ponto_a_revisar": anterior.get("ponto_a_revisar", ""),
            "decidido_por": anterior.get("decidido_por", "agente")}


def _conferir_decisoes(banco, conteudo):
    """Confere o arquivo de decisões e devolve {nota: decisão}. Com qualquer falta, nada é gravado."""
    ano, erros, decisoes = banco["ano"], [], {}
    existentes = {n["nota"]: n for n in banco["notas"]}
    for d in conteudo["notas"]:
        nota, falta = d.get("nota", ""), []
        if nota not in existentes:
            erros.append(f"{nota or '(sem identificador)'}: não existe no banco de {ano}")
            continue
        if nota in decisoes:
            falta.append("aparece duas vezes")
        if d.get("decisao") not in ("selecionada", "descartada"):
            falta.append("'decisao' deve ser 'selecionada' ou 'descartada'")
        criterio = d.get("criterio", "")
        if criterio not in CRITERIOS:
            falta.append(f"'criterio' deve ser um destes: {', '.join(CRITERIOS)}")
        elif (d.get("decisao") == "selecionada") == criterio.startswith("D"):
            falta.append(f"o critério {criterio} não combina com a decisão '{d.get('decisao')}'")
        if len(d.get("motivo", "").strip()) < 20:
            falta.append("'motivo' vazio ou curto demais")
        if d.get("decisao") == "selecionada" and not d.get("tema_central", "").strip():
            falta.append("falta 'tema_central'")
        if d.get("decidido_por") not in ("agente", "pesquisador"):
            falta.append("'decidido_por' deve ser 'agente' ou 'pesquisador'")
        erros += [f"{nota}: {f}" for f in falta]
        decisoes[nota] = d
    sem_decisao = [n["nota"] for n in banco["notas"] if any(achar_termos(n)) and n["nota"] not in decisoes]
    if sem_decisao:
        erros.append(f"faltam no arquivo notas que mencionam a China ou termos relacionados: {', '.join(sem_decisao)}")
    if len(conteudo.get("comando_do_pesquisador", "").strip()) < 10:
        erros.append("falta o 'comando_do_pesquisador', com as palavras dele")
    if len(conteudo.get("sintese", "").strip()) < 80:
        erros.append("falta a 'sintese' do ano")
    if erros:
        raise Problema(f"{ano}: nada foi gravado. Corrija o arquivo de decisões:\n  - " + "\n  - ".join(erros))
    return decisoes


def gravar_selecao(arquivos, substituir=False):
    """Etapa 1, fim: confere as decisões, grava o JSON das notas selecionadas, o relatório e o notebook do ano, e
    atualiza o notebook geral."""
    prontos = []
    for arquivo in arquivos:                                    # primeiro confere todos; só depois grava
        conteudo = ler_json(arquivo)
        banco = ler_banco(int(conteudo["ano"]))
        if arquivo_notas(banco["ano"]).exists() and not substituir:
            raise Problema(f"A seleção de {banco['ano']} já existe. Para trocá-la, por comando do pesquisador, use "
                           "--substituir. Nada foi gravado.")
        prontos.append((banco, conteudo, _conferir_decisoes(banco, conteudo)))
    for banco, conteudo, decisoes in prontos:
        _gravar_ano(banco, conteudo, decisoes)
    for banco, _, _ in prontos:
        if not arquivo_notebook(banco["ano"]).exists():
            criar_notebook_do_ano(banco["ano"])
        executar_notebook(arquivo_notebook(banco["ano"]))
        print("\n" + resumo_em_texto(banco["ano"]))
    executar_notebook(NOTEBOOK_GERAL)
    print("\n" + "\n".join(conferir()[1]))


def _gravar_ano(banco, conteudo, decisoes):
    ano, linhas, selecionadas = banco["ano"], [], []
    for n in banco["notas"]:
        diretos, relacionados = achar_termos(n)
        termos = termos_por_extenso(diretos, relacionados)
        d = decisoes.get(n["nota"])
        linha = dict.fromkeys(COLUNAS_SELECAO, "")
        linha.update(nota=n["nota"], numero_nota=n["numero"], data=fmt_data(n["data"]), titulo=n["titulo"],
                     link=n["link"], termos_encontrados=termos)
        if d is None:
            linha.update(situacao="descartada", motivo=SEM_MENCAO, revisao_necessaria="Não")
        else:
            entra, revisar = d["decisao"] == "selecionada", d.get("ponto_a_revisar", "").strip()
            linha.update(situacao=d["decisao"], criterio=d["criterio"], motivo=d["motivo"].strip(), ponto_a_revisar=revisar,
                         revisao_necessaria="Sim" if revisar else "Não", decidido_por=d["decidido_por"],
                         relacao=RELACAO[d["criterio"][0]] if entra else "",
                         tema_central=d.get("tema_central", "").strip() if entra else "",
                         termos_encontrados=termos or "nenhum: achada na leitura dos títulos")
            if entra:
                campos = ("criterio", "relacao", "tema_central", "motivo", "revisao_necessaria", "ponto_a_revisar",
                          "termos_encontrados", "decidido_por")
                selecionadas.append({"nota": n["nota"], **n["registro"], "selecao": {c: linha[c] for c in campos}})
        linhas.append(linha)
    lidas = [x for x in linhas if x["criterio"]]
    diretas = sum(bool(achar_termos(n)[0]) for n in banco["notas"])
    estatisticas = {
        "total_de_notas_analisadas": len(linhas), "mencionam_a_china_ou_termos_relacionados": len(lidas),
        "citam_a_china_diretamente": diretas, "so_termos_relacionados": len(lidas) - diretas,
        "selecionadas": len(selecionadas), "selecionadas_bilaterais": sum(x["relacao"] == "bilateral" for x in linhas),
        "selecionadas_em_foro": sum(x["relacao"] == "em foro" for x in linhas),
        "descartadas": len(linhas) - len(selecionadas), "descartadas_citacao_superficial": len(lidas) - len(selecionadas),
        "descartadas_sem_mencao": len(linhas) - len(lidas), "pedem_revisao": sum(bool(x["ponto_a_revisar"]) for x in lidas)}
    origem = {"gravado_em": datetime.now().isoformat(timespec="minutes"),
              "comando_do_pesquisador": conteudo["comando_do_pesquisador"].strip(), "mudancas": []}
    if arquivo_notas(ano).exists():                             # o primeiro comando fica; a troca entra em "mudancas"
        antes, agora = ler_json(arquivo_notas(ano)), origem
        ids_antes, ids_agora = ({n["link"]: n["nota"] for n in lista} for lista in (antes["notas"], selecionadas))
        origem = {c: antes["selecao"][c] for c in origem}
        origem["mudancas"].append({"gravado_em": agora["gravado_em"], "comando_do_pesquisador": agora["comando_do_pesquisador"],
                                   "entraram": [v for k, v in ids_agora.items() if k not in ids_antes],
                                   "sairam": [v for k, v in ids_antes.items() if k not in ids_agora]})
    gravar_json(arquivo_notas(ano), {
        "selecao": {
            "conteudo": f"Notas à Imprensa do MRE de {ano} que tratam da relação Brasil-China (etapa 1)",
            "governo": GOVERNO, "ano": ano, "banco": banco["arquivo"], "sha256_do_banco": banco["sha256"],
            "periodo_do_banco": banco["periodo"], "skill": f"skill_1_seleção.md, versão {VERSAO}", **origem,
            "estatisticas": estatisticas, "sintese": conteudo["sintese"].strip()},
        "notas": selecionadas})
    gravar_csv(relatorio_selecao(ano, "csv"), linhas, COLUNAS_SELECAO)
    gravar_texto(relatorio_selecao(ano, "md"), relatorio_da_selecao(ano))


# ======================================================================================================================
# 4. ETAPA 2: leitura das notas selecionadas e gravação dos blocos temáticos
# ======================================================================================================================
COLUNAS_BLOCOS = ["tema", "nota", "numero_nota", "data", "titulo", "temas_secundarios", "palavras_chave", "motivo",
                  "revisao_necessaria", "ponto_a_revisar", "menciona_ia", "relacao", "decidido_por", "link"]


def selecao(ano):
    """Conteúdo do JSON de notas selecionadas de um ano."""
    if not arquivo_notas(ano).exists():
        raise Problema(f"{ano}: a etapa 1 ainda não foi feita. A etapa 2 usa só notas já selecionadas e não roda a "
                       "etapa 1 por conta própria: é preciso o comando do pesquisador.")
    return ler_json(arquivo_notas(ano))


def notas_do_ano(ano):
    """Notas selecionadas de um ano, no formato comum desta ferramenta (todas as datas e parágrafos iguais)."""
    do_banco = {n["link"]: n for n in ler_banco(ano)["notas"]}
    return [{**do_banco[n["link"]], "nota": n["nota"], "selecao": n["selecao"]} for n in selecao(ano)["notas"]]


def leitura_blocos(anos, temp):
    """Etapa 2, começo: reúne as notas selecionadas dos anos pedidos num arquivo de leitura e prepara o dos blocos."""
    notas = [n for ano in sorted(anos) for n in notas_do_ano(ano)]
    temp.mkdir(parents=True, exist_ok=True)
    texto = [f"# Etapa 2, leitura: MRE {periodo(anos)}, governo {GOVERNO}\n",
             f"{plural(len(notas), 'nota selecionada', 'notas selecionadas')} para agrupar em blocos temáticos, pelas "
             "regras da skill_2_blocos_temáticos.md, seção 3.\n"]
    gravados = {n["link"]: {**n, "tema": t["tema"]} for caminho in blocos_existentes() for t in ler_json(caminho)["temas"]
                for lista in t["anos"].values() for n in lista}
    for n in notas:
        modo, corpo = texto_para_leitura(n, LIMITE_BLOCOS, so_aberturas=True)
        ia = len(RX_IA.findall(tudo_da_nota(n)))
        texto.append(f"---\n\n## {n['nota']} · {fmt_data(n['data'])} · {n['selecao']['relacao']}\n\n**{n['titulo']}**\n\n"
                     f"Tema central na etapa 1: {n['selecao']['tema_central']}. {n['selecao']['motivo']}\n\n"
                     + (f"Cita inteligência artificial: {plural(ia, 'vez', 'vezes')}\n\n" if ia else "") + f"{modo}\n\n{corpo}\n")
    outro = [f"- **{t['tema']}**: {t['descricao']}" for c in blocos_existentes(pasta_do_outro_governo())
             for t in ler_json(c)["temas"]]
    if outro:
        texto.append("---\n\n# Blocos já usados no outro governo\n\nMesmo tema, mesmo nome.\n\n" + "\n".join(outro))
    leitura = temp / f"leitura_blocos_{periodo(anos)}.md"
    arquivo = temp / f"blocos_{periodo(anos)}.json"
    gravar_texto(leitura, "\n".join(texto) + "\n")
    anterior = lambda n: gravados.get(n["link"], {})
    temas = {t["tema"]: t["descricao"] for c in blocos_existentes() for t in ler_json(c)["temas"]}
    gravar_json(arquivo, {
        "etapa": "2, blocos temáticos", "anos": sorted(anos), "comando_do_pesquisador": "", "sintese": "",
        "blocos": [{"tema": t, "descricao": d} for t, d in temas.items()] or [{"tema": "", "descricao": ""}],
        "notas": [{"nota": n["nota"], "titulo": n["titulo"], "tema": anterior(n).get("tema", ""),
                   "temas_secundarios": anterior(n).get("classificacao", {}).get("temas_secundarios", []),
                   "palavras_chave": anterior(n).get("classificacao", {}).get("palavras_chave", []),
                   "motivo": anterior(n).get("classificacao", {}).get("motivo", ""),
                   "ponto_a_revisar": anterior(n).get("classificacao", {}).get("ponto_a_revisar", ""),
                   "decidido_por": anterior(n).get("classificacao", {}).get("decidido_por", "agente")} for n in notas]})
    prontas = sum(n["link"] in gravados for n in notas)
    print(f"{plural(len(notas), 'nota selecionada', 'notas selecionadas')} de {periodo(anos)}\n  Leitura: {leitura}\n"
          f"  Blocos:  {arquivo}" + (f"\n  {prontas} já tinham bloco e vieram preenchidas" if prontas else ""))


def blocos_existentes(pasta=PASTA):
    """JSONs de blocos da pasta, do que cobre mais anos ao que cobre menos."""
    return sorted(pasta.glob("blocos_brasil_china_mre(*).json"), key=lambda c: (-len(ler_json(c)["blocos"]["anos"]), c.name))


def gravar_blocos(arquivo, substituir=False):
    """Etapa 2, fim: confere os blocos, grava o JSON (tema → ano → notas) e o relatório, e atualiza o notebook geral."""
    conteudo = ler_json(arquivo)
    anos = sorted(int(a) for a in conteudo["anos"])
    destino = arquivo_blocos(anos)
    if destino.exists() and not substituir:
        raise Problema(f"{destino.name} já existe. Para trocá-lo, por comando do pesquisador, use --substituir. Nada foi "
                       "gravado.")
    notas = {n["nota"]: n for ano in anos for n in notas_do_ano(ano)}
    temas = {b.get("tema", "").strip(): b.get("descricao", "").strip() for b in conteudo["blocos"]}
    erros, vistas = [], set()
    if len(temas) != len(conteudo["blocos"]):
        erros.append("há dois blocos com o mesmo nome")
    erros += [f"bloco '{t or '(sem nome)'}': falta o nome ou a descrição" for t, d in temas.items() if not t or len(d) < 20]
    for d in conteudo["notas"]:
        nota = d.get("nota", "")
        if nota not in notas:
            erros.append(f"{nota or '(sem identificador)'}: não está entre as notas selecionadas de {periodo(anos)}")
            continue
        if nota in vistas:
            erros.append(f"{nota}: aparece duas vezes")
        vistas.add(nota)
        tema = d.get("tema", "").strip()
        if tema not in temas:
            erros.append(f"{nota}: o tema '{tema}' não está na lista de blocos")
        erros += [f"{nota}: o tema secundário '{t}' repete o bloco da nota ou não é nome de bloco nem de referência (skill 2, 3.2)"
                  for t in d.get("temas_secundarios", []) if t == tema or t not in (*temas, *TEMAS_DE_REFERENCIA)]
        erros += [f"{nota}: a palavra-chave '{p}' não está no texto da nota"
                  for p in d.get("palavras_chave", []) if p.lower() not in tudo_da_nota(notas[nota]).lower()]
        if not 2 <= len(d.get("palavras_chave", [])) <= 5:
            erros.append(f"{nota}: 'palavras_chave' deve ter de 2 a 5 termos tirados da nota")
        if len(d.get("motivo", "").strip()) < 20:
            erros.append(f"{nota}: 'motivo' vazio ou curto demais")
        if d.get("decidido_por") not in ("agente", "pesquisador"):
            erros.append(f"{nota}: 'decidido_por' deve ser 'agente' ou 'pesquisador'")
    if faltam := [n for n in notas if n not in vistas]:
        erros.append(f"notas selecionadas sem bloco: {', '.join(faltam)}")
    usados = Counter(d.get("tema", "").strip() for d in conteudo["notas"])
    erros += [f"bloco '{t}': nenhuma nota" for t in temas if t and not usados[t]]
    if len(conteudo.get("comando_do_pesquisador", "").strip()) < 10:
        erros.append("falta o 'comando_do_pesquisador', com as palavras dele")
    if len(conteudo.get("sintese", "").strip()) < 80:
        erros.append("falta a 'sintese' dos blocos")
    if erros:
        raise Problema("Nada foi gravado. Corrija o arquivo de blocos:\n  - " + "\n  - ".join(erros))

    decisoes = {d["nota"]: d for d in conteudo["notas"]}
    saida, linhas = [], []
    for numero, (tema, quantas) in enumerate(sorted(usados.items(), key=lambda x: (-x[1], x[0])), 1):
        por_ano = {}
        for nota, n in notas.items():
            d = decisoes[nota]
            if d["tema"].strip() != tema:
                continue
            revisar = d.get("ponto_a_revisar", "").strip()
            classificacao = {"temas_secundarios": d.get("temas_secundarios", []), "palavras_chave": d["palavras_chave"],
                             "motivo": d["motivo"].strip(),
                             "revisao_necessaria": "Sim" if revisar else "Não", "ponto_a_revisar": revisar,
                             "menciona_ia": "Sim" if RX_IA.search(tudo_da_nota(n)) else "Não",
                             "decidido_por": d["decidido_por"]}
            por_ano.setdefault(str(n["ano"]), []).append({
                "titulo": n["titulo"], "paragrafos": n["paragrafos"], "data": fmt_data(n["data"]),
                "numero_nota": n["numero"], "nota": nota, "relacao": n["selecao"]["relacao"], "link": n["link"],
                "classificacao": classificacao})
            linhas.append({"tema": tema, "nota": nota, "numero_nota": n["numero"], "data": fmt_data(n["data"]),
                           "titulo": n["titulo"], "relacao": n["selecao"]["relacao"], "link": n["link"], **classificacao,
                           **{c: "; ".join(classificacao[c]) for c in ("temas_secundarios", "palavras_chave")}})
        saida.append({"numero": numero, "tema": tema, "descricao": temas[tema], "total_de_notas": quantas,
                      "porcentagem": round(100 * quantas / len(notas), 1), "anos": por_ano})
    origem = {"gravado_em": datetime.now().isoformat(timespec="minutes"),
              "comando_do_pesquisador": conteudo["comando_do_pesquisador"].strip(), "mudancas": []}
    if destino.exists():                                        # o primeiro comando fica; a troca entra em "mudancas"
        antes, agora = ler_json(destino), origem
        tema_antes = {n["link"]: t["tema"] for t in antes["temas"] for lista in t["anos"].values() for n in lista}
        origem = {c: antes["blocos"][c] for c in origem}
        origem["mudancas"].append({
            "gravado_em": agora["gravado_em"], "comando_do_pesquisador": agora["comando_do_pesquisador"],
            "notas_que_mudaram_de_bloco": [
                f"{x['nota']}: {tema_antes.get(x['link'], 'não estava')} → {x['tema']}"
                for x in linhas if tema_antes.get(x["link"]) != x["tema"]]})
    gravar_json(destino, {
        "blocos": {
            "conteudo": f"Notas selecionadas do MRE, {periodo(anos)}, organizadas em blocos temáticos (etapa 2): "
                        "tema → ano → título, parágrafos, data e número da nota",
            "governo": GOVERNO, "anos": anos, "total_de_notas": len(notas), "total_de_blocos": len(saida),
            "origem": {str(a): {"arquivo": arquivo_notas(a).name, "sha256": sha_de(arquivo_notas(a))} for a in anos},
            "skill": f"skill_2_blocos_temáticos.md, versão {VERSAO}", **origem, "sintese": conteudo["sintese"].strip()},
        "temas": saida})
    gravar_csv(relatorio_blocos(anos, "csv"), linhas, COLUNAS_BLOCOS)
    gravar_texto(relatorio_blocos(anos, "md"), relatorio_dos_blocos(destino))
    executar_notebook(NOTEBOOK_GERAL)
    for t in saida:
        print(f"{t['total_de_notas']:>4}  {fmt_pct(t['porcentagem']):>6}  {t['tema']}")
    avisos = [f"{t['tema']}: só {plural(t['total_de_notas'], 'nota', 'notas')}" for t in saida if t["total_de_notas"] < 3] \
        + [f"{t['tema']}: mais da metade das notas" for t in saida if t["porcentagem"] > 50] \
        + ([] if 4 <= len(saida) <= 8 else [f"{len(saida)} blocos, fora da faixa de 4 a 8"])
    if avisos:
        print("\nRever antes de entregar (skill 2, seção 3.4): " + "; ".join(avisos))
    print("\n" + "\n".join(conferir()[1]))


# ======================================================================================================================
# 5. CONFERÊNCIA: os arquivos gravados contra os bancos
# ======================================================================================================================
sha_de = lambda caminho: hashlib.sha256(caminho.read_bytes()).hexdigest()


def conferir(so_do_ano=None):
    """Refaz as contas e compara cada texto gravado com o banco. Devolve (tudo certo?, linhas do resultado). Com um ano,
    confere só a seleção dele."""
    problemas, feitos = [], anos_feitos()
    for ano in [so_do_ano] if so_do_ano else feitos:
        banco, gravado = ler_banco(ano), selecao(ano)
        originais, e = {n["nota"]: n["registro"] for n in banco["notas"]}, gravado["selecao"]["estatisticas"]
        if gravado["selecao"]["sha256_do_banco"] != banco["sha256"]:
            problemas.append(f"{ano}: o banco mudou depois da seleção ({banco['arquivo']} tem agora "
                             f"{fmt_int(len(banco['notas']))} notas). Refazer a triagem: o que já foi decidido vem preenchido")
            originais = {}
        for n in gravado["notas"]:
            copia = {k: v for k, v in n.items() if k not in ("nota", "selecao")}
            if originais and copia != originais.get(n["nota"]):
                problemas.append(f"{n['nota']}: o texto gravado não é igual ao do banco")
        if not (e["total_de_notas_analisadas"] == e["selecionadas"] + e["descartadas"]
                and e["mencionam_a_china_ou_termos_relacionados"] == e["selecionadas"] + e["descartadas_citacao_superficial"]
                and e["descartadas"] == e["descartadas_citacao_superficial"] + e["descartadas_sem_mencao"]
                and e["selecionadas"] == len(gravado["notas"]) == e["selecionadas_bilaterais"] + e["selecionadas_em_foro"]):
            problemas.append(f"{ano}: os totais da seleção não fecham")
        tabela = relatorio_selecao(ano, "csv")
        if not tabela.exists() or not relatorio_selecao(ano, "md").exists():
            problemas.append(f"{ano}: falta um relatório da seleção em Relatórios/")
        elif {x["nota"] for x in ler_csv(tabela) if x["situacao"] == "selecionada"} != {n["nota"] for n in gravado["notas"]}:
            problemas.append(f"{ano}: o relatório e o JSON não têm as mesmas notas selecionadas")
    for caminho in [] if so_do_ano else blocos_existentes():
        d = ler_json(caminho)
        for ano, origem in d["blocos"]["origem"].items():
            if not arquivo_notas(int(ano)).exists() or sha_de(arquivo_notas(int(ano))) != origem["sha256"]:
                problemas.append(f"{caminho.name}: a seleção de {ano} mudou depois dos blocos. Refazer a etapa 2, por comando")
        dentro = [n for t in d["temas"] for lista in t["anos"].values() for n in lista]
        textos = {n["link"]: (n["titulo"], n["paragrafos"], n["numero"]) for a in d["blocos"]["anos"] if a in feitos
                  for n in ler_banco(a)["notas"]}
        if len({n["link"] for n in dentro}) != len(dentro) or len(dentro) != d["blocos"]["total_de_notas"]:
            problemas.append(f"{caminho.name}: há nota repetida ou faltando")
        problemas += [f"{caminho.name}: {n['nota']} não é igual ao banco" for n in dentro
                      if textos.get(n["link"]) not in (None, (n["titulo"], n["paragrafos"], n["numero_nota"]))]
    outra = pasta_do_outro_governo() / Path(__file__).name
    if outra.exists() and outra.read_bytes() != Path(__file__).read_bytes():
        problemas.append("ferramentas.py está diferente nas pastas dos dois governos. As duas cópias têm de ser iguais")
    if problemas:
        return False, ["Conferência: há o que resolver"] + [f"  - {p}" for p in problemas]
    return True, ["Conferência: tudo certo" + ("" if feitos else " (nada gravado ainda)")]


# ======================================================================================================================
# 6. RELATÓRIOS: os mesmos textos aparecem nos relatórios e nos notebooks
# ======================================================================================================================
def md(texto):
    """Texto das notas dentro do Markdown: os sinais de formatação aparecem como estão."""
    return re.sub(r"([\\|*_\[\]<>`$#~])", r"\\\1", str(texto).replace("\n", " ")).strip()


def tabela_md(colunas, linhas):
    return "\n".join(["| " + " | ".join(colunas) + " |", "|" + "---|" * len(colunas)]
                     + ["| " + " | ".join(str(c) for c in linha) + " |" for linha in linhas])


elo = lambda titulo, link: f"[{md(titulo)}]({link})"


def md_resumo(ano, nivel=3):
    """O quadro pedido pelo pesquisador, com os números do ano."""
    s = selecao(ano)["selecao"]
    e = s["estatisticas"]
    return "\n".join([
        f"{'#' * nivel} 📊 Resumo das Estatísticas Gerais · MRE {ano}\n",
        f"- **Total de Notas Analisadas no Dataset:** {fmt_int(e['total_de_notas_analisadas'])}",
        f"- **Total de Notas que Mencionam a China / Termos Relacionados:** "
        f"{fmt_int(e['mencionam_a_china_ou_termos_relacionados'])}",
        f"- **Total de Notas SELECIONADAS (Relevantes para a Pesquisa):** {fmt_int(e['selecionadas'])}",
        f"- **Total de Notas DESCARTADAS:** {fmt_int(e['descartadas'])}",
        f"  - **Descartadas por Citação Superficial/Protocolar/Irrelevante sobre a China:** "
        f"{fmt_int(e['descartadas_citacao_superficial'])}",
        f"  - **Descartadas por Ausência Total de Menção à China:** {fmt_int(e['descartadas_sem_mencao'])}\n",
        f"Das selecionadas, {plural(e['selecionadas_bilaterais'], 'trata', 'tratam')} da relação bilateral e "
        f"{plural(e['selecionadas_em_foro'], 'traz', 'trazem')} atuação conjunta dos dois países em foro internacional. "
        + (f"{plural(e['pedem_revisao'], 'decisão pede', 'decisões pedem')} a revisão do pesquisador. "
           if e["pedem_revisao"] else "Nenhuma decisão pede a revisão do pesquisador. ") +
        f"Período do banco: {s['periodo_do_banco']}."])


def resumo_em_texto(ano):
    return re.sub(r"[*#]", "", md_resumo(ano)).strip()


def md_sintese(ano):
    return f"**Síntese do agente.** {selecao(ano)['selecao']['sintese']}"


def md_selecionadas(ano, completo=True):
    linhas = []
    for n in sorted(selecao(ano)["notas"], key=lambda n: n["nota"]):
        s = n["selecao"]
        linha = [n["nota"], _numero(n.get("numero_nota", AUSENTE)), _data_br(n["data"]), elo(n["titulo"], n["link"]),
                 md(s["tema_central"]), s["relacao"]]
        linhas.append(linha + ([f"{s['criterio']}. {md(s['motivo'])}", s["revisao_necessaria"]] if completo else []))
    colunas = ["Nota", "Nº", "Data", "Título", "Tema central", "Relação"]
    return tabela_md(colunas + (["Por que foi selecionada", "Revisão"] if completo else []), linhas) if linhas \
        else "Nenhuma nota selecionada."


_numero = lambda n: "—" if n == AUSENTE else n
_data_br = lambda t: fmt_data(date.fromisoformat(t)) if re.fullmatch(r"\d{4}-\d\d-\d\d", t) else t


def md_revisao(ano):
    linhas = [[x["nota"], x["data"], elo(x["titulo"], x["link"]), x["situacao"], md(x["ponto_a_revisar"])]
              for x in ler_csv(relatorio_selecao(ano, "csv")) if x["revisao_necessaria"] == "Sim"]
    return tabela_md(["Nota", "Data", "Título", "Decisão do agente", "O que decidir"], linhas) if linhas \
        else "Nenhuma decisão ficou em dúvida."


def md_descartadas(ano):
    lidas = [x for x in ler_csv(relatorio_selecao(ano, "csv")) if x["situacao"] == "descartada" and x["criterio"]]
    if not lidas:
        return "Nenhuma nota que menciona a China foi descartada."
    por_motivo = Counter(x["criterio"] for x in lidas)
    contagem = " · ".join(f"{c} {CRITERIOS[c]}: {n}" for c, n in sorted(por_motivo.items()))
    return f"{contagem}\n\n" + tabela_md(["Nota", "Data", "Título", "Por que saiu", "Termos encontrados"], [
        [x["nota"], x["data"], elo(x["titulo"], x["link"]), f"{x['criterio']}. {md(x['motivo'])}", md(x["termos_encontrados"])]
        for x in lidas])


def relatorio_da_selecao(ano):
    s = selecao(ano)["selecao"]
    partes = [
        f"# Seleção das notas da relação Brasil-China: MRE, {ano}\n",
        "Iniciação Científica *As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência "
        "Artificial* (FAPESP, Processo nº 2026/04597-1) · Etapa 1 da Análise Brasil-China\n",
        f"Governo {GOVERNO} · {_gravacao(s)} · {s['skill']}  \n"
        f"Comando do pesquisador: “{md(s['comando_do_pesquisador'])}”\n",
        md_resumo(ano, 2) + "\n", md_sintese(ano) + "\n",
        "## Notas selecionadas\n", md_selecionadas(ano) + "\n",
        "## Para a decisão do pesquisador\n", md_revisao(ano) + "\n",
        "## Notas que mencionam a China e foram descartadas\n", md_descartadas(ano) + "\n",
        "## Como foi feito\n",
        f"1. **Busca** em todas as {plural(s['estatisticas']['total_de_notas_analisadas'], 'nota', 'notas')} do banco, "
        f"título e corpo inteiro, em qualquer língua. Termos diretos: {', '.join(TERMOS_DIRETOS)}. Termos relacionados: "
        f"{', '.join(TERMOS_RELACIONADOS)}.\n"
        "2. **Leitura dos títulos** das notas sem nenhum termo, para achar o que a busca não pega.\n"
        "3. **Leitura das notas** que mencionam a China ou um termo relacionado, uma a uma, com decisão pelos critérios "
        "da `skill_1_seleção.md`. Nota com mais de 2.500 palavras foi lida por partes: abertura, títulos internos, "
        "trechos sobre a China e fim.\n"
        "4. **Cópia** das selecionadas para o JSON, sem mudar nada, e conferência com o banco.\n",
        f"Banco: `{s['banco']}`, {s['periodo_do_banco']}, SHA-256 `{s['sha256_do_banco']}`. A decisão de cada uma das notas "
        f"do ano está em `{relatorio_selecao(ano, 'csv').name}`."]
    if s["mudancas"]:
        partes += ["\n## Mudanças desde a primeira versão\n", tabela_md(
            ["Data", "Comando do pesquisador", "Entraram", "Saíram"],
            [[_quando(m["gravado_em"]), f"“{md(m['comando_do_pesquisador'])}”", ", ".join(m["entraram"]) or "—",
              ", ".join(m["sairam"]) or "—"] for m in s["mudancas"]])]
    return "\n".join(partes) + "\n"


_quando = lambda iso: f"{datetime.fromisoformat(iso):%d/%m/%Y, %Hh%M}"
_gravacao = lambda d: f"gravado em {_quando(d['gravado_em'])}" + (
    f", alterado em {_quando(d['mudancas'][-1]['gravado_em'])}" if d["mudancas"] else "")


def md_quadro_de_blocos(caminho):
    """Bloco temático | Descrição | Quantidade | % do total, do maior para o menor."""
    return tabela_md(["Bloco Temático", "Descrição / Eixo Central", "Qtd. Notas", "% do Total"], [
        [f"**{md(t['tema'])}**", md(t["descricao"]), f"**{t['total_de_notas']}**", fmt_pct(t["porcentagem"])]
        for t in ler_json(caminho)["temas"]])


def md_outros_temas(caminho):
    """O que o quadro não mostra: os temas secundários e as notas que citam a inteligência artificial."""
    notas = [(t["tema"], n["classificacao"]) for t in ler_json(caminho)["temas"] for lista in t["anos"].values() for n in lista]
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
            linha = [ano, n["nota"], _numero(n["numero_nota"]), n["data"], elo(n["titulo"], n["link"])]
            linhas.append(linha + ([md("; ".join(c["temas_secundarios"])) or "—", md(", ".join(c["palavras_chave"])),
                                    md(c["motivo"]), c["revisao_necessaria"]] if completo else []))
    colunas = ["Ano", "Nota", "Nº", "Data", "Título"] + (
        ["Temas secundários", "Palavras-chave", "Por que está neste bloco", "Revisão"] if completo else [])
    return f"{md(t['descricao'])}\n\n" + tabela_md(colunas, linhas)


def relatorio_dos_blocos(caminho):
    d = ler_json(caminho)
    b = d["blocos"]
    duvidas = [[n["nota"], md(t["tema"]), elo(n["titulo"], n["link"]), md(n["classificacao"]["ponto_a_revisar"])]
               for t in d["temas"] for lista in t["anos"].values() for n in lista if n["classificacao"]["ponto_a_revisar"]]
    partes = [
        f"# Blocos temáticos das notas da relação Brasil-China: MRE, {periodo(b['anos'])}\n",
        "Iniciação Científica *As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência "
        "Artificial* (FAPESP, Processo nº 2026/04597-1) · Etapa 2 da Análise Brasil-China\n",
        f"Governo {GOVERNO} · {_gravacao(b)} · {b['skill']}  \n"
        f"Comando do pesquisador: “{md(b['comando_do_pesquisador'])}”\n",
        f"## Quadro dos blocos\n\n{plural(b['total_de_notas'], 'nota', 'notas')} em "
        f"{plural(b['total_de_blocos'], 'bloco', 'blocos')}. Cada nota está em um bloco só.\n", md_quadro_de_blocos(caminho),
        "\nAs porcentagens são arredondadas e podem não somar exatamente 100%.\n", md_outros_temas(caminho) + "\n",
        f"**Síntese do agente.** {b['sintese']}\n", "## Para a decisão do pesquisador\n",
        (tabela_md(["Nota", "Bloco", "Título", "O que decidir"], duvidas) if duvidas else "Nenhuma nota ficou em dúvida.") + "\n",
        "## Notas de cada bloco\n"]
    for t in d["temas"]:
        partes.append(f"### {t['numero']}. {md(t['tema'])} ({plural(t['total_de_notas'], 'nota', 'notas')})\n\n{md_bloco(t)}\n")
    partes.append("## Como foi feito\n\nO agente leu as notas selecionadas na etapa 1, definiu os blocos e pôs cada nota no "
                  "bloco do seu assunto principal, pelas regras da `skill_2_blocos_temáticos.md`. Os outros assuntos estão "
                  "em \"temas secundários\". Arquivos de origem: "
                  + ", ".join(f"`{o['arquivo']}`" for o in b["origem"].values()) + ".")
    if b["mudancas"]:
        partes += ["\n## Mudanças desde a primeira versão\n", tabela_md(
            ["Data", "Comando do pesquisador", "Notas que mudaram de bloco"],
            [[_quando(m["gravado_em"]), f"“{md(m['comando_do_pesquisador'])}”",
              "<br>".join(map(md, m["notas_que_mudaram_de_bloco"])) or "—"] for m in b["mudancas"]])]
    return "\n".join(partes) + "\n"


# ======================================================================================================================
# 7. NOTEBOOKS: criação do notebook do ano e execução
# ======================================================================================================================
_texto = lambda conteudo: {"cell_type": "markdown", "metadata": {}, "source": textwrap.dedent(conteudo).strip()}
_codigo = lambda conteudo: {"cell_type": "code", "metadata": {}, "source": textwrap.dedent(conteudo).strip(),
                            "execution_count": None, "outputs": []}
IMPORTAR = "import sys\nsys.dont_write_bytecode = True      # não cria a pasta __pycache__\nfrom ferramentas import *"


def criar_notebook_do_ano(ano):
    """Notebook de visualização da seleção de um ano. Ele lê os arquivos gravados: se a seleção mudar, basta executá-lo."""
    primeira = selecao(ano)["notas"]
    exemplo = primeira[0]["nota"] if primeira else f"{ano}-001"
    celulas = [
        _texto(f"""
            # Relação Brasil-China nas notas do MRE: {ano}

            Iniciação Científica *"As Relações Brasil-China e a Política de Governança Brasileira sobre Inteligência Artificial"* · FAPESP, Processo nº 2026/04597-1{"  "}
            Governo {GOVERNO} · Etapa 1 da Análise Brasil-China, conforme a [`skill_1_seleção.md`](skill_1_seleção.md)

            Este notebook mostra o resultado da seleção feita nas Notas à Imprensa do MRE de {ano}: quantas foram analisadas, quais tratam da relação entre Brasil e China e por que as outras saíram. Ele lê os arquivos já gravados e não muda nada neles. As notas de todos os anos e os blocos temáticos estão no notebook geral, [`{NOTEBOOK_GERAL.name}`]({NOTEBOOK_GERAL.name})."""),
        _codigo(f"{IMPORTAR}\n\nANO = {ano}\nabrir_ano(ANO)"),
        _texto("## 1. Resumo"), _codigo("resumo_do_ano(ANO)"),
        _texto("## 2. Quando as notas foram publicadas\n\nCada círculo é uma nota selecionada, no mês em que saiu. A altura "
               "da pilha é o total do mês. Círculo cheio: relação bilateral. Círculo vazado: atuação conjunta dos dois "
               "países em foro internacional, como o BRICS."),
        _codigo("figura_no_tempo([ANO])"),
        _texto("## 3. Notas selecionadas\n\nO código em *Por que foi selecionada* é o critério da skill 1, seção 3."),
        _codigo("notas_selecionadas(ANO)"),
        _texto("## 4. Para a decisão do pesquisador\n\nCasos em que o agente decidiu com dúvida. Para mudar uma decisão, "
               "basta dizer ao agente qual nota entra ou sai."),
        _codigo("notas_para_revisao(ANO)"),
        _texto("## 5. Notas que mencionam a China e foram descartadas"), _codigo("notas_descartadas(ANO)"),
        _texto("## 6. Ler uma nota\n\nTroque o identificador para ler outra nota, selecionada ou não. Com `tudo=True`, "
               "aparecem também as traduções."),
        _codigo(f'ler_nota("{exemplo}")'),
        _texto(f"## 7. Análises por comando do pesquisador\n\nNenhuma ainda. Cada análise pedida só para {ano} entra aqui, em "
               "uma seção própria (7.1, 7.2…), pelas regras da [`skill_análise.md`](../../skill_análise.md).")]
    for i, c in enumerate(celulas):
        c["id"] = f"ano-{i:02d}"
    gravar_json(arquivo_notebook(ano), {"cells": celulas, "metadata": {
        "kernelspec": {"display_name": ".venv", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": platform.python_version()}}, "nbformat": 4, "nbformat_minor": 5})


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
# 8. VISUALIZAÇÃO: funções chamadas pelas células dos notebooks
# ======================================================================================================================
TINTA, TINTA_2, CINZA, CINZA_LINHA, GRADE = "#1A1A1A", "#555555", "#C8C8C8", "#BDBDBD", "#E6E6E6"
COR_GOVERNO = {g["nome"]: g["cor"] for g in GOVERNOS.values()}  # azul Bolsonaro, vermelho Lula III
COR_PAIS = {"Brasil": "#2E9E4F", "Estados Unidos": "#1F3F8F", "China": "#B2182B", "União Europeia": "#EDB120"}
CORES_DE_CATEGORIAS = ["#E69F00", "#009E73", "#6E2C8F", "#56B4E9", "#8C510A"]
LARGURA_FIG = 25 / 2.54                                         # 25 cm
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.labelsize": 10, "axes.labelcolor": TINTA_2,
    "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "xtick.color": TINTA_2, "ytick.color": TINTA_2,
    "axes.edgecolor": CINZA_LINHA, "axes.linewidth": 0.8, "figure.dpi": 110, "savefig.dpi": 300,
    "figure.facecolor": "white", "axes.facecolor": "white"})
EXEMPLO_1 = "“Execute a skill 1 nas notas do MRE de {}.”"
EXEMPLO_2 = "“Execute a skill 2 com as notas selecionadas de {}.”"


def mostrar_md(texto):
    """Mostra o texto formatado. Na tela, o hífen do identificador (2026-239) não quebra a linha da tabela."""
    from IPython.display import Markdown, display
    display(Markdown(re.sub(r"(?<=\| )(\d{4})-(\d{3})(?= \|)", "\\1\u2011\\2", texto)))


def _aguardando(etapa, anos):
    exemplo = (EXEMPLO_1 if etapa == 1 else EXEMPLO_2).format(periodo(anos).replace("-", " a ").replace(",", " e "))
    mostrar_md(f"*Aguardando o comando do pesquisador para a etapa {etapa}. Exemplo: {exemplo}*")


def situacao():
    """Quadro do que já foi feito e conferência dos arquivos gravados."""
    linhas = []
    for ano in ANOS:
        if ano in anos_feitos():
            s = selecao(ano)["selecao"]
            e = s["estatisticas"]
            linhas.append([f"1. Seleção de {ano}", f"**{e['selecionadas']}** de {fmt_int(e['total_de_notas_analisadas'])} notas · "
                           f"{_gravacao(s)}", f"`{arquivo_notas(ano).name}`"])
        else:
            linhas.append([f"1. Seleção de {ano}", "*Aguardando comando*", "—"])
    for caminho in blocos_existentes():
        b = ler_json(caminho)["blocos"]
        linhas.append([f"2. Blocos temáticos de {periodo(b['anos'])}", f"**{b['total_de_blocos']}** blocos, "
                       f"{b['total_de_notas']} notas · {_gravacao(b)}", f"`{caminho.name}`"])
    if not blocos_existentes():
        linhas.append(["2. Blocos temáticos", "*Aguardando comando*", "—"])
    certo, resultado = conferir()
    mostrar_md(f"**MRE, governo {GOVERNO}**\n\n" + tabela_md(["Etapa", "Situação", "Arquivo"], linhas)
               + "\n\n" + ("" if certo else "⚠️ ") + "\n".join(resultado))


def abrir_ano(ano):
    s = selecao(ano)["selecao"]
    certo, resultado = conferir(ano)
    mostrar_md(f"Resultado {_gravacao(s)}. Banco: `{s['banco']}`, {s['periodo_do_banco']}.  \n"
               f"Comando do pesquisador: “{md(s['comando_do_pesquisador'])}”\n\n" + ("" if certo else "⚠️ ")
               + "\n".join(resultado))


def resumo_do_ano(ano):
    if ano not in anos_feitos():
        return _aguardando(1, [ano])
    mostrar_md(md_resumo(ano) + "\n\n" + md_sintese(ano))


def notas_selecionadas(ano, completo=True):
    mostrar_md(md_selecionadas(ano, completo)) if ano in anos_feitos() else _aguardando(1, [ano])


def notas_para_revisao(ano):
    mostrar_md(md_revisao(ano)) if ano in anos_feitos() else _aguardando(1, [ano])


def notas_descartadas(ano):
    mostrar_md(md_descartadas(ano)) if ano in anos_feitos() else _aguardando(1, [ano])


def mostrar_ano(ano):
    """Notebook geral: resumo, síntese e lista das notas selecionadas de um ano."""
    if ano not in anos_feitos():
        return _aguardando(1, [ano])
    mostrar_md(f"{md_resumo(ano)}\n\n{md_sintese(ano)}\n\n{md_selecionadas(ano, completo=False)}\n\nMotivo de cada decisão, "
               f"dúvidas e descartes: [`{arquivo_notebook(ano).name}`]({arquivo_notebook(ano).name.replace(' ', '%20')})")


def resumo_geral():
    """Os números do Resumo das Estatísticas Gerais, ano a ano, com o total dos anos já feitos."""
    feitos = anos_feitos()
    if not feitos:
        return _aguardando(1, ANOS)
    dados = {a: selecao(a)["selecao"]["estatisticas"] for a in feitos}
    medidas = [("Notas analisadas", "total_de_notas_analisadas"),
               ("Mencionam a China ou termos relacionados", "mencionam_a_china_ou_termos_relacionados"),
               ("**SELECIONADAS**", "selecionadas"), ("   relação bilateral", "selecionadas_bilaterais"),
               ("   atuação conjunta em foro", "selecionadas_em_foro"), ("**DESCARTADAS**", "descartadas"),
               ("   citação superficial, protocolar ou irrelevante", "descartadas_citacao_superficial"),
               ("   sem menção à China", "descartadas_sem_mencao"), ("Pedem a revisão do pesquisador", "pedem_revisao")]
    linhas = []
    for nome, chave in medidas:
        valores = [fmt_int(dados[a][chave]) if a in dados else "—" for a in ANOS]
        soma = fmt_int(sum(d[chave] for d in dados.values()))
        negrito = (lambda v: f"**{v}**") if nome.startswith("**") else (lambda v: v)
        linhas.append([nome.replace("   ", "&nbsp;&nbsp;&nbsp;&nbsp;"), *map(negrito, valores), negrito(soma)])
    linhas.append(["% selecionada das notas do ano", *(
        fmt_pct(100 * dados[a]["selecionadas"] / dados[a]["total_de_notas_analisadas"]) if a in dados else "—" for a in ANOS),
        fmt_pct(100 * sum(d["selecionadas"] for d in dados.values())
                / sum(d["total_de_notas_analisadas"] for d in dados.values()))])
    texto = "### 📊 Resumo das Estatísticas Gerais · " + (f"MRE {periodo(feitos)}") + "\n\n" \
        + tabela_md(["", *(_rotulo(a) for a in ANOS), "Total"], linhas)
    faltam = [a for a in ANOS if a not in feitos]
    incompletos = [f"{a}, até {fmt_data(ler_banco(a)['fim'])}" for a in feitos if ler_banco(a)["incompleto"]]
    texto += (f"\n\n\\* Ano incompleto no banco: {'; '.join(incompletos)}." if incompletos else "") \
        + (f"\n\nAguardando a etapa 1: {', '.join(map(str, faltam))}. O total soma só os anos feitos." if faltam else "")
    mostrar_md(texto)


_rotulo = lambda ano: f"{ano}*" if ler_banco(ano)["incompleto"] else str(ano)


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


def figura_selecao(gravar=None):
    """Barras: das notas que mencionam a China ou termos relacionados, quantas foram selecionadas em cada ano."""
    feitos = anos_feitos()
    if not feitos:
        return _aguardando(1, ANOS)
    dados = {a: selecao(a)["selecao"]["estatisticas"] for a in feitos}
    maximo = max(d["mencionam_a_china_ou_termos_relacionados"] for d in dados.values())
    fig, ax = plt.subplots(figsize=(LARGURA_FIG, 0.46 * len(ANOS) + 1.75))
    for y, ano in enumerate(ANOS):
        if ano not in dados:
            ax.text(maximo * 0.006, y, "aguardando a etapa 1", va="center", fontsize=9.5, style="italic", color=TINTA_2)
            continue
        esquerda = 0
        for valor, cor, tinta in ((dados[ano]["selecionadas"], COR, "white"),
                                  (dados[ano]["descartadas_citacao_superficial"], CINZA, TINTA)):
            ax.barh(y, valor, left=esquerda, height=0.5, color=cor, edgecolor="white", linewidth=1.5)
            if valor >= 0.03 * maximo:
                ax.text(esquerda + valor / 2, y, str(valor), ha="center", va="center", color=tinta, fontsize=10)
            esquerda += valor
    ax.set_yticks(range(len(ANOS)), [_rotulo(a) for a in ANOS])
    ax.set_ylim(len(ANOS) - 0.5, -0.5)
    ax.set_xlim(0, maximo * 1.02)
    ax.xaxis.get_major_locator().set_params(integer=True)
    ax.set_xlabel("Notas que mencionam a China ou termos relacionados")
    estilo_eixos(ax)
    finalizar(fig, "Das notas que mencionam a China, quantas tratam da relação com o Brasil",
              f"Notas à Imprensa do MRE, governo {GOVERNO}, {periodo(ANOS)}. Número de notas por ano."
              + (" * Ano incompleto." if any(ler_banco(a)["incompleto"] for a in ANOS) else ""),
              [Patch(color=COR, label="Selecionadas"), Patch(color=CINZA, label="Descartadas: citação superficial, "
                                                                                "protocolar ou irrelevante")], gravar)


def figura_no_tempo(anos=None, gravar=None):
    """Um círculo por nota selecionada, no mês de publicação. Cheio: relação bilateral. Vazado: atuação conjunta em foro."""
    anos = sorted(anos or ANOS)
    feitos = [a for a in anos if a in anos_feitos()]
    if not feitos:
        return _aguardando(1, anos)
    posicao = lambda ano, mes: 12 * anos.index(ano) + mes - 1
    pilhas, maximo = Counter(), 1
    fig, ax = plt.subplots(figsize=(LARGURA_FIG, 3))
    for ano in feitos:
        notas = [(datetime.strptime(_data_br(n["data"]), "%d/%m/%Y"), n["selecao"]["relacao"]) for n in selecao(ano)["notas"]]
        for quando, relacao in sorted(notas, key=lambda x: (x[0].month, x[1] != "bilateral")):
            x = posicao(ano, quando.month)
            pilhas[x] += 1
            ax.scatter(x, pilhas[x], s=100, facecolor=COR if relacao == "bilateral" else "white", edgecolor=COR,
                       linewidth=1.7, zorder=3)
            maximo = max(maximo, pilhas[x])
        fim = ler_banco(ano)["fim"]
        if fim < date(ano, 12, 31):                             # meses sem dados ou cobertos só em parte
            _faixa(ax, posicao(ano, fim.month) - 0.5, posicao(ano, 12) + 0.5, f"banco até {fim:%d/%m}", acima=True)
    for ano in anos:
        if ano not in feitos:
            _faixa(ax, posicao(ano, 1) - 0.5, posicao(ano, 12) + 0.5, f"{ano}: aguardando\na etapa 1")
    if len(anos) == 1:
        ax.set_xticks(range(12), [f"{m}/{anos[0]}" for m in MESES])
    else:
        ax.set_xticks([posicao(a, m) for a in anos for m in (1, 4, 7, 10)],
                      [f"{MESES[m - 1]}\n{a}" if m == 1 else MESES[m - 1] for a in anos for m in (1, 4, 7, 10)])
        for ano in anos[1:]:
            ax.axvline(posicao(ano, 1) - 0.5, color=CINZA_LINHA, linewidth=0.8, zorder=1)
    ax.set_xlim(-0.7, 12 * len(anos) - 0.3)
    ax.set_ylim(0.3, maximo + 0.7)
    passo = 1 if maximo <= 8 else 2
    ax.set_yticks(range(passo, maximo + 1, passo))
    ax.set_ylabel("Notas no mês")
    estilo_eixos(ax, "y")
    fig.set_figheight(max(3.2, 2.15 + 0.19 * maximo))
    circulo = lambda cheio, nome: Line2D([], [], marker="o", linestyle="", markersize=9.5, markeredgewidth=1.7,
                                         markeredgecolor=COR, markerfacecolor=COR if cheio else "white", label=nome)
    finalizar(fig, "Quando saíram as notas da relação Brasil-China",
              f"Notas à Imprensa do MRE, governo {GOVERNO}, {periodo(anos)}. Cada círculo é uma nota; a pilha é o total do mês.",
              [circulo(True, "Relação bilateral"), circulo(False, "Atuação conjunta em foro")], gravar)


def _faixa(ax, inicio, fim, texto, acima=False):
    """Fundo cinza nos meses sem dados. O aviso fica dentro da faixa ou, com acima=True, sobre o gráfico, longe dos círculos."""
    ax.axvspan(inicio, fim, color="#F2F2F2", zorder=0, linewidth=0)
    x, y, lado, base = (fim, 1.02, "right", "bottom") if acima else ((inicio + fim) / 2, 0.97, "center", "top")
    ax.text(x, y, texto, transform=ax.get_xaxis_transform(), ha=lado, va=base, fontsize=9, color=TINTA_2)


def _blocos(anos=None):
    """JSON de blocos a mostrar: o dos anos pedidos ou, sem pedido, o que cobre mais anos."""
    existentes = blocos_existentes()
    if anos:
        existentes = [c for c in existentes if ler_json(c)["blocos"]["anos"] == sorted(anos)]
    return existentes[0] if existentes else None


def quadro_de_blocos(anos=None):
    caminho = _blocos(anos)
    if not caminho:
        return _aguardando(2, anos or ANOS)
    b = ler_json(caminho)["blocos"]
    outros = [c.name for c in blocos_existentes() if c != caminho]
    mostrar_md(f"**MRE, {periodo(b['anos'])}: {b['total_de_notas']} notas em {b['total_de_blocos']} blocos**\n\n"
               f"{md_quadro_de_blocos(caminho)}\n\nCada nota está em um bloco só. Porcentagens arredondadas.\n\n"
               f"{md_outros_temas(caminho)}\n\n"
               f"**Síntese do agente.** {b['sintese']}"
               + (f"\n\nOutros agrupamentos nesta pasta: {', '.join(f'`{o}`' for o in outros)}." if outros else ""))


def figura_blocos(anos=None, gravar=None):
    """À esquerda, o total de notas de cada bloco; à direita, as notas de cada bloco em cada ano."""
    caminho = _blocos(anos)
    if not caminho:
        return _aguardando(2, anos or ANOS)
    d = ler_json(caminho)
    temas, anos = d["temas"], d["blocos"]["anos"]
    grade = [[len(t["anos"].get(str(a), [])) for a in anos] for t in temas]
    topo = max(map(max, grade))
    fig, (barras, mapa) = plt.subplots(1, 2, figsize=(LARGURA_FIG, 0.52 * len(temas) + 1.55), sharey=True,
                                       gridspec_kw={"width_ratios": [1.15, 0.28 + 0.24 * len(anos)]})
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
    mapa.pcolormesh([x - 0.5 for x in range(len(anos) + 1)], [y - 0.5 for y in range(len(temas) + 1)], grade, cmap=escala,
                    vmin=0, vmax=topo, edgecolors="white", linewidth=2.5)
    for y, linha in enumerate(grade):
        for x, valor in enumerate(linha):
            mapa.text(x, y, str(valor) if valor else "–", ha="center", va="center", fontsize=10,
                      color="white" if valor > 0.75 * topo else TINTA if valor else TINTA_2)
    somas = [sum(linha[x] for linha in grade) for x in range(len(anos))]
    mapa.set_xticks(range(len(anos)), [f"{_rotulo(a)}\n({plural(s, 'nota', 'notas')})" for a, s in zip(anos, somas)])
    mapa.set_xlabel("Notas por ano")
    mapa.tick_params(length=0)
    for lado in mapa.spines.values():
        lado.set_visible(False)
    finalizar(fig, "Blocos temáticos das notas da relação Brasil-China",
              f"Notas à Imprensa do MRE, governo {GOVERNO}, {periodo(anos)}: {d['blocos']['total_de_notas']} notas selecionadas, "
              "cada uma em um bloco só." + (" * Ano incompleto." if any(ler_banco(a)["incompleto"] for a in anos) else ""),
              gravar=gravar)


def notas_por_bloco(anos=None, completo=False):
    """Lista das notas de cada bloco, ano a ano. completo=True: com os temas secundários e o motivo."""
    caminho = _blocos(anos)
    if not caminho:
        return _aguardando(2, anos or ANOS)
    mostrar_md("\n\n".join(f"#### {t['numero']}. {md(t['tema'])} · {plural(t['total_de_notas'], 'nota', 'notas')}\n\n"
                           f"{md_bloco(t, completo)}" for t in ler_json(caminho)["temas"])
               + f"\n\nMotivo de cada nota: [`{relatorio_blocos(ler_json(caminho)['blocos']['anos'], 'md').name}`]"
                 f"(Relatórios/{relatorio_blocos(ler_json(caminho)['blocos']['anos'], 'md').name})")


# ======================================================================================================================
# 9. ETAPA 3: dados e buscas para as análises pedidas pelo pesquisador
# ======================================================================================================================
def carregar_notas():
    """Tabela com uma linha por nota selecionada. `texto` é só a parte em português, como manda a skill_análise.md."""
    if not anos_feitos():
        _aguardando(1, ANOS)
        return pd.DataFrame()
    onde = {}
    if caminho := _blocos():
        onde = {n["link"]: (t["tema"], n["classificacao"]["temas_secundarios"]) for t in ler_json(caminho)["temas"]
                for lista in t["anos"].values() for n in lista}
    linhas = []
    for ano in anos_feitos():
        for n in notas_do_ano(ano):
            em_pt, fatia = parte_em_portugues(n)
            texto = "\n".join(em_pt)
            bloco, secundarios = onde.get(n["link"], (None, []))
            linhas.append({"nota": n["nota"], "ano": ano, "data": pd.Timestamp(n["data"]), "numero": n["numero"],
                           "titulo": n["titulo"], "relacao": n["selecao"]["relacao"], "bloco": bloco,
                           "tema_central": n["selecao"]["tema_central"], "temas_secundarios": secundarios, "texto": texto,
                           "palavras": len(RX_PALAVRA.findall(texto)), "fatia_em_portugues": round(fatia, 3),
                           "link": n["link"]})
    tabela = pd.DataFrame(linhas)
    sem_pt = tabela.loc[tabela["palavras"] == 0, "nota"].tolist()
    mostrar_md(f"`NOTAS` tem {plural(len(tabela), 'nota selecionada', 'notas selecionadas')} de {periodo(anos_feitos())}, "
               + ("com o bloco temático de cada uma." if onde else "ainda sem bloco temático: a etapa 2 não foi feita.")
               + (f" Sem texto em português, fora das medidas de conteúdo: {', '.join(sem_pt)}." if sem_pt else ""))
    return tabela


def buscar(*termos, notas=None, janela=90):
    """Cada vez que um termo aparece no título ou na parte em português, com o contexto. Palavra inteira; sigla exige
    maiúsculas; nome próprio exige inicial maiúscula (a regra de busca dos notebooks de análise do MRE)."""
    notas = carregar_notas() if notas is None else notas
    def expressao(t):
        if t.isupper():
            return re.escape(t)
        return re.escape(t[0]) + f"(?i:{re.escape(t[1:])})" if t[0].isupper() else f"(?i:{re.escape(t)})"
    rx = re.compile(r"(?<!\w)(?:" + "|".join(expressao(t) for t in sorted(termos, key=len, reverse=True)) + r")(?!\w)")
    linhas = [{"nota": n.nota, "data": fmt_data(n.data), "bloco": n.bloco, "onde": onde,
               "antes": texto[max(0, m.start() - janela):m.start()].replace("\n", " "), "termo": m.group(0),
               "depois": texto[m.end():m.end() + janela].replace("\n", " ")}
              for n in notas.itertuples() for onde, texto in (("título", n.titulo), ("corpo", n.texto))
              for m in rx.finditer(texto)]
    return pd.DataFrame(linhas, columns=["nota", "data", "bloco", "onde", "antes", "termo", "depois"])


def ler_nota(identificador, tudo=False):
    """Mostra uma nota do banco, selecionada ou não. tudo=True inclui as traduções."""
    identificador = identificador.replace("\u2011", "-")
    if not re.fullmatch(r"\d{4}-\d{3}", identificador):
        raise Problema(f"'{identificador}' não é um identificador. O formato é AAAA-NNN, como 2026-239.")
    n = next((n for n in ler_banco(int(identificador[:4]))["notas"] if n["nota"] == identificador), None)
    if n is None:
        raise Problema(f"{identificador} não existe no banco.")
    em_pt, fatia = parte_em_portugues(n)
    trechos = trechos_da_nota(n) if tudo or not em_pt else em_pt
    print(f"{n['nota']} · {fmt_data(n['data'])} · nº {n['numero']}\n{n['titulo']}\n{n['link']}\n\n" + "\n\n".join(trechos)
          + ("" if tudo or fatia > 0.99 or not em_pt else "\n\n(Só a parte em português. Para ver as traduções: tudo=True.)"))


def registro():
    """Comandos das etapas 1 e 2, com data e arquivos, e dados da execução."""
    gravados = [("1", arquivo_notas(ano).name, selecao(ano)["selecao"]) for ano in anos_feitos()] \
        + [("2", caminho.name, ler_json(caminho)["blocos"]) for caminho in blocos_existentes()]
    linhas = [[_quando(c["gravado_em"]), etapa, f"“{md(c['comando_do_pesquisador'])}”", f"`{nome}`"]
              for c, etapa, nome in sorted(((c, etapa, nome) for etapa, nome, d in gravados for c in (d, *d["mudancas"])),
                                           key=lambda x: x[0]["gravado_em"])]
    bancos = "\n".join(f"- `{b['arquivo']}`: {fmt_int(len(b['notas']))} notas, {b['periodo']}, SHA-256 `{b['sha256'][:16]}…`"
                       for b in map(ler_banco, ANOS))
    mostrar_md((tabela_md(["Data", "Etapa", "Comando do pesquisador", "Resultado"], linhas) if linhas
                else "*Nenhum comando das etapas 1 e 2 ainda.*")
               + f"\n\n**Bancos lidos**\n\n{bancos}\n\nExecutado em {datetime.now():%d/%m/%Y, %Hh%M} · ferramentas.py {VERSAO} · "
                 f"Python {platform.python_version()} · pandas {pd.__version__}")


# ======================================================================================================================
# 10. LINHA DE COMANDO
# ======================================================================================================================
def _linha_de_comando():
    leitor = argparse.ArgumentParser(prog="ferramentas.py", description=__doc__.split("\n")[0])
    comandos = leitor.add_subparsers(dest="comando", required=True)
    comandos.add_parser("situacao")
    provisoria = Path(tempfile.gettempdir()) / "analise_brasil_china" / f"mre_{GOVERNO.lower().replace(' ', '_')}"
    for nome in ("triagem", "leitura-blocos"):
        c = comandos.add_parser(nome)
        c.add_argument("anos", nargs="+", type=int)
        c.add_argument("--temp", type=Path, default=provisoria, help="pasta dos arquivos provisórios")
    c = comandos.add_parser("ler")
    c.add_argument("notas", nargs="+")
    c.add_argument("--tudo", action="store_true", help="com as traduções")
    c = comandos.add_parser("gravar-selecao")
    c.add_argument("arquivos", nargs="+", type=Path)
    c.add_argument("--substituir", action="store_true")
    c = comandos.add_parser("gravar-blocos")
    c.add_argument("arquivo", type=Path)
    c.add_argument("--substituir", action="store_true")
    pedido = leitor.parse_args()
    if pedido.comando == "situacao":
        for ano in ANOS:
            print(f"Etapa 1, {ano}: " + (f"{len(selecao(ano)['notas'])} notas selecionadas" if ano in anos_feitos()
                                         else "aguardando comando"))
        print("Etapa 2: " + (", ".join(c.name for c in blocos_existentes()) or "aguardando comando"))
        print("\n".join(conferir()[1]))
    elif pedido.comando == "triagem":
        triagem(pedido.anos, pedido.temp)
    elif pedido.comando == "ler":
        for i, nota in enumerate(pedido.notas):
            print("\n" + "-" * 80 + "\n" if i else "", end="")
            ler_nota(nota, pedido.tudo)
    elif pedido.comando == "gravar-selecao":
        gravar_selecao(pedido.arquivos, pedido.substituir)
    elif pedido.comando == "leitura-blocos":
        leitura_blocos(pedido.anos, pedido.temp)
    else:
        gravar_blocos(pedido.arquivo, pedido.substituir)


if __name__ == "__main__":
    try:
        _linha_de_comando()
    except Problema as problema:
        sys.exit(str(problema))
