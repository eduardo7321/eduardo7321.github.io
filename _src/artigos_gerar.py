"""Artigos do site (so em portugues): _src/artigos/<data>-<slug>.md -> artigos/<slug>/index.html
e a lista em artigos/index.html.   Chamado pelo gerar.py.

Formato do arquivo: linhas "chave: valor" (titulo, descricao, data, app, serie), uma linha "---"
e o texto em markdown: ## subtitulo, paragrafos, listas "- ", **negrito**, *italico*, `codigo`,
[texto](endereco), tabelas com "|", imagens ![alt](img/... "legenda") e formulas: linha "$$ " seguida de HTML (var, sub, sup). O nome do arquivo da a data e o endereco do artigo.

Regra da casa para o texto: so numero medido ou com fonte; simplificacao de jogo dita como tal.
"""
import datetime
import html
import json
import pathlib
import re

import paginas_apps
import politica

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
URL = "https://iluminarapps.com/"
PASTA = SRC / "artigos"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro",
         "outubro", "novembro", "dezembro"]


def _e(t):
    return html.escape(t, quote=True)


def data_por_extenso(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def carregar():
    """Artigos do mais antigo para o mais novo: dicts com slug, titulo, descricao, data, app, serie, md."""
    lista = []
    for arq in sorted(PASTA.glob("*.md")):
        cabeca, corpo = arq.read_text(encoding="utf-8").split("\n---\n", 1)
        a = dict(linha.split(": ", 1) for linha in cabeca.strip().splitlines())
        a["slug"] = arq.stem[11:]
        a.setdefault("data", arq.stem[:10])
        a["md"] = corpo
        lista.append(a)
    return sorted(lista, key=lambda a: (a["data"], a["slug"]))


_INLINE_POLITICA = politica._inline


def _inline(texto):
    """O inline das politicas, mais [texto](endereco)."""
    links = []

    def guarda(m):
        links.append((m.group(1), m.group(2)))
        return f"\x01{len(links) - 1}\x01"

    t = _INLINE_POLITICA(re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", guarda, texto))
    return re.sub(r"\x01(\d+)\x01",
                  lambda m: f'<a href="{_e(links[int(m.group(1))][1])}">{_INLINE_POLITICA(links[int(m.group(1))][0])}</a>', t)


def _tabela(linhas):
    celulas = [[c.strip() for c in l.strip().strip("|").split("|")] for l in linhas]
    cab, corpo = celulas[0], [c for c in celulas[1:] if not all(re.fullmatch(r":?-+:?", x) for x in c)]
    th = "".join(f'<th scope="col">{_inline(c)}</th>' for c in cab)
    trs = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in linha) + "</tr>" for linha in corpo)
    return f'<div class="tabela"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def md_para_html(md, raiz=""):
    """Blocos de tabela viram <table>; o resto passa pelo conversor das politicas (com links)."""
    saida, bloco, tabela = [], [], []

    def fecha_bloco():
        if bloco:
            # o conversor das politicas chama politica._inline: troca por um momento pelo que entende links
            politica._inline = _inline
            try:
                saida.append(politica.md_para_html("\n".join(bloco)))
            finally:
                politica._inline = _INLINE_POLITICA
            bloco.clear()

    for linha in md.splitlines():
        img = re.fullmatch(r'!\[([^\]]*)\]\(([^)\s]+)(?: "([^"]*)")?\)', linha.strip())
        if img:
            # imagem: ![texto alternativo](caminho a partir da raiz do site "legenda")
            fecha_bloco()
            if tabela:
                saida.append(_tabela(tabela))
                tabela.clear()
            alt, src, legenda = img.groups()
            cap = f"<figcaption>{_inline(legenda)}</figcaption>" if legenda else ""
            saida.append(f'<figure><img src="{raiz}{_e(src)}" alt="{_e(alt)}" loading="lazy">{cap}</figure>')
            continue
        if linha.startswith("$$ "):
            # formula: HTML escrito a mao no proprio artigo (var, sub, sup), passa sem escapar
            fecha_bloco()
            if tabela:
                saida.append(_tabela(tabela))
                tabela.clear()
            saida.append(f'<div class="formula">{linha[3:].strip()}</div>')
            continue
        if linha.lstrip().startswith("|"):
            fecha_bloco()
            tabela.append(linha)
            continue
        if tabela:
            saida.append(_tabela(tabela))
            tabela.clear()
        bloco.append(linha)
    if tabela:
        saida.append(_tabela(tabela))
    fecha_bloco()
    return "\n".join(saida)


