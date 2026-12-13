"""Pagina Sobre: /sobre/ (pt) e /en/about/ (en).   Chamado pelo gerar.py.

Texto a partir do que o Eduardo contou em 13/12/2026. A Iluminar Apps ainda nao tem
CNPJ: a pagina fala em "estudio independente", nunca em empresa registrada.
"""
import html
import json
import pathlib

import paginas_apps

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
URL = "https://iluminarapps.com/"
LINKEDIN = "https://www.linkedin.com/in/eduardojose184/"
LATTES = "http://lattes.cnpq.br/3546466947253424"

TEXTOS = {
    "pt": {
        "pasta": "sobre", "html_lang": "pt-BR", "inicio": "Início",
        "title": "Sobre a Iluminar Apps: jogos e apps para aprender de verdade",
        "desc": "A Iluminar Apps faz jogos e apps educativos grátis no Brasil. Conheça a história, a missão, "
                "os valores e quem faz cada jogo.",
        "h1": "Sobre a Iluminar Apps",
        "lead": "Jogos e apps para aprender de verdade, feitos no Brasil por um estúdio independente.",
        "secoes": [
            ("Nossa história", [
                "O nome Iluminar vem de uma vontade simples: levar a luz do conhecimento às pessoas.",
                "A Iluminar Apps nasceu de um incômodo. É comum ver crianças, e também adultos, passarem horas "
                "rolando a tela sem aprender nada com isso. O celular, que poderia ser a maior biblioteca e o "
                "maior laboratório que já existiram, vira só um passatempo. Esse incômodo foi tão longe que o "
                "Eduardo, fundador da Iluminar Apps, escreveu um longo estudo, ainda não publicado, sobre as "
                "possíveis causas do chamado efeito Flynn reverso: a queda nas notas de testes de inteligência "
                "observada em alguns países nas últimas décadas.",
                "Em vez de só reclamar das telas, ele decidiu ocupá-las com outra coisa: jogos e aplicativos "
                "em que a pessoa aprende enquanto joga. Pilotar um foguete com a gravidade real da Terra. "
                "Guiar um fóton por espelhos e ver a física quântica acontecer. Montar um time de elementos "
                "químicos e descobrir reações de verdade.",
            ]),
            ("Missão", [
                "Levar a luz do conhecimento às pessoas com jogos e apps que transformam tempo de tela em tempo "
                "de aprendizado, de graça, para estudantes, professores e curiosos de qualquer idade.",
            ]),
        ],
        "valores_h": "Valores",
        "valores": [
            ("Ciência correta", "As regras dos jogos são as leis da natureza, com valores reais. Onde um jogo "
             "simplifica algo para caber na tela, ele diz isso, sem fingir."),
            ("Honestidade", "Reação química sem fonte não entra no jogo. Número que aparece num artigo foi "
             "medido ou tem referência."),
            ("Respeito ao tempo e à atenção", "Nada de truques para prender a pessoa. Os anúncios aparecem só "
             "entre fases, nunca no meio do jogo, e a Harpa Cristã não tem anúncio nenhum."),
            ("Privacidade", "Nenhum app pede cadastro. O progresso fica no aparelho de quem joga."),
            ("Acesso", "Todos os apps são grátis, funcionam sem internet e falam português e inglês, com "
             "exceção da Harpa, que é em português."),
        ],
        "dif_h": "Diferenciais",
        "diferenciais": [
            "A mecânica é a física: no Órbita o foguete obedece à gravidade real, no Laboratório de Fótons "
            "as regras são uma simulação quântica, no Laboratório Periódico as reações têm fonte (IUPAC, "
            "PubChem, NIST).",
            "Cada jogo tem testes automáticos que conferem a física e as fases.",
            "Feito por quem é engenheiro e professor ao mesmo tempo: o cuidado técnico e o cuidado com quem "
            "aprende vêm da mesma pessoa.",
            "Os <a href=\"{raiz}artigos/\">artigos</a> do site contam os bastidores de cada jogo, com medições "
            "e fontes.",
        ],
        "quem_h": "Quem faz",
        "quem": [
            "A Iluminar Apps é feita por Eduardo Silva, engenheiro mecânico e engenheiro de software. Quando "
            "criança, sonhava em ser cientista; hoje coloca a ciência dentro dos jogos.",
            "É pós-graduado em gestão de projetos e em análise e desenvolvimento de sistemas, e está cursando "
            "pós-graduação em inteligência artificial e aprendizado de máquina. Também é professor de Escola "
            "Bíblica Dominical e escreve poesia. Na engenharia mecânica, tem trabalhos apresentados em "
            "congressos da área.",
        ],
        "linkedin": "Eduardo no LinkedIn", "lattes": "Currículo Lattes",
        "apps_h": "Nossos apps",
        "contato": "Quer falar com a gente? Use o <a href=\"{raiz}#fale\">formulário de contato</a>.",
        "rodape": "Jogos para aprender, feitos no Brasil por Eduardo Silva.",
        "voltar": "Todos os jogos e apps",
        "outra": ("en", "../en/about/"),
    },
    "en": {
        "pasta": "en/about", "html_lang": "en", "inicio": "Home",
        "title": "About Iluminar Apps: games and apps for real learning",
        "desc": "Iluminar Apps makes free educational games and apps in Brazil. Read our story, mission and "
                "values, and meet the person behind each game.",
        "h1": "About Iluminar Apps",
        "lead": "Games and apps for real learning, made in Brazil by an independent studio.",
        "secoes": [
            ("Our story", [
                "The name Iluminar (Portuguese for “to illuminate”) comes from a simple wish: to "
                "bring the light of knowledge to people.",
                "Iluminar Apps was born out of discomfort. It is common to see children, and adults too, spend "
                "hours scrolling without learning anything from it. The phone, which could be the largest "
                "library and laboratory ever built, becomes just a way to pass time. This concern went so far "
                "that Eduardo, the founder, wrote a long study, not yet published, on the possible causes of "
                "the so-called reverse Flynn effect: the drop in intelligence test scores observed in some "
                "countries in recent decades.",
                "Instead of only complaining about screens, he decided to fill them with something else: games "
                "and apps where people learn while they play. Flying a rocket under Earth's real gravity. "
                "Guiding a photon through mirrors and watching quantum physics happen. Building a team of "
                "chemical elements and discovering real reactions.",
            ]),
            ("Mission", [
                "To bring the light of knowledge to people with games and apps that turn screen time into "
                "learning time, for free, for students, teachers and curious people of any age.",
            ]),
        ],
        "valores_h": "Values",
        "valores": [
            ("Correct science", "The rules of the games are the laws of nature, with real values. Where a game "
             "simplifies something to fit the screen, it says so."),
            ("Honesty", "A chemical reaction without a source does not go into the game. Every number in an "
             "article was measured or has a reference."),
            ("Respect for time and attention", "No tricks to keep people hooked. Ads only appear between "
             "levels, never mid-game, and the Harpa Cristã has no ads at all."),
            ("Privacy", "No app asks you to sign up. Progress stays on the player's device."),
            ("Access", "All apps are free, work offline and speak English and Portuguese, except the Harpa, "
             "which is in Portuguese."),
        ],
        "dif_h": "What makes us different",
        "diferenciais": [
            "The mechanics are the physics: in Orbita the rocket obeys real gravity, in Photon Lab the rules are "
            "a quantum simulation, in Laboratório Periódico every reaction has a source (IUPAC, PubChem, NIST).",
            "Every game has automated tests that check the physics and the levels.",
            "Made by someone who is both an engineer and a teacher: technical care and care for the learner "
            "come from the same person.",
            "The site's <a href=\"{raiz}artigos/\">articles</a> (in Portuguese) tell the story behind each game, "
            "with measurements and sources.",
        ],
        "quem_h": "Who makes it",
        "quem": [
            "Iluminar Apps is made by Eduardo Silva, a mechanical engineer and software engineer. As a child he "
            "dreamed of being a scientist; today he puts science inside games.",
            "He holds postgraduate degrees in project management and in systems analysis and development, and "
            "is studying for a postgraduate degree in artificial intelligence and machine learning. He also "
            "teaches Sunday school and writes poetry. As a mechanical engineer, he has presented papers at "
            "engineering conferences.",
        ],
        "linkedin": "Eduardo on LinkedIn", "lattes": "Lattes CV (Brazilian research CV)",
        "apps_h": "Our apps",
        "contato": "Want to talk to us? Use the <a href=\"{raiz}en/#fale\">contact form</a>.",
        "rodape": "Games for learning, made in Brazil by Eduardo Silva.",
        "voltar": "All games and apps",
        "outra": ("pt", "../../sobre/"),
    },
}

