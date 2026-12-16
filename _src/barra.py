"""Barra fixa embaixo da tela, so no celular (como a do acoes.iluminarapps.com).

Depois que todas as paginas foram geradas, `aplicar()` passa por cada index.html
do site e poe a barra antes do </body>, com links relativos a profundidade da
pagina e a secao atual marcada. As politicas de privacidade ficam de fora: sao
paginas legais, abertas pela loja.
"""
import pathlib
import re

ICONES = {
    "jogos": '<path d="M6 9h12a4 4 0 0 1 4 4v1a3 3 0 0 1-5.2 2L15 14H9l-1.8 2A3 3 0 0 1 2 14v-1a4 4 0 0 1 4-4z"/>'
             '<path d="M7 11.5v3M5.5 13h3"/><circle cx="16" cy="12.5" r=".6"/><circle cx="17.8" cy="14.3" r=".6"/>',
    "school": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c2 2 10 2 12 0v-5"/><path d="M22 9v5"/>',
    "artigos": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><path d="M9 12h7M9 15.5h7M9 9h3"/>',
    "sobre": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>',
    "apoie": '<path d="M12 20s-7.5-4.6-9.2-9.2C1.6 7.4 4 4.5 7 4.5c2 0 3.6 1.2 5 3 1.4-1.8 3-3 5-3 3 0 5.4 2.9 4.2 6.3C19.5 15.4 12 20 12 20z"/>',
    "contato": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
}

ITENS = {
    "pt": [("jogos", "Jogos", "#jogos"), ("school", "School", "#school"),
           ("artigos", "Artigos", "artigos/"), ("sobre", "Sobre", "sobre/"),
           ("apoie", "Apoie", "#apoie")],
    "en": [("jogos", "Games", "en/#jogos"), ("school", "School", "en/#school"),
           ("sobre", "About", "en/about/"), ("contato", "Contact", "en/#fale"),
           ("apoie", "Support", "en/#support")],
}

APPS = {"orbita", "laboratorio-de-fotons", "laboratorio-periodico", "harpa-crista"}

CSS = """<style>
  .barra { display: none; }
  @media (max-width: 560px) {
    .barra { display: grid; grid-template-columns: repeat(5, 1fr); position: fixed; left: 0; right: 0; bottom: 0;
             z-index: 50; background: #ffffff; border-top: 1px solid #d9e0ec;
             padding: 6px 4px calc(6px + env(safe-area-inset-bottom)); box-shadow: 0 -6px 18px rgba(20, 33, 61, 0.08); }
  }
  @media (max-width: 560px) {
    .barra a { display: flex; flex-direction: column; align-items: center; gap: 2px; min-height: 52px; justify-content: center;
               text-decoration: none; color: #4a5875; font: 700 12px/1.2 "Atkinson Hyperlegible", system-ui, sans-serif; }
    .barra .ic { display: grid; place-items: center; width: 48px; height: 30px; border-radius: 999px; }
    .barra svg { width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-width: 1.8;
                 stroke-linecap: round; stroke-linejoin: round; }
    .barra a[aria-current="page"] { color: #14213d; }
    .barra a[aria-current="page"] .ic { background: #ffcf5a; }
    .barra a:focus-visible { outline: 3px solid #ffcf5a; outline-offset: -3px; border-radius: 12px; }
    body { padding-bottom: calc(76px + env(safe-area-inset-bottom)); }
    .top nav { display: none; }
  }
</style>
"""


def _secao(partes):
    """Secao atual pela pasta da pagina (sem o en/ do comeco)."""
    if not partes:
        return None
    p = partes[0]
    if p in APPS:
        return "jogos"
    if p == "cursos":
        return "school"
    if p == "artigos":
        return "artigos"
    if p in ("sobre", "about"):
        return "sobre"
    return None


def html(raiz, lang, atual):
    rot = "Seções" if lang == "pt" else "Sections"
    links = []
    for chave, rotulo, href in ITENS[lang]:
        cur = ' aria-current="page"' if chave == atual else ""
        links.append(f'<a href="{raiz}{href}"{cur}><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">'
                     f'{ICONES[chave]}</svg></span><span>{rotulo}</span></a>')
    return f'<nav class="barra" aria-label="{rot}">' + "".join(links) + "</nav>\n"


def aplicar(raiz_site):
    raiz_site = pathlib.Path(raiz_site)
    for arq in raiz_site.rglob("index.html"):
        rel = arq.relative_to(raiz_site).parts[:-1]
        if rel and rel[0] in ("_src", "video") or (rel and rel[-1].endswith("-privacidade")):
            continue
        lang = "en" if rel and rel[0] == "en" else "pt"
        partes = rel[1:] if lang == "en" else rel
        raiz = "../" * len(rel)
        h = arq.read_text(encoding="utf-8")
        h = re.sub(r'<style>\n  \.barra \{ display: none; \}.*?</style>\n|<nav class="barra".*?</nav>\n', "", h, flags=re.S)
        h = h.replace("</head>", CSS + "</head>", 1).replace("</body>", html(raiz, lang, _secao(partes)) + "</body>", 1)
        arq.write_text(h, encoding="utf-8")
