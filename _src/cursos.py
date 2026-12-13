"""Paginas dos cursos da Iluminar School no site principal: /cursos/ia/ e /cursos/engenharia-de-software/.

Os cursos moram em outro repositorio (iluminar-school, no Netlify). Aqui so descrevemos e levamos ate
eles. Os numeros vem de _src/cursos.json, uma foto do conteudo tirada com
~/Documentos/iluminar-apps/artigos/medidas/school_snapshot.mjs (conferir de novo ao atualizar).
So em portugues, como os cursos.
"""
import html
import json
import pathlib

import paginas_apps

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
URL = "https://iluminarapps.com/"


def milhar(n):
    return f"{n:,}".replace(",", ".")


CURSOS = {
    "ia": {
        "slug": "ia", "site": "https://ia.iluminarapps.com/", "imagem": "school-ia.jpg",
        "nome": "IA na prática",
        "title": "Curso grátis de IA e machine learning em português | Iluminar School",
        "desc": "Curso grátis de inteligência artificial em português: da estatística aos LLMs, com "
                "laboratórios, exercícios em Python corrigidos na hora e questões comentadas.",
        "h1": "Curso grátis de IA e machine learning",
        "lead": "Da estatística aos LLMs, do notebook à produção. Em português, no navegador ou no celular.",
        "intro": [
            "O curso IA na prática começa pelo que vem antes da inteligência artificial: estatística, "
            "probabilidade e testes A/B. Depois passa por machine learning clássico, redes neurais, "
            "Transformers e IA generativa, e termina em MLOps, que é como um modelo vira um serviço que "
            "funciona de verdade.",
            "Cada tópico foi feito para aprender fazendo: você lê a teoria, mexe num laboratório interativo, "
            "escreve código Python que é corrigido na hora e responde questões que explicam cada alternativa.",
        ],
        "para_quem": "Para quem está começando em dados e IA, para quem já programa e quer entender o que "
                      "acontece dentro dos modelos, e para professores que procuram material em português.",
    },
    "software": {
        "slug": "engenharia-de-software", "site": "https://software.iluminarapps.com/", "imagem": "school-software.jpg",
        "nome": "Engenharia de software",
        "title": "Curso grátis de engenharia de software em português | Iluminar School",
        "desc": "Curso grátis de engenharia de software: SQL, Linux, Git, Docker, APIs, arquitetura, "
                "segurança, testes e algoritmos, com exercícios em Python corrigidos na hora.",
        "h1": "Curso grátis de engenharia de software",
        "lead": "Os fundamentos que um dev sênior usa todo dia. Em português, no navegador ou no celular.",
        "intro": [
            "O curso de Engenharia de software reúne o que costuma ficar entre a faculdade e o primeiro "
            "emprego: banco de dados de verdade, linha de comando, Git e Docker, APIs, arquitetura de "
            "sistemas, segurança de aplicações, testes e algoritmos.",
            "Nada de só ler: o SQL roda num console de verdade dentro do navegador, os exercícios em Python "
            "são corrigidos na hora e as questões explicam por que cada alternativa está certa ou errada.",
        ],
        "para_quem": "Para quem está estudando programação, para quem já trabalha e quer fechar lacunas, e "
                      "para quem está se preparando para entrevistas técnicas.",
    },
}

COMO = [
    ("Teoria ilustrada", "Texto curto e direto, com figuras, para entender o conceito antes da conta."),
    ("Laboratório", "Uma simulação para mexer nos parâmetros e ver o efeito na hora."),
    ("Exercícios em Python", "Você escreve o código no próprio navegador e ele é corrigido na hora."),
    ("Questões comentadas", "Cada alternativa tem a explicação de por que está certa ou errada."),
    ("Referências", "Cada tópico indica livros, artigos e documentação para ir além."),
]

CSS = """
  .curso-hero { background: #2d2f8f; color: #f1f2ff; padding: 56px 0 60px; }
  .curso-hero .hero-grid { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr); gap: 48px; align-items: center; }
  .curso-hero h1 { font-size: clamp(2rem, 4.6vw, 3.2rem); font-weight: 800; letter-spacing: -0.015em; }
  .curso-hero .tag { font-size: 1.2rem; margin: 16px 0 0; color: #f1f2ff; }
  .curso-hero .intro p { color: #c9cbf5; margin: 14px 0 0; }
  .curso-hero img { width: 100%; max-width: 300px; margin: 0 auto; border-radius: 18px; border: 1px solid rgba(255,255,255,.2); aspect-ratio: 9 / 16; object-fit: cover; object-position: top; }
  .numeros-curso { display: flex; flex-wrap: wrap; gap: 10px 28px; margin: 22px 0 0; padding: 0; list-style: none; font-weight: 700; color: #ffcf5a; }
  .como { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; padding: 0; list-style: none; }
  .como li { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 16px 18px; }
  .como h3 { font-size: 1.1rem; font-weight: 800; margin-bottom: 4px; }
  .como p { margin: 0; color: var(--ink-soft); }
  .area { border-top: 1px solid var(--line); padding: 18px 0; }
  .area h3 { font-size: 1.2rem; font-weight: 800; }
  .area .conta { margin: 4px 0 8px; font-size: 0.95rem; color: #3f43b8; font-weight: 700; }
  .area ul { margin: 0; padding-left: 20px; color: var(--ink-soft); }
  .area li { margin: 3px 0; }
  @media (max-width: 860px) { .curso-hero .hero-grid { grid-template-columns: minmax(0, 1fr); } .curso-hero img { max-width: 220px; } }
  @media (max-width: 560px) { .como { grid-template-columns: minmax(0, 1fr); } }
"""


def _e(t):
    return html.escape(t, quote=True)


