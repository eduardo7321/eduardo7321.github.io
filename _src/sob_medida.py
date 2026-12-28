"""Pagina de jogos e apps sob encomenda: /sob-medida/ (pt) e /en/custom/ (en).   Chamado pelo gerar.py.

Pedido do Eduardo em 21/12/2026: "qualquer jogo e app sob encomenda". Regras:
- sem preco na pagina (cada projeto e orcado);
- sem dizer que e empresa registrada (a Iluminar Apps ainda nao tem CNPJ), como na pagina Sobre;
- contato pelo formulario (web3forms, a mesma chave do "Fale com a gente") ou por contato@iluminarapps.com.
Fora do sitemap ate 26/12: os PRs dos artigos (#15-#19) regeneram o sitemap.xml e entrariam em conflito.
"""
import html
import json
import pathlib

import paginas_apps

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
URL = "https://iluminarapps.com/"
EMAIL = "contato@iluminarapps.com"
CHAVE_FORM = "05b9c1f4-1745-42df-a26c-b01f97ce2084"
PLAY = "https://play.google.com/store/apps/details?id="
WEB = {"orbita": "https://orbita.iluminarapps.com/", "laboratorio-de-fotons": "https://fotons.iluminarapps.com/",
       "laboratorio-periodico": "https://periodico.iluminarapps.com/"}

SITES = {  # os tres sites da Iluminar Apps (pedido de 21/12/2026): ia, software e acoes
    "ia": {"url": "https://ia.iluminarapps.com/", "icone": "ia-icone.svg"},
    "software": {"url": "https://software.iluminarapps.com/", "icone": "software-icone.svg"},
    "acoes": {"url": "https://acoes.iluminarapps.com/", "icone": "acoes-icone.svg"},
}