CSS_ARTIGO = """
  .artigo { max-width: 720px; padding-top: 40px; }
  .serie { font-weight: 700; color: var(--ink-soft); margin: 0 0 10px; font-size: 0.98rem; }
  .artigo h1 { font-size: clamp(1.9rem, 4.4vw, 2.8rem); font-weight: 800; letter-spacing: -0.015em; }
  .assinatura { color: var(--ink-soft); margin: 16px 0 0; font-size: 0.98rem; }
  .texto { margin-top: 28px; }
  .texto p, .texto li { color: #2b3856; }
  .texto h2 { font-size: clamp(1.4rem, 3vw, 1.75rem); font-weight: 800; margin: 44px 0 6px; }
  .texto ul { padding-left: 22px; }
  .texto li { margin: 6px 0; }
  .texto strong { color: var(--ink); }
  .texto code { font-size: 0.88em; background: #fff; border: 1px solid var(--line); border-radius: 6px; padding: 1px 5px; }
  .tabela { overflow-x: auto; margin: 22px 0; }
  .texto figure { margin: 28px 0; }
  .texto figure img { margin: 0 auto; border-radius: 14px; border: 1px solid var(--line); background: #fff; }
  .texto figcaption { margin-top: 10px; font-size: 0.95rem; color: var(--ink-soft); line-height: 1.5; }
  .formula { margin: 18px 0; padding: 16px 20px; background: #fff; border: 1px solid var(--line); border-left: 4px solid var(--bg); border-radius: 10px; font-family: "Cambria Math", "STIX Two Math", Georgia, serif; font-size: 1.4rem; overflow-x: auto; white-space: nowrap; color: var(--ink); }
  .formula var { font-style: italic; }
  .formula sub, .formula sup { font-size: 0.7em; }
  table { border-collapse: collapse; width: 100%; font-size: 0.98rem; background: #fff; }
  th, td { text-align: left; padding: 10px 14px; border-bottom: 1px solid var(--line); }
  th { font-family: var(--display); font-weight: 600; background: var(--ink); color: #fff; }
  td:not(:first-child), th:not(:first-child) { font-variant-numeric: tabular-nums; }
  .chamada { display: grid; grid-template-columns: 72px 1fr; gap: 18px; align-items: center; margin: 48px 0 0; padding: 24px; border-radius: 18px; background: var(--bg); color: var(--fg); }
  .chamada img { width: 72px; height: 72px; border-radius: 16px; }
  .chamada h2 { font-size: 1.35rem; font-weight: 800; }
  .chamada p { margin: 4px 0 14px; color: var(--soft); }
  .chamada .links { display: flex; flex-wrap: wrap; gap: 12px 18px; align-items: center; }
  .mais-artigos { list-style: none; padding: 0; margin: 0; }
  .mais-artigos li { border-top: 1px solid var(--line); padding: 14px 0; }
  .mais-artigos a { font-weight: 700; text-decoration: none; }
  .mais-artigos a:hover { text-decoration: underline; }
  .mais-artigos span { display: block; color: var(--ink-soft); font-size: 0.95rem; }
  .indice { max-width: 760px; padding-top: 40px; }
  .indice h1 { font-size: clamp(2.2rem, 5vw, 3.2rem); font-weight: 800; }
  .indice > p { color: var(--ink-soft); font-size: 1.1rem; max-width: 56ch; }
  .lista-artigos { list-style: none; padding: 0; margin: 32px 0 0; }
  .lista-artigos li { display: grid; grid-template-columns: 56px 1fr; gap: 18px; padding: 22px 0; border-top: 1px solid var(--line); }
  .lista-artigos img { width: 56px; height: 56px; border-radius: 14px; }
  .lista-artigos h2 { font-size: 1.3rem; font-weight: 800; }
  .lista-artigos h2 a { text-decoration: none; }
  .lista-artigos h2 a:hover { text-decoration: underline; }
  .lista-artigos p { margin: 6px 0 0; color: var(--ink-soft); }
  .lista-artigos .quando { font-size: 0.92rem; margin: 0 0 4px; }
  @media (max-width: 560px) { .chamada { grid-template-columns: 1fr; } .lista-artigos li { grid-template-columns: 1fr; gap: 8px; } }
"""


