"""Gera index.html (pt) e en/index.html a partir de _src/molde.html e
_src/textos/<lang>.json.   python3 _src/gerar.py

Para um idioma novo: criar textos/<lang>.json com as mesmas chaves e
acrescentar o idioma em IDIOMAS (e em idioma.js).
"""
import json
import pathlib
import re

import artigos_gerar
import barra
import cursos
import paginas_apps
import politica
import sob_medida
import sobre

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
URL = "https://iluminarapps.com/"
# codigo: (pasta de saida, rotulo do botao)
IDIOMAS = {"pt": ("", "PT"), "en": ("en/", "EN")}
VIDEO_LABEL = {"pt": "Vídeo do Órbita, 1 minuto e 18 segundos", "en": "Orbita video, 52 seconds"}
FOTONS_LABEL = {"pt": "Vídeo do Laboratório de Fótons, 1 minuto e 31 segundos",
                "en": "Photon Lab video, 1 minute and 29 seconds"}
# Duracoes conferidas com ffprobe nos videos de video/.
PERIODICO_LABEL = {"pt": "Vídeo do Laboratório Periódico, 1 minuto e 35 segundos",
                   "en": "Laboratório Periódico video, 1 minute and 36 seconds"}
SCHOOL_LABEL = {"pt": "Vídeo da Iluminar School, 1 minuto e 3 segundos",
                "en": "Iluminar School video, 1 minute and 2 seconds"}
HARPA_LABEL = {"pt": "Vídeo da Harpa Cristã, 1 minuto e 25 segundos",
               "en": "Harpa Cristã video, 1 minute and 29 seconds"}

# Dados estruturados (schema.org) para a busca do Google: quem faz e quais apps.
# Sem nota nem numero de downloads: so o que e fato e nao envelhece.
APPS = [
    ("com.eduardo.orbita", {"pt": "Órbita", "en": "Orbita"}, "GameApplication", "orbita-icone.png",
     {"pt": "Jogo de mecânica orbital com a gravidade real da Terra.",
      "en": "Orbital mechanics game with Earth's real gravity."}),
    ("com.eduardo.laboratoriodefotons", {"pt": "Laboratório de Fótons", "en": "Photon Lab: Quantum Puzzles"},
     "GameApplication", "fotons-icone.png",
     {"pt": "Quebra-cabeças de física quântica com fótons, espelhos e divisores de feixe.",
      "en": "Quantum physics puzzles with photons, mirrors and beam splitters."}),
    ("com.eduardo.laboratorioperiodico", {"pt": "Laboratório Periódico", "en": "Laboratório Periódico"},
     "GameApplication", "periodico-icone.png",
     {"pt": "RPG de química em que os heróis são elementos da tabela periódica.",
      "en": "Chemistry RPG where the heroes are elements of the periodic table."}),
    ("com.eduardo.harpacrista", {"pt": "Harpa Cristã", "en": "Harpa Cristã"}, "ReferenceApplication",
     "harpa-icone.png",
     {"pt": "Os 640 hinos da Harpa Cristã, sem internet e sem anúncios.",
      "en": "The 640 hymns of the Harpa Cristã, offline and ad-free."}),
]


def _dados_estruturados(lang):
    org = {"@type": "Organization", "@id": URL + "#org", "name": "Iluminar Apps", "url": URL,
           "logo": URL + "img/marca-simbolo.png", "founder": {"@type": "Person", "name": "Eduardo Silva"},
           "sameAs": ["https://www.instagram.com/iluminarapps/"]}
    site = {"@type": "WebSite", "@id": URL + "#site", "name": "Iluminar Apps", "url": URL,
            "inLanguage": "pt-BR" if lang == "pt" else "en", "publisher": {"@id": URL + "#org"}}
    apps = [{"@type": "MobileApplication", "name": nome[lang], "operatingSystem": "Android",
             "applicationCategory": cat, "description": desc[lang], "image": URL + "img/" + icone,
             "url": f"https://play.google.com/store/apps/details?id={pacote}",
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"},
             "author": {"@id": URL + "#org"}}
            for pacote, nome, cat, icone, desc in APPS]
    dados = {"@context": "https://schema.org", "@graph": [org, site] + apps}
    return ('<script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False, indent=1)
            + "</script>")