def dados():
    return json.loads((SRC / "cursos.json").read_text(encoding="utf-8"))


def url(chave):
    return f"{URL}cursos/{CURSOS[chave]['slug']}/"


def numeros(chave, d=None):
    d = (d or dados())[chave]
    return f"{d['topicos']} tópicos · {milhar(d['exercicios'])} exercícios · {milhar(d['questoes'])} questões"


def pagina(chave, d):
    c, n = CURSOS[chave], d[chave]
    raiz = "../../"
    outro = "software" if chave == "ia" else "ia"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Course", "name": c["nome"], "description": c["desc"], "url": url(chave),
         "inLanguage": "pt-BR", "isAccessibleForFree": True,
         "provider": {"@type": "Organization", "@id": URL + "#org", "name": "Iluminar Apps", "url": URL},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL", "category": "Free"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Iluminar Apps", "item": URL},
            {"@type": "ListItem", "position": 2, "name": "Iluminar School", "item": URL + "#school"},
            {"@type": "ListItem", "position": 3, "name": c["nome"], "item": url(chave)}]},
    ]}
    areas = "".join(
        f'<div class="area"><h3>{_e(a["nome"])}</h3>'
        f'<p class="conta">{len(a["topicos"])} tópicos · {milhar(a["exercicios"])} exercícios · '
        f'{milhar(a["questoes"])} questões</p>'
        f'<ul>{"".join(f"<li>{_e(t)}</li>" for t in a["topicos"])}</ul></div>'
        for a in n["areas"])
    como = "".join(f"<li><h3>{_e(t)}</h3><p>{_e(p)}</p></li>" for t, p in COMO)
    ficha = [("Preço", "Grátis"), ("Idioma", "Português"),
             ("Onde estudar", "No navegador do computador ou do celular; o app Android funciona até sem internet"),
             ("Cadastro", "Não precisa"),
             ("Conteúdo", f"{n['topicos']} tópicos em {len(n['areas'])} capítulos, {milhar(n['laboratorios'])} "
                          f"laboratórios, {milhar(n['exercicios'])} exercícios, {milhar(n['questoes'])} questões e "
                          f"{milhar(n['referencias'])} referências")]
    ficha_html = "".join(f"<dt>{_e(k)}</dt><dd>{_e(v)}</dd>" for k, v in ficha)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(c["title"])}</title>
<meta name="description" content="{_e(c["desc"])}">
<meta property="og:site_name" content="Iluminar Apps">
<meta property="og:title" content="{_e(c["h1"])}">
<meta property="og:description" content="{_e(c["desc"])}">
<meta property="og:image" content="{URL}img/{c["imagem"]}">
<meta property="og:url" content="{url(chave)}">
<link rel="canonical" href="{url(chave)}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, indent=1)}</script>
<link rel="icon" href="{raiz}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&display=swap" rel="stylesheet">
<style>{paginas_apps.CSS}{CSS}</style>
</head>
<body>
<header>
  <div class="wrap top">
    <a class="brand" href="{raiz}"><img src="{raiz}img/marca-simbolo.png" alt="">Iluminar Apps</a>
  </div>
  <nav class="wrap trilha" aria-label="Você está em"><a href="{raiz}">Início</a> › <a href="{raiz}#school">Iluminar School</a> › {_e(c["nome"])}</nav>
</header>
<main>
  <section class="curso-hero" aria-labelledby="t-curso">
    <div class="wrap hero-grid">
      <div>
        <h1 id="t-curso">{_e(c["h1"])}</h1>
        <p class="tag">{_e(c["lead"])}</p>
        <ul class="numeros-curso"><li>{n['topicos']} tópicos</li><li>{milhar(n['exercicios'])} exercícios</li><li>{milhar(n['questoes'])} questões</li><li>{milhar(n['laboratorios'])} laboratórios</li></ul>
        <div class="intro">{"".join(f"<p>{_e(p)}</p>" for p in c["intro"])}</div>
        <div class="acoes"><a class="btn btn-gold" href="{c["site"]}">Abrir o curso, grátis</a></div>
      </div>
      <img src="{raiz}img/{c["imagem"]}" alt="Tela do curso {_e(c["nome"])}" width="540" height="960">
    </div>
  </section>
  <div class="wrap corpo">
    <h2>Como cada tópico funciona</h2>
    <ul class="como">{como}</ul>
    <h2>O que o curso ensina</h2>
    <p>São {len(n['areas'])} capítulos. A lista abaixo mostra todos os tópicos, na ordem do curso.</p>
    {areas}
    <h2>Para quem é</h2>
    <p>{_e(c["para_quem"])}</p>
    <h2>Ficha</h2>
    <dl>{ficha_html}</dl>
    <p><a class="btn btn-gold" href="{c["site"]}">Abrir o curso, grátis</a></p>
    <h2>O outro curso da Iluminar School</h2>
    <p><a href="../{CURSOS[outro]["slug"]}/">{_e(CURSOS[outro]["h1"])}</a>: {numeros(outro, d)}.</p>
  </div>
</main>
<footer>
  <div class="wrap">
    <p>Iluminar School, a parte de estudos da Iluminar Apps. Números conferidos em {d["conferido_em"][8:10]}/{d["conferido_em"][5:7]}/{d["conferido_em"][:4]}.</p>
    <p><a href="{raiz}">Todos os jogos e apps</a> · <a href="https://school.iluminarapps.com/">school.iluminarapps.com</a></p>
  </div>
</footer>
</body>
</html>
"""


def urls():
    return [url(k) for k in CURSOS]


def gerar():
    d = dados()
    for chave, c in CURSOS.items():
        destino = RAIZ / "cursos" / c["slug"] / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(chave, d), encoding="utf-8")