def _cabeca(titulo, desc, canonica, raiz, extra=""):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(titulo)}</title>
<meta name="description" content="{_e(desc)}">
<meta property="og:site_name" content="Iluminar Apps">
<meta property="og:title" content="{_e(titulo)}">
<meta property="og:description" content="{_e(desc)}">
<meta property="og:url" content="{canonica}">
<link rel="canonical" href="{canonica}">
{extra}
<link rel="icon" href="{raiz}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&display=swap" rel="stylesheet">
"""


def _topo(raiz, trilha):
    return f"""<header>
  <div class="wrap top">
    <a class="brand" href="{raiz}"><img src="{raiz}img/marca-simbolo.png" alt="">Iluminar Apps</a>
  </div>
  <nav class="wrap trilha" aria-label="Você está em">{trilha}</nav>
</header>"""


def _rodape(raiz):
    return f"""<footer>
  <div class="wrap">
    <p>Jogos para aprender, feitos no Brasil por Eduardo Silva.</p>
    <p><a href="{raiz}">Todos os jogos e apps</a> · <a href="{raiz}artigos/">Artigos</a> · <a href="{raiz}#fale">Fale com a gente</a> · <a href="https://www.instagram.com/iluminarapps/" target="_blank" rel="noopener">Instagram</a></p>
  </div>
</footer>"""


def pagina_artigo(a, todos):
    raiz = "../../"
    app = paginas_apps.APPS[a["app"]]
    t = app["pt"]
    bg, fg, soft = app["cores"]
    canonica = f"{URL}artigos/{a['slug']}/"
    poster = app["video"][0].format(lang="pt")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": a["titulo"], "description": a["descricao"], "datePublished": a["data"],
         "dateModified": a.get("atualizado", a["data"]), "inLanguage": "pt-BR", "mainEntityOfPage": canonica,
         "image": f"{URL}video/{poster}",
         "author": {"@type": "Person", "name": "Eduardo Silva", "url": URL},
         "publisher": {"@type": "Organization", "@id": URL + "#org", "name": "Iluminar Apps", "url": URL,
                       "logo": {"@type": "ImageObject", "url": URL + "img/marca-simbolo.png"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Iluminar Apps", "item": URL},
            {"@type": "ListItem", "position": 2, "name": "Artigos", "item": URL + "artigos/"},
            {"@type": "ListItem", "position": 3, "name": a["titulo"], "item": canonica}]},
    ]}
    extra = (f'<meta property="og:type" content="article">\n<meta property="og:image" content="{URL}video/{poster}">\n'
             f'<meta property="article:published_time" content="{a["data"]}">\n'
             '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, indent=1) + "</script>")
    outros = [o for o in reversed(todos) if o["slug"] != a["slug"]][:5]
    mais = ""
    if outros:
        itens = "".join(f'<li><a href="../{o["slug"]}/">{_e(o["titulo"])}</a><span>{data_por_extenso(o["data"])}</span></li>'
                        for o in outros)
        mais = f'<h2 class="mais-h">Mais artigos</h2><ul class="mais-artigos">{itens}</ul>'
    serie = f'<p class="serie">{_e(a["serie"])}</p>' if a.get("serie") else ""
    trilha = f'<a href="{raiz}">Início</a> › <a href="../">Artigos</a> › {_e(t["nome"])}'
    return (_cabeca(f'{a["titulo"]} | Iluminar Apps', a["descricao"], canonica, raiz, extra)
            + f"""<style>{paginas_apps.CSS}{CSS_ARTIGO}  :root {{ --bg: {bg}; --fg: {fg}; --soft: {soft}; }}
  .mais-h {{ font-size: 1.4rem; font-weight: 800; margin: 56px 0 10px; }}