CSS = """
  .sobre { max-width: 760px; padding-top: 40px; }
  .sobre h1 { font-size: clamp(2.2rem, 5vw, 3.4rem); font-weight: 800; letter-spacing: -0.015em; }
  .sobre .lead { font-size: 1.25rem; color: var(--ink-soft); margin: 14px 0 0; }
  .sobre h2 { font-size: clamp(1.5rem, 3vw, 2rem); font-weight: 800; margin: 52px 0 12px; }
  .sobre p { color: #2b3856; }
  .missao { font-family: var(--display); font-size: clamp(1.3rem, 2.6vw, 1.6rem); line-height: 1.35; font-weight: 600; color: var(--ink) !important; border-left: 5px solid var(--gold); padding-left: 20px; }
  .valores { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; padding: 0; margin: 0; list-style: none; }
  .valores li { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 18px 20px; }
  .valores h3 { font-size: 1.15rem; font-weight: 800; margin-bottom: 6px; }
  .valores p { margin: 0; color: var(--ink-soft); }
  .difs { margin: 0; padding-left: 22px; }
  .difs li { margin: 8px 0; color: #2b3856; }
  .apps-sobre { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; padding: 0; list-style: none; }
  .apps-sobre a { display: flex; align-items: center; gap: 12px; padding: 14px; border: 1px solid var(--line); border-radius: 16px; background: #fff; text-decoration: none; font-weight: 700; }
  .apps-sobre a:hover { border-color: var(--ink); }
  .apps-sobre img { width: 48px; height: 48px; border-radius: 12px; }
  @media (max-width: 560px) { .valores, .apps-sobre { grid-template-columns: minmax(0, 1fr); } }
"""