TEXTOS = {
    "pt": {
        "pasta": "sob-medida", "html_lang": "pt-BR", "inicio": "Início",
        "title": "Jogos e apps sob medida | Iluminar Apps",
        "desc": "Precisa de um jogo ou de um aplicativo? A Iluminar Apps desenvolve sob encomenda, para Android "
                "e navegador. Conte sua ideia e receba um orçamento.",
        "h1": "Jogos e apps sob medida",
        "lead": "Tem uma ideia de jogo ou de aplicativo? A gente desenvolve sob encomenda, para Android e para o "
                "navegador, da primeira conversa até a publicação.",
        "cta": "Pedir um orçamento",
        "faz_h": "O que dá para fazer",
        "faz": [
            ("Jogos para celular e navegador", "Jogos 2D para Android e para rodar no navegador, sem instalar "
             "nada: basta mandar o link."),
            ("Jogos educativos", "Para escolas, cursos, museus e professores. O conteúdo é conferido, como nos "
             "nossos jogos de física e química."),
            ("Jogos para marcas e eventos", "Um jogo curto para uma campanha, um estande, uma feira ou um "
             "treinamento da equipe."),
            ("Aplicativos", "Apps de consulta e de conteúdo, que funcionam sem internet, como a Harpa Cristã."),
        ],
        "port_h": "O que já fizemos",
        "port_p": "Quatro apps publicados na Google Play, três deles também jogáveis no navegador, e três sites:",
        "play": "Google Play", "web": "Jogar no navegador", "abrir": "Abrir o site",
        "sites": {
            "ia": ("IA na prática", "Curso grátis de IA, da estatística aos LLMs, com Python corrigido na hora."),
            "software": ("Engenharia de software", "Curso grátis de SQL, Git, Docker, APIs e algoritmos, com "
                         "exercícios no navegador."),
            "acoes": ("Iluminar Ações", "Probabilidades para ações da B3, com estatística, backtest e Monte "
                      "Carlo."),
        },
        "port": {
            "orbita": "Mecânica orbital com a gravidade real da Terra.",
            "laboratorio-de-fotons": "Quebra-cabeças com física quântica de verdade.",
            "laboratorio-periodico": "RPG de química com a tabela periódica.",
            "harpa-crista": "Os 640 hinos, sem internet e sem cadastro.",
        },
        "como_h": "Como funciona",
        "como": [
            ("Você conta a ideia", "Pelo formulário abaixo, com o que tiver: um rascunho, uma referência, um "
             "prazo."),
            ("Orçamento sem compromisso", "A gente responde com o que será feito, em quanto tempo e por quanto. "
             "Nada é cobrado antes de você aprovar."),
            ("Entregas em etapas", "Você testa versões jogáveis durante o projeto, não só no final."),
            ("Publicação", "Se quiser, o app vai para a Google Play ou para um endereço na internet."),
        ],
        "quem": "Os projetos são feitos por Eduardo Silva, engenheiro de software e engenheiro mecânico, o mesmo "
                "dos jogos acima. Conheça a história na página <a href=\"{raiz}sobre/\">Sobre</a>.",
        "form_h": "Conte sua ideia",
        "form_p": "A resposta chega no e-mail que você informar. Prefere escrever direto? "
                  "<a href=\"mailto:{email}\">{email}</a>",
        "f_nome": "Nome", "f_email": "E-mail", "f_tipo": "O que você precisa",
        "tipos": ["Jogo para celular", "Jogo para navegador", "Jogo educativo", "Jogo para marca ou evento",
                  "Aplicativo", "Ainda não sei"],
        "f_prazo": "Prazo desejado (opcional)", "f_msg": "Sua ideia", "f_hp": "Não preencha",
        "f_btn": "Pedir orçamento",
        "js_assunto": "Sob medida: ", "js_enviando": "Enviando...",
        "js_ok": "Mensagem enviada. Respondemos no seu e-mail.",
        "js_err": "A mensagem não foi enviada. Confira a internet ou escreva para " + EMAIL + ".",
        "rodape": "Jogos para aprender, feitos no Brasil por Eduardo Silva.",
        "voltar": "Todos os jogos e apps",
        "outra": ("en", "../en/custom/"),
        "pasta_apps": "",
    },
    "en": {
        "pasta": "en/custom", "html_lang": "en", "inicio": "Home",
        "title": "Custom games and apps | Iluminar Apps",
        "desc": "Need a game or an app? Iluminar Apps builds them to order, for Android and the web. Tell us "
                "your idea and get a quote.",
        "h1": "Custom games and apps",
        "lead": "Have an idea for a game or an app? We build it to order, for Android and the web browser, from "
                "the first conversation to release.",
        "cta": "Ask for a quote",
        "faz_h": "What we can build",
        "faz": [
            ("Mobile and web games", "2D games for Android and for the web browser, with nothing to install: "
             "just share the link."),
            ("Educational games", "For schools, courses, museums and teachers. The content is checked, as in our "
             "physics and chemistry games."),
            ("Games for brands and events", "A short game for a campaign, a booth, a fair or a team training."),
            ("Apps", "Reference and content apps that work offline, like the Harpa Cristã."),
        ],
        "port_h": "What we have built",
        "port_p": "Four apps on Google Play, three of them also playable in the browser, and three websites:",
        "play": "Google Play", "web": "Play in the browser", "abrir": "Open the site",
        "sites": {
            "ia": ("IA na prática", "Free AI course (in Portuguese), from statistics to LLMs, with Python "
                   "graded instantly."),
            "software": ("Engenharia de software", "Free software engineering course (in Portuguese): SQL, Git, "
                         "Docker, APIs and algorithms."),
            "acoes": ("Iluminar Ações", "Odds for Brazilian stocks, with statistics, backtesting and Monte "
                      "Carlo (in Portuguese)."),
        },
        "port": {
            "orbita": "Orbital mechanics with Earth's real gravity.",
            "laboratorio-de-fotons": "Puzzles with real quantum physics.",
            "laboratorio-periodico": "Chemistry RPG with the periodic table.",
            "harpa-crista": "640 Portuguese hymns, offline and with no sign-up.",
        },
        "como_h": "How it works",
        "como": [
            ("Tell us your idea", "Use the form below and send whatever you have: a sketch, a reference, a "
             "deadline."),
            ("Free quote", "We reply with what will be built, how long it takes and what it costs. Nothing is "
             "charged before you approve."),
            ("Delivered in stages", "You test playable versions during the project, not only at the end."),
            ("Release", "If you want, the app goes to Google Play or to a web address."),
        ],
        "quem": "Projects are built by Eduardo Silva, a software engineer and mechanical engineer, the person "
                "behind the games above. Read the story on the <a href=\"{raiz}en/about/\">About</a> page.",
        "form_h": "Tell us your idea",
        "form_p": "We reply to the email you give us. Prefer to write directly? "
                  "<a href=\"mailto:{email}\">{email}</a>",
        "f_nome": "Name", "f_email": "Email", "f_tipo": "What you need",
        "tipos": ["Mobile game", "Web game", "Educational game", "Game for a brand or event", "App",
                  "Not sure yet"],
        "f_prazo": "Desired deadline (optional)", "f_msg": "Your idea", "f_hp": "Do not fill in",
        "f_btn": "Ask for a quote",
        "js_assunto": "Custom (EN): ", "js_enviando": "Sending...",
        "js_ok": "Message sent. We'll reply to your email.",
        "js_err": "The message was not sent. Check your connection or write to " + EMAIL + ".",
        "rodape": "Games for learning, made in Brazil by Eduardo Silva.",
        "voltar": "All games and apps",
        "outra": ("pt", "../../sob-medida/"),
        "pasta_apps": "en/",
    },
}