</style>
</head>
<body>
{_topo(raiz, trilha)}
<main>
  <article class="wrap artigo">
    {serie}
    <h1>{_e(a["titulo"])}</h1>
    <p class="assinatura">Por Eduardo Silva, criador dos jogos da Iluminar Apps. <time datetime="{a["data"]}">{data_por_extenso(a["data"])}</time>.</p>
    <div class="texto">
{md_para_html(a["md"], raiz)}
    </div>
    <aside class="chamada" aria-label="Jogue o {_e(t["nome"])}">
      <img src="{raiz}img/{app["icone"]}" alt="" width="192" height="192">
      <div>
        <h2>{_e(t["nome"])}</h2>
        <p>{_e(t["tag"])}</p>
        <div class="links">
          <a class="btn btn-gold" href="{paginas_apps.PLAY}{app["pacote"]}">{paginas_apps.PLAY_SVG}Baixar grátis na Google Play</a>
          <a href="{raiz}{a["app"]}/">Conheça o jogo</a>
        </div>
      </div>
    </aside>
    {mais}
  </article>
</main>
{_rodape(raiz)}
</body>
</html>
""")


def pagina_indice(todos):
    raiz = "../"
    canonica = URL + "artigos/"
    itens = []
    for a in reversed(todos):
        app = paginas_apps.APPS[a["app"]]
        itens.append(f"""<li>
      <img src="{raiz}img/{app["icone"]}" alt="" width="192" height="192" loading="lazy">
      <div>
        <p class="quando"><time datetime="{a["data"]}">{data_por_extenso(a["data"])}</time>, {_e(app["pt"]["nome"])}</p>
        <h2><a href="{a["slug"]}/">{_e(a["titulo"])}</a></h2>
        <p>{_e(a["descricao"])}</p>
      </div>
    </li>""")
    desc = ("Bastidores dos jogos da Iluminar Apps e a ciência de verdade que existe neles: órbitas, fótons, "
            "química e como cada coisa foi feita.")
    return (_cabeca("Artigos | Iluminar Apps", desc, canonica, raiz)
            + f"""<style>{paginas_apps.CSS}{CSS_ARTIGO}</style>
</head>
<body>
{_topo(raiz, f'<a href="{raiz}">Início</a> › Artigos')}
<main>
  <div class="wrap indice">
    <h1>Artigos</h1>
    <p>{_e(desc)}</p>
    <ul class="lista-artigos">
    {"".join(itens)}
    </ul>
  </div>
</main>
{_rodape(raiz)}
</body>
</html>
""")


def urls():
    return [URL + "artigos/"] + [f"{URL}artigos/{a['slug']}/" for a in carregar()]


def gerar():
    todos = carregar()
    (RAIZ / "artigos").mkdir(exist_ok=True)
    (RAIZ / "artigos" / "index.html").write_text(pagina_indice(todos), encoding="utf-8")
    for a in todos:
        destino = RAIZ / "artigos" / a["slug"] / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(pagina_artigo(a, todos), encoding="utf-8")