def _e(t):
    return html.escape(t, quote=True)


def url(lang):
    return URL + TEXTOS[lang]["pasta"] + "/"


def pagina(lang):
    t = TEXTOS[lang]
    raiz = "../" if lang == "pt" else "../../"
    inicio = raiz + ("" if lang == "pt" else "en/")
    outra_lang, outra_href = t["outra"]
    atual = ' aria-current="true"'
    troca = "".join(
        f'<a href="{"./" if cod == lang else outra_href}" hreflang="{cod}" lang="{cod}"{atual if cod == lang else ""}>{cod.upper()}</a>'
        for cod in ("pt", "en"))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "url": url(lang), "name": t["title"], "inLanguage": t["html_lang"],
         "about": {"@id": URL + "#org"}},
        {"@type": "Organization", "@id": URL + "#org", "name": "Iluminar Apps", "url": URL,
         "logo": URL + "img/marca-simbolo.png", "founder": {"@id": URL + "#eduardo"},
         "sameAs": ["https://www.instagram.com/iluminarapps/"]},
        {"@type": "Person", "@id": URL + "#eduardo", "name": "Eduardo Silva",
         "jobTitle": "Engenheiro de software" if lang == "pt" else "Software engineer",
         "sameAs": [LINKEDIN, LATTES]},
    ]}
    secoes = ""
    for titulo, pars in t["secoes"]:
        classe = ' class="missao"' if titulo in ("Missão", "Mission") else ""
        secoes += f"<h2>{_e(titulo)}</h2>" + "".join(f"<p{classe}>{_e(p)}</p>" for p in pars)
    valores = "".join(f"<li><h3>{_e(n)}</h3><p>{_e(d)}</p></li>" for n, d in t["valores"])
    difs = "".join(f"<li>{d.format(raiz=raiz)}</li>" for d in t["diferenciais"])
    quem = "".join(f"<p>{_e(p)}</p>" for p in t["quem"])
    pasta_apps = "" if lang == "pt" else "en/"
    apps = "".join(
        f'<li><a href="{raiz}{pasta_apps}{s}/"><img src="{raiz}img/{a["icone"]}" alt="" width="192" height="192" loading="lazy">'
        f'{_e(a[lang]["nome"])}</a></li>' for s, a in paginas_apps.APPS.items())
    return f"""<!doctype html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(t["title"])}</title>
<meta name="description" content="{_e(t["desc"])}">
<meta property="og:site_name" content="Iluminar Apps">
<meta property="og:title" content="{_e(t["title"])}">
<meta property="og:description" content="{_e(t["desc"])}">
<meta property="og:image" content="{URL}img/orbita-destaque.jpg">
<link rel="canonical" href="{url(lang)}">
<link rel="alternate" hreflang="pt-BR" href="{url("pt")}">
<link rel="alternate" hreflang="en" href="{url("en")}">
<link rel="alternate" hreflang="x-default" href="{url("pt")}">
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
    <a class="brand" href="{inicio}"><img src="{raiz}img/marca-simbolo.png" alt="">Iluminar Apps</a>
    <div class="lang" role="group" aria-label="Idioma / Language">{troca}</div>
  </div>
  <nav class="wrap trilha" aria-label="{"Você está em" if lang == "pt" else "You are here"}"><a href="{inicio}">{t["inicio"]}</a> › {_e(t["h1"])}</nav>
</header>
<main>
  <div class="wrap sobre">
    <h1>{_e(t["h1"])}</h1>
    <p class="lead">{_e(t["lead"])}</p>
    {secoes}
    <h2>{_e(t["valores_h"])}</h2>
    <ul class="valores">{valores}</ul>
    <h2>{_e(t["dif_h"])}</h2>
    <ul class="difs">{difs}</ul>
    <h2>{_e(t["quem_h"])}</h2>
    {quem}
    <p><a href="{LINKEDIN}" rel="noopener">{_e(t["linkedin"])}</a> · <a href="{LATTES}" rel="noopener">{_e(t["lattes"])}</a></p>
    <h2>{_e(t["apps_h"])}</h2>
    <ul class="apps-sobre">{apps}</ul>
    <p>{t["contato"].format(raiz=raiz)}</p>
  </div>
</main>
<footer>
  <div class="wrap">
    <p>{_e(t["rodape"])}</p>
    <p><a href="{inicio}">{_e(t["voltar"])}</a> · <a href="https://www.instagram.com/iluminarapps/" target="_blank" rel="noopener">Instagram</a></p>
  </div>
</footer>
</body>
</html>
"""


def urls():
    return [(url("pt"), url("en"))]


def gerar():
    for lang, t in TEXTOS.items():
        destino = RAIZ / t["pasta"] / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(lang), encoding="utf-8")