CSS = """
  .sob { max-width: 920px; padding-top: 40px; }
  .sob h1 { font-size: clamp(2.2rem, 5vw, 3.4rem); font-weight: 800; letter-spacing: -0.015em; }
  .sob .lead { font-size: 1.25rem; color: var(--ink-soft); margin: 14px 0 26px; max-width: 680px; }
  .sob h2 { font-size: clamp(1.5rem, 3vw, 2rem); font-weight: 800; margin: 56px 0 14px; }
  .sob p { color: #2b3856; }
  .faz { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; padding: 0; margin: 0; list-style: none; }
  .faz li { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 18px 20px; }
  .faz h3 { font-size: 1.15rem; font-weight: 800; margin-bottom: 6px; }
  .faz p { margin: 0; color: var(--ink-soft); }
  .port { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; padding: 0; margin: 0; list-style: none; }
  .port li { display: grid; grid-template-columns: 56px 1fr; gap: 14px; align-items: start; padding: 16px; border: 1px solid var(--line); border-radius: 16px; background: #fff; }
  .port img { width: 56px; height: 56px; border-radius: 14px; }
  .port strong { display: block; font-size: 1.05rem; }
  .port span { display: block; color: var(--ink-soft); font-size: 0.98rem; margin: 2px 0 6px; }
  .port a { font-weight: 700; font-size: 0.95rem; margin-right: 14px; }
  .como { counter-reset: passo; padding: 0; margin: 0; list-style: none; display: grid; gap: 12px; }
  .como li { counter-increment: passo; display: grid; grid-template-columns: 44px 1fr; gap: 14px; align-items: start; }
  .como li::before { content: counter(passo); display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--gold); color: #1d1500; font-weight: 800; font-family: var(--display); font-size: 1.2rem; }
  .como h3 { font-size: 1.1rem; font-weight: 800; margin: 8px 0 2px; }
  .como p { margin: 0; color: var(--ink-soft); }
  .pedido { margin-top: 56px; padding: 32px; border: 1px solid var(--line); border-radius: 18px; background: #fff; }
  .pedido h2 { margin-top: 0; }
  .pedido form { display: grid; grid-template-columns: 1fr 1fr; gap: 16px 18px; margin-top: 18px; }
  .pedido .full { grid-column: 1 / -1; }
  .pedido label { display: block; font-weight: 700; font-size: 0.95rem; margin-bottom: 6px; }
  .pedido input, .pedido select, .pedido textarea { width: 100%; box-sizing: border-box; font: inherit; font-size: 1rem; color: var(--ink); background: var(--paper); border: 1px solid #b9c4d8; border-radius: 10px; padding: 11px 13px; }
  .pedido textarea { min-height: 150px; resize: vertical; }
  .pedido input:focus-visible, .pedido select:focus-visible, .pedido textarea:focus-visible { outline: 3px solid var(--gold); outline-offset: 1px; border-color: var(--ink); }
  .pedido button { border: 0; cursor: pointer; font-family: inherit; justify-self: start; background: var(--ink); color: #fff; }
  .pedido button:hover { background: #22325a; }
  .pedido button[disabled] { opacity: 0.6; cursor: wait; }
  .pedido .hp { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
  .pedido .status { margin: 0; align-self: center; font-weight: 700; }
  .pedido .status.ok { color: #1d6b3a; }
  .pedido .status.err { color: #a12a2a; }
  @media (max-width: 560px) {
    .faz, .port, .pedido form { grid-template-columns: minmax(0, 1fr); }
    .pedido { padding: 22px; }
  }
"""


def _e(t):
    return html.escape(t, quote=True)


def url(lang):
    return URL + TEXTOS[lang]["pasta"] + "/"


def urls():
    return [(url("pt"), url("en"))]