def _sitemap_e_robots():
    hoje = __import__("datetime").date.today().isoformat()
    alt = (f'<xhtml:link rel="alternate" hreflang="pt-BR" href="{URL}"/>'
           f'<xhtml:link rel="alternate" hreflang="en" href="{URL}en/"/>')
    urls = [f"<url><loc>{URL}{pasta}</loc><lastmod>{hoje}</lastmod>{alt}</url>" for pasta, _ in IDIOMAS.values()]
    for pt, en in paginas_apps.urls() + sobre.urls() + sob_medida.urls():
        alt_app = (f'<xhtml:link rel="alternate" hreflang="pt-BR" href="{pt}"/>'
                   f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/>')
        urls += [f"<url><loc>{u}</loc><lastmod>{hoje}</lastmod>{alt_app}</url>" for u in (pt, en)]
    urls += [f"<url><loc>{u}</loc></url>" for u in artigos_gerar.urls() + cursos.urls()]
    (RAIZ / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n", encoding="utf-8")


# Pix copia e cola para doacoes (chave aleatoria, sem valor fixo), gerado no app do banco.
# O QR Code em img/pix-qr.svg sai dele:  <python com segno> _src/pix_qr.py
PIX = ("00020126580014BR.GOV.BCB.PIX0136950848b4-74f0-4576-874c-00e5540de66c5204000053039865802BR"
       "5918Eduardo Jose Silva6009SAO PAULO62140510HFjoMgWAHW630484E2")


def crc_pix(dados):
    """CRC16-CCITT (0xFFFF) do padrao EMV do Pix: os 4 ultimos digitos do codigo."""
    c = 0xFFFF
    for b in dados.encode():
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return "%04X" % c


KOFI = "https://ko-fi.com/iluminarapps"


def _apoio(lang, raiz):
    """Secao de doacao: Pix no portugues, Ko-fi no ingles (doacao de fora do Brasil)."""
    if lang != "pt":
        return f"""<section class="wrap apoio" id="support" aria-labelledby="t-apoio">
    <div class="apoio-box">
      <div>
        <h2 id="t-apoio">Support Iluminar Apps</h2>
        <p>The apps are free and will stay that way. If they help you, your students or your church, a donation of any amount helps make the next ones.</p>
        <p class="apoio-nota">Donations go through Ko-fi, by card, to Eduardo Jose Silva, the developer, in Brazil.</p>
      </div>
      <div class="kofi">
        <a class="btn btn-gold" href="{KOFI}" target="_blank" rel="noopener">Support on Ko-fi</a>
        <p>ko-fi.com/iluminarapps</p>
      </div>
    </div>
  </section>"""
    return f"""<section class="wrap apoio" id="apoie" aria-labelledby="t-apoio">
    <div class="apoio-box">
      <div>
        <h2 id="t-apoio">Apoie o Iluminar Apps</h2>
        <p>Os apps são gratuitos e vão continuar assim. Se eles ajudam você, seus alunos ou sua igreja, um Pix de qualquer valor ajuda a fazer os próximos.</p>
        <p class="apoio-nota">Aponte a câmera do app do banco para o QR Code ou copie o código e use o Pix copia e cola. O Pix vai para Eduardo Jose Silva, o desenvolvedor.</p>
      </div>
      <div class="pix">
        <img src="{raiz}img/pix-qr.svg" alt="QR Code do Pix para apoiar o Iluminar Apps" width="200" height="200">
        <label for="pix-codigo">Pix copia e cola</label>
        <input id="pix-codigo" type="text" readonly value="{PIX}">
        <button type="button" class="btn btn-gold" id="pix-copiar">Copiar código Pix</button>
        <p class="pix-ok" id="pix-ok" role="status" aria-live="polite"></p>
      </div>
    </div>
  </section>
  <script>
  document.getElementById('pix-copiar').addEventListener('click', function () {{
    var campo = document.getElementById('pix-codigo');
    var ok = document.getElementById('pix-ok');
    function feito() {{ ok.textContent = 'Código copiado. Agora é só colar no app do banco.'; }}
    if (navigator.clipboard && window.isSecureContext) {{
      navigator.clipboard.writeText(campo.value).then(feito, function () {{ campo.select(); document.execCommand('copy'); feito(); }});
    }} else {{ campo.select(); document.execCommand('copy'); feito(); }}
  }});
  </script>"""


# Iluminar School: os cursos ficam em subdominios proprios (outro repositorio, no Netlify).
# Numeros: _src/cursos.json (foto do conteudo dos cursos, ver cursos.py).
SCHOOL = {
    "pt": {
        "tag": "Cursos grátis de IA e engenharia de software",
        "p": "A Iluminar School é a parte de estudos da Iluminar Apps, para quem quer aprender fazendo. "
             "Cada tópico tem teoria ilustrada, um laboratório para mexer, exercícios em Python corrigidos "
             "na hora e questões com a explicação de cada alternativa.",
        "nota": "Grátis, em português, no navegador do computador ou do celular. O app Android funciona até sem internet.",
        "btn": "Conhecer a Iluminar School",
        "abrir": "Abrir o curso",
        "detalhes": "Ver tudo o que o curso ensina",
        "ramos": [
            ("ia", "IA na prática", "Da estatística aos LLMs, do notebook à produção.",
             cursos.numeros("ia"),
             ["Estatística, testes A/B e inferência causal", "Machine learning, da regressão ao boosting",
              "Redes neurais, CNN, RNN e Transformers", "LLMs, RAG, agentes e MLOps"],
             "Laboratório do K-Means no curso de IA"),
            ("software", "Engenharia de software", "Os fundamentos que um dev sênior usa todo dia.",
             cursos.numeros("software"),
             ["SQL, índices e transações num console de verdade", "Linux, Git e Docker",
              "Arquitetura, APIs, filas e cache", "Segurança, padrões de projeto e testes"],
             "Laboratório dos tipos de JOIN no curso de engenharia de software"),
        ],
    },
    "en": {
        "tag": "Free courses in AI and software engineering",
        "p": "Iluminar School is the learning side of Iluminar Apps, for people who learn by doing. "
             "Every topic has illustrated theory, a lab to play with, Python exercises graded instantly "
             "and questions that explain every option.",
        "nota": "Free, in Portuguese, in the browser on your computer or phone. The Android app even works offline.",
        "btn": "Visit Iluminar School",
        "abrir": "Open the course",
        "detalhes": "See everything the course covers (in Portuguese)",
        "ramos": [
            ("ia", "AI in practice", "From statistics to LLMs, from the notebook to production.",
             cursos.numeros("ia").replace("tópicos", "topics").replace("exercícios", "exercises").replace("questões", "questions").replace(".", ","),
             ["Statistics, A/B tests and causal inference", "Machine learning, from regression to boosting",
              "Neural networks, CNNs, RNNs and Transformers", "LLMs, RAG, agents and MLOps"],
             "The K-Means lab in the AI course"),
            ("software", "Software engineering", "The fundamentals a senior developer uses every day.",
             cursos.numeros("software").replace("tópicos", "topics").replace("exercícios", "exercises").replace("questões", "questions"),
             ["SQL, indexes and transactions in a real console", "Linux, Git and Docker",
              "Architecture, APIs, queues and caching", "Security, design patterns and testing"],
             "The JOIN types lab in the software engineering course"),
        ],
    },
}


def _school(lang, raiz):
    t = SCHOOL[lang]
    ramos = []
    for sub, nome, frase, numeros, itens, alt in t["ramos"]:
        lis = "".join(f"<li>{i}</li>" for i in itens)
        ramos.append(f"""<article class="ramo">
          <img src="{raiz}img/school-{sub}.jpg" alt="{alt}" width="540" height="960" loading="lazy">
          <div>
            <h3>{nome}</h3>
            <p>{frase}</p>
            <p class="numeros">{numeros}</p>
            <ul>{lis}</ul>
            <a class="btn btn-ink" href="https://{sub}.iluminarapps.com/" target="_blank" rel="noopener">{t["abrir"]}</a>
            <p class="saiba"><a href="{raiz}cursos/{cursos.CURSOS[sub if sub == "ia" else "software"]["slug"]}/">{t["detalhes"]}</a></p>
          </div>
        </article>""")
    video = _video(raiz, f"poster-school-{lang}-16x9.jpg", f"iluminar-school-{lang}-16x9.mp4", SCHOOL_LABEL[lang])
    return f"""<section class="school" id="school" aria-labelledby="t-school">
    <div class="wrap">
      <div class="school-top">
        <div>
          <h2 id="t-school">Iluminar School</h2>
          <p class="school-tag">{t["tag"]}</p>
          <p>{t["p"]}</p>
          <p class="school-nota">{t["nota"]}</p>
          <a class="btn btn-gold" href="https://school.iluminarapps.com/" target="_blank" rel="noopener">{t["btn"]}</a>
        </div>
        {video}
      </div>
      <div class="ramos">
        {"".join(ramos)}
      </div>
    </div>
  </section>"""


def _video(raiz, poster, mp4, rotulo):
    return (f'<video class="feature" controls preload="none" playsinline width="1920" height="1080" '
            f'poster="{raiz}video/{poster}" aria-label="{rotulo}">'
            f'<source src="{raiz}video/{mp4}" type="video/mp4"></video>')


def _extras(lang, raiz):
    js = (SRC / "idioma.js").read_text(encoding="utf-8")
    # Canonica: o ?lang= dos botoes PT | EN gera copias da mesma pagina, e
    # sem esta linha o Search Console reclama ("copia sem canonica").
    canonica = URL + IDIOMAS[lang][0]
    cabeca = "\n".join([
        f'<link rel="canonical" href="{canonica}">',
        f'<link rel="alternate" hreflang="pt-BR" href="{URL}">',
        f'<link rel="alternate" hreflang="en" href="{URL}en/">',
        f'<link rel="alternate" hreflang="x-default" href="{URL}en/">',
        f"<script>\n{js}</script>",
        _dados_estruturados(lang),
    ])
    botoes = []
    for cod, (pasta, rotulo) in IDIOMAS.items():
        atual = ' aria-current="true"' if cod == lang else ""
        href = ((raiz + pasta) or "./") + f"?lang={cod}"
        botoes.append(f'<a href="{href}" hreflang="{cod}" lang="{cod}"{atual} '
                      f'onclick="guardarIdioma(\'{cod}\')">{rotulo}</a>')
    troca = ('<div class="lang" role="group" aria-label="Idioma / Language">'
             + "".join(botoes) + "</div>")
    video = _video(raiz, f"poster-{lang}-16x9.jpg", f"orbita-{lang}-16x9.mp4", VIDEO_LABEL[lang])
    fotons = _video(raiz, f"poster-fotons-{lang}-16x9.jpg", f"laboratorio-de-fotons-{lang}-16x9.mp4",
                    FOTONS_LABEL[lang])
    periodico = _video(raiz, f"poster-periodico-{lang}-16x9.jpg", f"laboratorio-periodico-{lang}-16x9.mp4",
                       PERIODICO_LABEL[lang])
    harpa = _video(raiz, f"poster-harpa-{lang}-16x9.jpg", f"harpa-crista-{lang}-16x9.mp4", HARPA_LABEL[lang])
    return {"cabeca_idioma": cabeca, "troca_idioma": troca, "orbita_video": video, "fotons_video": fotons,
            "harpa_video": harpa, "periodico_video": periodico, "apoio": _apoio(lang, raiz),
            "school": _school(lang, raiz), "nav_school": '<a href="#school">School</a>',
            # Link do menu para a secao de doacao: so onde ela existe.
            "url": URL, "rodape_politicas": politica.rodape(lang, raiz),
            **{"mais_" + s.split("-")[-1]: paginas_apps.link_da_inicial(lang, s) for s in paginas_apps.APPS},
            "nav_sobre": '<a href="sobre/">Sobre</a>' if lang == "pt" else '<a href="about/">About</a>',
            "nav_sob": '<a href="sob-medida/">Sob medida</a>' if lang == "pt" else '<a href="custom/">Custom work</a>',
            "nav_artigos": '<a href="artigos/">Artigos</a>' if lang == "pt" else "",
            "nav_apoie": '<a href="#apoie">Apoie</a>' if lang == "pt" else '<a href="#support">Support</a>'}


def main():
    politica.gerar()
    _sitemap_e_robots()
    artigos_gerar.gerar()
    cursos.gerar()
    sobre.gerar()
    sob_medida.gerar()
    paginas_apps.gerar({"orbita": VIDEO_LABEL, "laboratorio-de-fotons": FOTONS_LABEL,
                        "laboratorio-periodico": PERIODICO_LABEL, "harpa-crista": HARPA_LABEL},
                       artigos_gerar.carregar())
    molde = (SRC / "molde.html").read_text(encoding="utf-8")
    for lang, (pasta, _) in IDIOMAS.items():
        textos = json.loads((SRC / "textos" / f"{lang}.json").read_text(encoding="utf-8"))
        textos.update(_extras(lang, textos["raiz"]))
        html = re.sub(r"\{\{(\w+)\}\}", lambda m: textos[m.group(1)], molde)
        if "{{" in html:
            raise SystemExit(f"{lang}: chave sem texto")
        destino = RAIZ / pasta / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(html, encoding="utf-8")
    barra.aplicar(RAIZ)


if __name__ == "__main__":
    main()