def _form(t):
    tipos = "".join(f"<option>{_e(o)}</option>" for o in t["tipos"])
    js = {k: json.dumps(t[k], ensure_ascii=False) for k in ("js_assunto", "js_enviando", "js_ok", "js_err")}
    return f"""<form id="form-pedido" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="{CHAVE_FORM}">
        <input type="hidden" name="from_name" value="Site Iluminar Apps">
        <input type="hidden" name="subject" value="{_e(t["js_assunto"])}">
        <div class="hp" aria-hidden="true"><label for="p-botcheck">{_e(t["f_hp"])}</label><input type="checkbox" id="p-botcheck" name="botcheck" tabindex="-1" autocomplete="off"></div>
        <div><label for="p-nome">{_e(t["f_nome"])}</label><input id="p-nome" name="nome" type="text" autocomplete="name" required maxlength="100"></div>
        <div><label for="p-email">{_e(t["f_email"])}</label><input id="p-email" name="email" type="email" autocomplete="email" required maxlength="150"></div>
        <div><label for="p-tipo">{_e(t["f_tipo"])}</label><select id="p-tipo" name="tipo">{tipos}</select></div>
        <div><label for="p-prazo">{_e(t["f_prazo"])}</label><input id="p-prazo" name="prazo" type="text" maxlength="100"></div>
        <div class="full"><label for="p-msg">{_e(t["f_msg"])}</label><textarea id="p-msg" name="mensagem" required maxlength="4000"></textarea></div>
        <button class="btn" type="submit">{_e(t["f_btn"])}</button>
        <p class="status" id="p-status" role="status" aria-live="polite"></p>
      </form>
<script>
(function () {{
  var form = document.getElementById("form-pedido");
  var status = document.getElementById("p-status");
  var button = form.querySelector("button");
  form.addEventListener("submit", function (ev) {{
    ev.preventDefault();
    if (form.botcheck.checked) return;
    var data = new FormData(form);
    data.set("subject", {js["js_assunto"]} + form.tipo.value + " (" + form.nome.value + ")");
    button.disabled = true;
    status.className = "status";
    status.textContent = {js["js_enviando"]};
    fetch(form.action, {{ method: "POST", headers: {{ Accept: "application/json" }}, body: data }})
      .then(function (r) {{ return r.json(); }})
      .then(function (res) {{
        if (!res.success) throw new Error(res.message || "falha");
        form.reset();
        status.className = "status ok";
        status.textContent = {js["js_ok"]};
      }})
      .catch(function () {{
        status.className = "status err";
        status.textContent = {js["js_err"]};
      }})
      .finally(function () {{ button.disabled = false; }});
  }});
}})();
</script>"""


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
        {"@type": "WebPage", "url": url(lang), "name": t["title"], "inLanguage": t["html_lang"],
         "about": {"@id": URL + "#org"}},
        {"@type": "Organization", "@id": URL + "#org", "name": "Iluminar Apps", "url": URL, "email": EMAIL,
         "logo": URL + "img/marca-simbolo.png", "sameAs": ["https://www.instagram.com/iluminarapps/"]},
    ]}
    faz = "".join(f"<li><h3>{_e(n)}</h3><p>{_e(d)}</p></li>" for n, d in t["faz"])
    port = ""
    for s, a in paginas_apps.APPS.items():
        links = f'<a href="{PLAY}{a["pacote"]}" rel="noopener">{_e(t["play"])}</a>'
        if s in WEB:
            links += f'<a href="{WEB[s]}" rel="noopener">{_e(t["web"])}</a>'
        port += (f'<li><img src="{raiz}img/{a["icone"]}" alt="" width="192" height="192" loading="lazy">'
                 f'<div><strong><a href="{raiz}{t["pasta_apps"]}{s}/">{_e(a[lang]["nome"])}</a></strong>'
                 f'<span>{_e(t["port"][s])}</span>{links}</div></li>')
    for s, d in SITES.items():
        nome, texto = t["sites"][s]
        port += (f'<li><img src="{raiz}img/{d["icone"]}" alt="" width="56" height="56" loading="lazy">'
                 f'<div><strong><a href="{d["url"]}" rel="noopener">{_e(nome)}</a></strong>'
                 f'<span>{_e(texto)}</span><a href="{d["url"]}" rel="noopener">{_e(t["abrir"])}</a></div></li>')
    como = "".join(f"<li><div><h3>{_e(n)}</h3><p>{_e(d)}</p></div></li>" for n, d in t["como"])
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
  <div class="wrap sob">
    <h1>{_e(t["h1"])}</h1>
    <p class="lead">{_e(t["lead"])}</p>
    <a class="btn btn-gold" href="#pedido">{_e(t["cta"])}</a>
    <h2>{_e(t["faz_h"])}</h2>
    <ul class="faz">{faz}</ul>
    <h2>{_e(t["port_h"])}</h2>
    <p>{_e(t["port_p"])}</p>
    <ul class="port">{port}</ul>
    <h2>{_e(t["como_h"])}</h2>
    <ol class="como">{como}</ol>
    <p>{t["quem"].format(raiz=raiz)}</p>
    <section class="pedido" id="pedido" aria-labelledby="t-pedido">
      <h2 id="t-pedido">{_e(t["form_h"])}</h2>
      <p>{t["form_p"].format(email=EMAIL)}</p>
      {_form(t)}
    </section>
  </div>
</main>
<footer>
  <div class="wrap">
    <p>{_e(t["rodape"])}</p>
    <p><a href="{inicio}">{_e(t["voltar"])}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="https://www.instagram.com/iluminarapps/" target="_blank" rel="noopener">Instagram</a></p>
  </div>
</footer>
</body>
</html>
"""


def gerar():
    for lang, t in TEXTOS.items():
        destino = RAIZ / t["pasta"] / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(lang), encoding="utf-8")
