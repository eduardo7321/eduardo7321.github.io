"""Testes do site bilingue.   python3 _src/test_site.py"""
import json
import pathlib
import re
import subprocess
import sys
import unittest
from html import escape as html_escape

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
sys.path.insert(0, str(SRC))


class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.en = (RAIZ / "en/index.html").read_text(encoding="utf-8")

    def test_sem_chave_faltando(self):
        pt = json.loads((SRC / "textos/pt.json").read_text(encoding="utf-8"))
        en = json.loads((SRC / "textos/en.json").read_text(encoding="utf-8"))
        self.assertEqual(set(pt), set(en))
        for html in (self.pt, self.en):
            self.assertNotIn("{{", html)

    def test_so_a_harpa_diz_sem_anuncios(self):
        # Fotons, Orbita e Periodico tem (ou vao ter) anuncio; so a Harpa e livre deles.
        for chave, txt in json.loads((SRC / "textos/pt.json").read_text(encoding="utf-8")).items():
            if "sem anúncio" in txt.lower() or "não tem anúncio" in txt.lower():
                self.assertTrue(chave.startswith("harpa"), chave)
        for chave, txt in json.loads((SRC / "textos/en.json").read_text(encoding="utf-8")).items():
            if "no ads" in txt.lower():
                self.assertTrue(chave.startswith("harpa"), chave)

    POLITICAS = {
        "orbita-privacidade": "com.eduardo.orbita",
        "laboratorio-de-fotons-privacidade": "com.eduardo.laboratoriodefotons",
        "harpa-crista-privacidade": "com.eduardo.harpacrista",
        "laboratorio-periodico-privacidade": "com.eduardo.laboratorioperiodico",
    }

    def test_politicas_no_site(self):
        for pasta, pacote in self.POLITICAS.items():
            html = (RAIZ / pasta / "index.html").read_text(encoding="utf-8")
            self.assertIn(pacote, html, pasta)
            self.assertIn("<h1", html)
            self.assertIn('href="../"', html)          # volta para o site
            self.assertNotIn("**", html, pasta)        # markdown convertido
            self.assertNotIn("{{", html)
            for lang_html in (self.pt, self.en):      # rodape liga todas, sem dominio fixo
                self.assertIn(f'href="{"../" if lang_html is self.en else ""}{pasta}/"', lang_html)
        for pasta in self.POLITICAS:              # todas em portugues e ingles
            h = (RAIZ / pasta / "index.html").read_text(encoding="utf-8")
            self.assertIn("English version below", h, pasta)
            self.assertIn("Privacy policy", h, pasta)
        harpa = (RAIZ / "harpa-crista-privacidade/index.html").read_text(encoding="utf-8")
        self.assertIn("Não há anúncios", harpa)
        per = (RAIZ / "laboratorio-periodico-privacidade/index.html").read_text(encoding="utf-8")
        self.assertIn("AdMob", per)
        self.assertIn("13 anos", per)
        self.assertNotIn("eduardo7321.github.io", (SRC / "molde.html").read_text(encoding="utf-8"))

    def test_markdown_da_politica(self):
        import politica
        h = politica.md_para_html("# T\n\nUm **b** e `c` em https://x.org/a\n\n- um\n  - dois\n- tres\n\n---\n\n## S")
        self.assertIn("<h1>T</h1>", h)
        self.assertIn("<strong>b</strong>", h)
        self.assertIn("<code>c</code>", h)
        self.assertIn('<a href="https://x.org/a">https://x.org/a</a>', h)
        self.assertIn("<li>um<ul><li>dois</li></ul></li>", h)
        self.assertIn("<hr>", h)
        self.assertIn("<h2>S</h2>", h)

    def test_dominio_proprio(self):
        self.assertEqual((RAIZ / "CNAME").read_text().strip(), "iluminarapps.com")
        for html in (self.pt, self.en):
            self.assertIn('content="https://iluminarapps.com/img/orbita-destaque.jpg"', html)

    def test_idioma_da_pagina(self):
        self.assertIn('<html lang="pt-BR">', self.pt)
        self.assertIn('<html lang="en">', self.en)
        self.assertIn("orbita-pt-16x9.mp4", self.pt)
        self.assertIn("orbita-en-16x9.mp4", self.en)
        self.assertNotIn("Jogos que ensinam", self.en)

    def test_video_fotons(self):
        for lang, html in (("pt", self.pt), ("en", self.en)):
            fotons = html[html.index('class="game fotons"'):]
            fotons = fotons[:fotons.index("</section>")]
            self.assertIn(f"video/laboratorio-de-fotons-{lang}-16x9.mp4", fotons)
            self.assertIn(f"video/poster-fotons-{lang}-16x9.jpg", fotons)
            self.assertLess(fotons.index("<video"), fotons.index('class="shots"'))
        self.assertIn('aria-label="Vídeo do Laboratório de Fótons, 1 minuto e 31 segundos"', self.pt)
        self.assertIn('aria-label="Photon Lab video, 1 minute and 29 seconds"', self.en)

    def test_video_harpa(self):
        for lang, html in (("pt", self.pt), ("en", self.en)):
            harpa = html[html.index('class="game harpa"'):]
            harpa = harpa[:harpa.index("</section>")]
            self.assertIn(f"video/harpa-crista-{lang}-16x9.mp4", harpa)
            self.assertIn(f"video/poster-harpa-{lang}-16x9.jpg", harpa)
        self.assertIn('aria-label="Vídeo da Harpa Cristã, 1 minuto e 25 segundos"', self.pt)
        self.assertIn('aria-label="Harpa Cristã video, 1 minute and 29 seconds"', self.en)

    def test_apoio_pix(self):
        import gerar
        pix = gerar.PIX
        self.assertTrue(pix.startswith("000201") and "BR.GOV.BCB.PIX" in pix)
        self.assertEqual(gerar.crc_pix(pix[:-4]), pix[-4:])
        self.assertNotIn("5406", pix.split("5303986")[1][:4])   # sem valor fixo
        apoio = self.pt[self.pt.index('id="apoie"'):]
        apoio = apoio[:apoio.index("</section>")]
        self.assertIn(pix, apoio)
        self.assertIn('src="img/pix-qr.svg"', apoio)
        self.assertIn("Copiar código Pix", apoio)
        self.assertTrue((RAIZ / "img/pix-qr.svg").exists())
        nav = self.pt[self.pt.index("<nav"):self.pt.index("</nav>")]
        self.assertLess(nav.index('href="#fale"'), nav.index('<a href="#apoie">Apoie</a>'))
        self.assertNotIn("BR.GOV.BCB.PIX", self.en)
        self.assertNotIn("ko-fi.com", self.pt)   # no Brasil, so Pix

    def test_apoio_kofi_no_ingles(self):
        apoio = self.en[self.en.index('id="support"'):]
        apoio = apoio[:apoio.index("</section>")]
        self.assertIn('href="https://ko-fi.com/iluminarapps"', apoio)
        self.assertIn("Support on Ko-fi", apoio)
        self.assertIn('rel="noopener"', apoio)
        nav = self.en[self.en.index("<nav"):self.en.index("</nav>")]
        self.assertLess(nav.index('href="#fale"'),
                        nav.index('<a href="#support">Support</a>'))

    def test_video_periodico(self):
        for lang, html in (("pt", self.pt), ("en", self.en)):
            secao = html[html.index('class="game periodico"'):]
            secao = secao[:secao.index("</section>")]
            self.assertIn(f"video/laboratorio-periodico-{lang}-16x9.mp4", secao)
            self.assertIn(f"video/poster-periodico-{lang}-16x9.jpg", secao)
            self.assertLess(secao.index("<video"), secao.index('class="shots"'))
        self.assertIn('aria-label="Vídeo do Laboratório Periódico, 1 minuto e 35 segundos"', self.pt)
        self.assertIn('aria-label="Laboratório Periódico video, 1 minute and 36 seconds"', self.en)

    def test_politica_da_harpa_e_a_do_site(self):
        for html in (self.pt, self.en):
            self.assertNotIn("github.com/eduardo7321/harpa-crista-app", html)
            self.assertIn('harpa-crista-privacidade/"', html)

    def test_rodape_sem_o_youtube(self):
        # Canal encerrado pelo Google em 26/11/2026 (recurso pendente): o link
        # levaria a uma pagina de erro. Volta quando o canal voltar (b47bfe2).
        for lang, html in (("pt", self.pt), ("en", self.en)):
            rodape = html[html.index("<footer"):html.index("</footer>")]
            self.assertNotIn("youtube.com", rodape, lang)

    def test_nenhuma_pagina_cita_o_instagram(self):
        # a conta @iluminarapps foi desabilitada pelo Instagram em 30/12/2026: link quebrado nao fica no site
        raiz = pathlib.Path(__file__).resolve().parent.parent
        for f in raiz.rglob("*.html"):
            if ".git" in f.parts or "_src" in f.parts:
                continue
            self.assertNotIn("instagram.com", f.read_text(encoding="utf-8").lower(), str(f))

    def test_iluminar_school(self):
        for lang, html in (("pt", self.pt), ("en", self.en)):
            secao = html[html.index('id="school"'):]
            secao = secao[:secao.index("</section>")]
            for sub in ("school", "ia", "software"):
                self.assertIn(f'href="https://{sub}.iluminarapps.com/"', secao, lang)
            self.assertIn(f"video/iluminar-school-{lang}-16x9.mp4", secao)
            self.assertIn(f"video/poster-school-{lang}-16x9.jpg", secao)
            self.assertNotIn("anúncio", secao.lower())
            nav = html[html.index("<nav"):html.index("</nav>")]
            self.assertIn('href="#school"', nav)
            # depois dos jogos e antes da parte dos professores
            self.assertLess(html.index('class="game periodico"'), html.index('id="school"'))
            self.assertLess(html.index('id="school"'), html.index('id="professores"'))
        self.assertIn('aria-label="Vídeo da Iluminar School, 1 minuto e 3 segundos"', self.pt)
        self.assertIn('aria-label="Iluminar School video, 1 minute and 2 seconds"', self.en)
        self.assertIn("in Portuguese", self.en[self.en.index('id="school"'):])

    def test_hreflang(self):
        for html in (self.pt, self.en):
            self.assertIn('hreflang="pt-BR" href="https://iluminarapps.com/"', html)
            self.assertIn('hreflang="en" href="https://iluminarapps.com/en/"', html)
            self.assertIn('hreflang="x-default" href="https://iluminarapps.com/en/"', html)

    def test_caminhos_relativos_existem(self):
        for nome, html, base in (("pt", self.pt, RAIZ), ("en", self.en, RAIZ / "en")):
            for ref in re.findall(r'(?:src|poster|href)="((?:\.\./)?(?:img|video)/[^"]+)"', html):
                self.assertTrue((base / ref).resolve().exists(), f"{nome}: {ref}")

    def _node(self, codigo):
        js = (SRC / "idioma.js").read_text(encoding="utf-8")
        out = subprocess.run(["node", "-e", js + "\n" + codigo], capture_output=True, text=True, check=True)
        return out.stdout.strip()

    def test_redirect_logic(self):
        casos = [
            (["pt-PT"], None, "/", "null"),
            (["pt"], None, "/", "null"),
            (["pt-AO"], None, "/", "null"),
            (["es"], None, "/", "/en/"),
            (["fr-FR"], None, "/", "/en/"),
            (["pt-BR"], "en", "/", "/en/"),
            (["es"], None, "/en/", "null"),
            (["en"], "pt", "/en/", "/"),
            (["en"], "en", "/en/", "null"),
            (["pt-BR"], "pt", "/", "null"),
            ([], None, "/", "/en/"),
        ]
        for langs, salvo, caminho, esperado in casos:
            r = self._node(f"console.log(String(escolherIdioma({json.dumps(langs)}, {json.dumps(salvo)}, {json.dumps(caminho)})))")
            self.assertEqual(r, esperado, (langs, salvo, caminho))

    def _pagina(self, idioma, caminho, busca, storage_lanca):
        """Roda o idioma.js como no navegador; devolve para onde redirecionou."""
        js = (SRC / "idioma.js").read_text(encoding="utf-8")
        ambiente = (
            "var destino = null;"
            "var location = {protocol: 'https:', pathname: %s, search: %s, hash: '',"
            " replace: function (u) { destino = u; }};"
            "var navigator = {userAgent: 'Mozilla/5.0', languages: [%s]};"
            "var window = {};"
            "Object.defineProperty(window, 'localStorage', {get: function () {"
            "  if (%s) throw new Error('SecurityError'); return {getItem: function () { return null; }};"
            "}});"
        ) % (json.dumps(caminho), json.dumps(busca), json.dumps(idioma), "true" if storage_lanca else "false")
        # Dentro de uma funcao: o Node tem um `navigator` global que nao aceita troca.
        codigo = "(function () {" + ambiente + js + "\nconsole.log(String(destino)); })()"
        out = subprocess.run(["node", "-e", codigo],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        return out.stdout.strip()

    def test_storage_bloqueado_no_navegador(self):
        # Ler window.localStorage lanca: a pagina nao quebra e segue o aparelho.
        self.assertEqual(self._pagina("en-US", "/", "", True), "/en/")
        self.assertEqual(self._pagina("pt-BR", "/", "", True), "null")

    def test_botao_pt_sem_storage(self):
        # Aparelho em ingles, storage bloqueado, clicou PT: fica no portugues.
        self.assertEqual(self._pagina("en-US", "/", "?lang=pt", True), "null")
        self.assertEqual(self._pagina("pt-BR", "/en/", "?lang=en", True), "null")

    def test_links_carregam_escolha(self):
        self.assertIn('href="./?lang=pt"', self.pt)
        self.assertIn('href="en/?lang=en"', self.pt)
        self.assertIn('href="../?lang=pt"', self.en)

    def test_storage_bloqueado(self):
        r = self._node('var s={getItem:function(){throw new Error("bloqueado")}};'
                       'console.log(String(lerSalvo(s)))')
        self.assertEqual(r, "null")


class Busca(unittest.TestCase):
    """O que ajuda o Google a achar e entender o site (12/12/2026)."""
    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.en = (RAIZ / "en/index.html").read_text(encoding="utf-8")

    def _ld(self, html):
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        self.assertIsNotNone(m)
        return json.loads(m.group(1))

    def test_dados_estruturados_com_os_quatro_apps(self):
        for html in (self.pt, self.en):
            ld = self._ld(html)
            apps = [n for n in ld["@graph"] if n["@type"] == "MobileApplication"]
            pacotes = {a["url"].split("id=")[1] for a in apps}
            self.assertEqual(pacotes, {"com.eduardo.orbita", "com.eduardo.laboratoriodefotons",
                                       "com.eduardo.laboratorioperiodico", "com.eduardo.harpacrista"})
            for a in apps:
                self.assertEqual(a["offers"]["price"], "0")
                self.assertNotIn("aggregateRating", a)   # nota inventada e proibida
            org = [n for n in ld["@graph"] if n["@type"] == "Organization"][0]
            self.assertNotIn("sameAs", org)

    def test_descricao_cita_harpa_e_school(self):
        for html, curso in ((self.pt, "cursos"), (self.en, "courses")):
            desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
            self.assertIn("Harpa Cristã", desc)
            self.assertIn(curso, desc)
            self.assertLessEqual(len(desc), 170)

    def test_sitemap_e_robots(self):
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        for u in ("https://iluminarapps.com/", "https://iluminarapps.com/en/"):
            self.assertIn(f"<loc>{u}</loc>", mapa)
        robots = (RAIZ / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://iluminarapps.com/sitemap.xml", robots)
        self.assertNotIn("Disallow: /\n", robots)


class PaginasDosApps(unittest.TestCase):
    """Uma pagina por app, em pt e en, para a busca do Google (12/12/2026)."""
    SLUGS = {"orbita": "com.eduardo.orbita", "laboratorio-de-fotons": "com.eduardo.laboratoriodefotons",
             "laboratorio-periodico": "com.eduardo.laboratorioperiodico", "harpa-crista": "com.eduardo.harpacrista"}

    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.en = (RAIZ / "en/index.html").read_text(encoding="utf-8")

    def _pagina(self, lang, slug):
        pasta = RAIZ / ("en/" if lang == "en" else "") / slug
        return (pasta / "index.html").read_text(encoding="utf-8")

    def test_existe_uma_pagina_por_app_e_idioma(self):
        for slug, pacote in self.SLUGS.items():
            for lang in ("pt", "en"):
                h = self._pagina(lang, slug)
                self.assertIn(f"play.google.com/store/apps/details?id={pacote}", h, (lang, slug))
                self.assertEqual(len(re.findall(r"<h1", h)), 1, (lang, slug))
                self.assertNotIn("{{", h)
                self.assertIn(f'<link rel="canonical" href="https://iluminarapps.com/{"en/" if lang == "en" else ""}{slug}/">', h)
                self.assertIn(f'hreflang="pt-BR" href="https://iluminarapps.com/{slug}/"', h)
                self.assertIn(f'hreflang="en" href="https://iluminarapps.com/en/{slug}/"', h)
                self.assertIn(f'-privacidade/"', h)

    def test_titulo_e_descricao_proprios(self):
        titulos, descs = set(), set()
        for slug in self.SLUGS:
            for lang in ("pt", "en"):
                h = self._pagina(lang, slug)
                titulos.add(re.search(r"<title>(.*?)</title>", h).group(1))
                d = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
                self.assertLessEqual(len(d), 160, (lang, slug, len(d)))
                self.assertGreaterEqual(len(d), 70, (lang, slug))
                descs.add(d)
        self.assertEqual(len(titulos), 8)
        self.assertEqual(len(descs), 8)

    def test_texto_suficiente_para_a_busca(self):
        for slug in self.SLUGS:
            for lang in ("pt", "en"):
                h = self._pagina(lang, slug)
                corpo = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
                palavras = len(re.sub(r"<[^>]+>", " ", corpo).split())
                self.assertGreaterEqual(palavras, 300, (lang, slug, palavras))

    def test_dados_estruturados_do_app(self):
        for slug, pacote in self.SLUGS.items():
            for lang in ("pt", "en"):
                h = self._pagina(lang, slug)
                m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
                ld = json.loads(m.group(1))
                tipos = {n["@type"] for n in ld["@graph"]}
                self.assertIn("MobileApplication", tipos)
                self.assertIn("BreadcrumbList", tipos)
                app = [n for n in ld["@graph"] if n["@type"] == "MobileApplication"][0]
                self.assertTrue(app["url"].endswith(pacote))
                self.assertNotIn("aggregateRating", app)

    def test_so_a_harpa_diz_sem_anuncios(self):
        for slug in self.SLUGS:
            for lang in ("pt", "en"):
                t = re.sub(r"<[^>]+>", " ", self._pagina(lang, slug)).lower()
                diz = "sem anúncio" in t or "no ads" in t or "ad-free" in t
                self.assertEqual(diz, slug == "harpa-crista", (lang, slug))

    def test_caminhos_relativos_existem(self):
        for slug in self.SLUGS:
            for lang in ("pt", "en"):
                pasta = RAIZ / ("en/" if lang == "en" else "") / slug
                h = self._pagina(lang, slug)
                for ref in re.findall(r'(?:src|href|poster)="([^"#:?]+)"', h):
                    alvo = (pasta / ref).resolve()
                    if alvo.is_dir():
                        alvo = alvo / "index.html"
                    self.assertTrue(alvo.exists(), (lang, slug, ref))

    def test_inicio_liga_para_as_paginas(self):
        for slug in self.SLUGS:
            self.assertIn(f'href="{slug}/"', self.pt)
            self.assertIn(f'href="{slug}/"', self.en)

    def test_paginas_no_sitemap(self):
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        for slug in self.SLUGS:
            self.assertIn(f"<loc>https://iluminarapps.com/{slug}/</loc>", mapa)
            self.assertIn(f"<loc>https://iluminarapps.com/en/{slug}/</loc>", mapa)


class Artigos(unittest.TestCase):
    """Secao de artigos em portugues: /artigos/ e /artigos/<slug>/ (13/12/2026)."""
    @classmethod
    def setUpClass(cls):
        import gerar, artigos_gerar as artigos
        gerar.main()
        cls.lista = artigos.carregar()
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")

    def _html(self, slug):
        return (RAIZ / "artigos" / slug / "index.html").read_text(encoding="utf-8")

    def test_tem_artigo(self):
        self.assertGreaterEqual(len(self.lista), 1)

    def test_cabecalho_dos_artigos(self):
        import paginas_apps
        for a in self.lista:
            self.assertTrue(a["titulo"])
            self.assertLessEqual(len(a["descricao"]), 160, a["slug"])
            self.assertRegex(a["data"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertIn(a["app"], paginas_apps.APPS)

    def test_pagina_do_artigo(self):
        for a in self.lista:
            h = self._html(a["slug"])
            self.assertEqual(len(re.findall(r"<h1", h)), 1)
            self.assertIn(f'<link rel="canonical" href="https://iluminarapps.com/artigos/{a["slug"]}/">', h)
            self.assertIn(f'href="../../{a["app"]}/"', h)           # leva para a pagina do app
            self.assertNotIn("{{", h)
            self.assertNotIn("**", h)
            self.assertNotIn("](", h)                               # link markdown convertido
            self.assertNotIn("&lt;", h)                             # HTML escapado no meio do texto
            ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
            art = [n for n in ld["@graph"] if n["@type"] == "Article"][0]
            self.assertEqual(art["datePublished"], a["data"])
            self.assertEqual(art["author"]["name"], "Eduardo Silva")

    def test_tabela_vira_html(self):
        h = self._html(self.lista[-1]["slug"])
        self.assertIn("<table", h)
        self.assertNotIn("|---", h)

    def test_formula_vira_bloco(self):
        import artigos_gerar
        h = artigos_gerar.md_para_html("Texto.\n\n$$ <var>a</var> = <var>μ</var> / <var>r</var><sup>2</sup>\n\nMais.")
        self.assertIn('<div class="formula"><var>a</var> = <var>μ</var> / <var>r</var><sup>2</sup></div>', h)
        self.assertNotIn("$$", h)
        art = self._html(self.lista[0]["slug"])
        self.assertGreaterEqual(art.count('class="formula"'), 5)

    def test_imagem_vira_figura(self):
        import artigos_gerar
        h = artigos_gerar.md_para_html('![Órbita em espiral](img/artigos/x.svg "Legenda com *ênfase*")', raiz="../../")
        self.assertIn('<figure><img src="../../img/artigos/x.svg" alt="Órbita em espiral" loading="lazy">', h)
        self.assertIn("<figcaption>Legenda com <em>ênfase</em></figcaption></figure>", h)
        art = self._html(self.lista[0]["slug"])
        self.assertGreaterEqual(art.count("<figure>"), 2)

    def test_lista_de_artigos(self):
        h = (RAIZ / "artigos" / "index.html").read_text(encoding="utf-8")
        for a in self.lista:
            self.assertIn(f'href="{a["slug"]}/"', h)
        self.assertIn('<link rel="canonical" href="https://iluminarapps.com/artigos/">', h)

    def test_mais_novo_primeiro(self):
        datas = [a["data"] for a in self.lista]
        self.assertEqual(datas, sorted(datas))
        h = (RAIZ / "artigos" / "index.html").read_text(encoding="utf-8")
        pos = [h.index(f'href="{a["slug"]}/"') for a in self.lista]
        self.assertEqual(pos, sorted(pos, reverse=True))

    def test_inicio_e_sitemap(self):
        self.assertIn('href="artigos/"', self.pt)
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("<loc>https://iluminarapps.com/artigos/</loc>", mapa)
        for a in self.lista:
            self.assertIn(f"<loc>https://iluminarapps.com/artigos/{a['slug']}/</loc>", mapa)

    def test_caminhos_relativos_existem(self):
        for pasta in [RAIZ / "artigos"] + [RAIZ / "artigos" / a["slug"] for a in self.lista]:
            h = (pasta / "index.html").read_text(encoding="utf-8")
            for ref in re.findall(r'(?:src|href)="([^"#:?]+)"', h):
                alvo = (pasta / ref).resolve()
                if alvo.is_dir():
                    alvo = alvo / "index.html"
                self.assertTrue(alvo.exists(), (pasta, ref))


class SobreNos(unittest.TestCase):
    """Pagina Sobre (pt /sobre/, en /en/about/), 13/12/2026."""
    PAGINAS = {"pt": RAIZ / "sobre" / "index.html", "en": RAIZ / "en" / "about" / "index.html"}

    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.h = {l: p.read_text(encoding="utf-8") for l, p in cls.PAGINAS.items()}
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.en = (RAIZ / "en/index.html").read_text(encoding="utf-8")

    def test_secoes(self):
        for lang, titulos in (("pt", ["Nossa história", "Missão", "Valores", "Diferenciais", "Quem faz"]),
                              ("en", ["Our story", "Mission", "Values", "What makes us different", "Who makes it"])):
            for t in titulos:
                self.assertIn(f">{t}</h2>", self.h[lang], (lang, t))
            self.assertEqual(len(re.findall(r"<h1", self.h[lang])), 1)

    def test_nao_se_diz_empresa_registrada(self):
        for h in self.h.values():
            t = re.sub(r"<[^>]+>", " ", h).lower()
            for proibido in ("cnpj", "ltda", "empresa registrada", "registered company"):
                self.assertNotIn(proibido, t)

    def test_links_e_canonica(self):
        self.assertIn('<link rel="canonical" href="https://iluminarapps.com/sobre/">', self.h["pt"])
        self.assertIn('<link rel="canonical" href="https://iluminarapps.com/en/about/">', self.h["en"])
        for h in self.h.values():
            self.assertIn("https://www.linkedin.com/in/eduardojose184/", h)
            self.assertIn("http://lattes.cnpq.br/3546466947253424", h)
            self.assertNotIn("jsessionid", h)
        self.assertIn('href="sobre/"', self.pt)
        self.assertIn('href="about/"', self.en)
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("<loc>https://iluminarapps.com/sobre/</loc>", mapa)
        self.assertIn("<loc>https://iluminarapps.com/en/about/</loc>", mapa)

    def test_dados_estruturados(self):
        for h in self.h.values():
            ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
            tipos = {n["@type"] for n in ld["@graph"]}
            self.assertIn("AboutPage", tipos)
            pessoa = [n for n in ld["@graph"] if n["@type"] == "Person"][0]
            self.assertIn("https://www.linkedin.com/in/eduardojose184/", pessoa["sameAs"])

    def test_caminhos_relativos_existem(self):
        for lang, pagina in self.PAGINAS.items():
            for ref in re.findall(r'(?:src|href)="([^"#:?]+)"', self.h[lang]):
                alvo = (pagina.parent / ref).resolve()
                if alvo.is_dir():
                    alvo = alvo / "index.html"
                self.assertTrue(alvo.exists(), (lang, ref))


def _milhar(n):
    return f"{n:,}".replace(",", ".")


class CursosHarpaEArtigos(unittest.TestCase):
    """Paginas dos cursos, Harpa com secao propria e artigos nas paginas dos apps (13/12/2026)."""
    CURSOS = {"ia": ("ia", "https://ia.iluminarapps.com/"),
              "software": ("engenharia-de-software", "https://software.iluminarapps.com/")}

    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.dados = json.loads((SRC / "cursos.json").read_text(encoding="utf-8"))
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.en = (RAIZ / "en/index.html").read_text(encoding="utf-8")

    def _curso(self, slug):
        return (RAIZ / "cursos" / slug / "index.html").read_text(encoding="utf-8")

    def test_pagina_de_cada_curso(self):
        for chave, (slug, site) in self.CURSOS.items():
            h, d = self._curso(slug), self.dados[chave]
            self.assertEqual(len(re.findall(r"<h1", h)), 1)
            self.assertIn(f'<link rel="canonical" href="https://iluminarapps.com/cursos/{slug}/">', h)
            self.assertIn(f'href="{site}"', h)
            for n, nome in ((d["topicos"], "tópicos"), (d["exercicios"], "exercícios"), (d["questoes"], "questões")):
                self.assertIn(f"{_milhar(n)} {nome}", h, (slug, nome))
            for area in d["areas"]:
                self.assertIn(html_escape(area["nome"]), h, (slug, area["nome"]))
            ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
            curso = [n for n in ld["@graph"] if n["@type"] == "Course"][0]
            self.assertTrue(curso["isAccessibleForFree"])
            self.assertEqual(curso["provider"]["name"], "Iluminar Apps")

    def test_caminhos_dos_cursos(self):
        for slug, _ in self.CURSOS.values():
            pasta = RAIZ / "cursos" / slug
            for ref in re.findall(r'(?:src|href)="([^"#:?]+)"', self._curso(slug)):
                alvo = (pasta / ref).resolve()
                if alvo.is_dir():
                    alvo = alvo / "index.html"
                self.assertTrue(alvo.exists(), (slug, ref))

    def test_inicio_com_numeros_atuais_e_links_dos_cursos(self):
        for chave, (slug, _) in self.CURSOS.items():
            d = self.dados[chave]
            numeros = f"{d['topicos']} tópicos · {_milhar(d['exercicios'])} exercícios · {_milhar(d['questoes'])} questões"
            self.assertIn(numeros, self.pt)
            self.assertIn(f'href="cursos/{slug}/"', self.pt)
            self.assertIn(f'href="../cursos/{slug}/"', self.en)
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        for slug, _ in self.CURSOS.values():
            self.assertIn(f"<loc>https://iluminarapps.com/cursos/{slug}/</loc>", mapa)

    def test_harpa_com_secao_propria(self):
        for h in (self.pt, self.en):
            self.assertIn('<section class="game harpa"', h)
            sec = h[h.index('<section class="game harpa"'):]
            sec = sec[:sec.index("</section>")]
            self.assertIn("details?id=com.eduardo.harpacrista", sec)
            for img in ("harpa-home.jpg", "harpa-detail.jpg", "harpa-favorites.jpg"):
                self.assertIn(img, sec)
            self.assertIn("harpa-crista-", sec)                # video
            self.assertIn('href="harpa-crista/"', sec)        # pagina do app

    def test_artigos_na_pagina_do_app(self):
        import artigos_gerar
        for a in artigos_gerar.carregar():
            pt = (RAIZ / a["app"] / "index.html").read_text(encoding="utf-8")
            en = (RAIZ / "en" / a["app"] / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'href="../artigos/{a["slug"]}/"', pt)
            self.assertIn(f'href="../../artigos/{a["slug"]}/"', en)
        periodico = (RAIZ / "laboratorio-periodico" / "index.html").read_text(encoding="utf-8")
        tem = any(a["app"] == "laboratorio-periodico" for a in artigos_gerar.carregar())
        self.assertEqual("Artigos sobre" in periodico, tem)



class BarraNoCelular(unittest.TestCase):
    """No celular, uma barra fixa embaixo leva a Jogos, School, Artigos e Sobre em toda pagina."""

    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.paginas = sorted(p for p in RAIZ.rglob("index.html")
                             if "_src" not in p.parts and "video" not in p.parts
                             and not p.parent.name.endswith("-privacidade"))

    def _barra(self, p):
        h = p.read_text(encoding="utf-8")
        self.assertEqual(h.count('<nav class="barra"'), 1, p)
        return h.split('<nav class="barra"')[1].split("</nav>")[0]

    def test_toda_pagina_tem_uma_barra(self):
        self.assertGreater(len(self.paginas), 20)
        for p in self.paginas:
            self._barra(p)

    def test_links_da_barra_existem(self):
        for p in self.paginas:
            for href in re.findall(r'href="([^"]+)"', self._barra(p)):
                alvo = (p.parent / href.split("#")[0]).resolve()
                if alvo.is_dir():
                    alvo = alvo / "index.html"
                self.assertTrue(alvo.exists(), f"{p}: {href}")

    def test_rotulos_por_idioma(self):
        pt = self._barra(RAIZ / "index.html")
        for r in ("Jogos", "School", "Artigos", "Sobre", "Apoie"):
            self.assertIn(f">{r}<", pt)
        self.assertIn('href="#apoie"', pt)
        en = self._barra(RAIZ / "en/index.html")
        for r in ("Games", "School", "About", "Contact", "Support"):
            self.assertIn(f">{r}<", en)
        self.assertIn('href="../en/#support"', en)
        self.assertNotIn("artigos/", en)

    def test_marca_a_secao_atual(self):
        casos = {"artigos/index.html": "Artigos", "orbita/index.html": "Jogos", "sobre/index.html": "Sobre",
                 "cursos/ia/index.html": "School", "en/about/index.html": "About"}
        for arq, rotulo in casos.items():
            b = self._barra(RAIZ / arq)
            atual = re.findall(r'aria-current="page"[^>]*>.*?<span>([^<]+)</span>', b, re.S)
            self.assertEqual(atual, [rotulo], arq)

    def test_barra_so_aparece_no_celular(self):
        h = (RAIZ / "index.html").read_text(encoding="utf-8")
        self.assertIn(".barra { display: none; }", h)
        self.assertRegex(h, r"@media \(max-width: 560px\) \{[^}]*\.barra \{ display: grid;")


class SobMedida(unittest.TestCase):
    """Pagina de jogos e apps sob encomenda (21/12/2026): /sob-medida/ e /en/custom/."""
    PAGINAS = {"pt": RAIZ / "sob-medida/index.html", "en": RAIZ / "en/custom/index.html"}

    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()
        cls.h = {l: p.read_text(encoding="utf-8") for l, p in cls.PAGINAS.items()}
        cls.pt = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.en = (RAIZ / "en/index.html").read_text(encoding="utf-8")

    def test_titulo_e_canonica(self):
        self.assertIn("<h1>Jogos e apps sob medida</h1>", self.h["pt"])
        self.assertIn("<h1>Custom games and apps</h1>", self.h["en"])
        self.assertIn('<link rel="canonical" href="https://iluminarapps.com/sob-medida/">', self.h["pt"])
        self.assertIn('<link rel="canonical" href="https://iluminarapps.com/en/custom/">', self.h["en"])
        for h in self.h.values():
            self.assertEqual(len(re.findall(r"<h1", h)), 1)

    def test_no_sitemap_com_as_duas_linguas(self):
        mapa = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("<loc>https://iluminarapps.com/sob-medida/</loc>", mapa)
        self.assertIn("<loc>https://iluminarapps.com/en/custom/</loc>", mapa)

    def test_formulario_proprio(self):
        for h in self.h.values():
            self.assertIn('action="https://api.web3forms.com/submit"', h)
            self.assertIn('name="access_key" value="05b9c1f4-1745-42df-a26c-b01f97ce2084"', h)
            for campo in ('name="nome"', 'name="email"', 'name="tipo"', 'name="prazo"', 'name="mensagem"',
                          'name="botcheck"'):
                self.assertIn(campo, h)
        self.assertIn('"Sob medida: "', self.h["pt"])
        self.assertIn('"Custom (EN): "', self.h["en"])

    def test_portfolio_com_os_quatro_apps_e_os_tres_web(self):
        for h in self.h.values():
            for pacote in ("com.eduardo.orbita", "com.eduardo.laboratoriodefotons",
                           "com.eduardo.laboratorioperiodico", "com.eduardo.harpacrista"):
                self.assertIn(pacote, h)
            for web in ("https://orbita.iluminarapps.com/", "https://fotons.iluminarapps.com/",
                        "https://periodico.iluminarapps.com/"):
                self.assertIn(web, h)

    def test_portfolio_com_os_tres_sites(self):
        for h in self.h.values():
            for site in ("https://ia.iluminarapps.com/", "https://software.iluminarapps.com/",
                         "https://acoes.iluminarapps.com/"):
                self.assertIn(f'href="{site}"', h)
            for icone in ("ia-icone.svg", "software-icone.svg", "acoes-icone.svg"):
                self.assertIn(f'img/{icone}"', h)
        self.assertIn("Iluminar Ações", self.h["pt"])
        self.assertIn("IA na prática", self.h["pt"])

    def test_sem_preco_e_sem_empresa_registrada(self):
        for h in self.h.values():
            t = re.sub(r"<[^>]+>", " ", h).lower()
            for proibido in ("cnpj", "ltda", "empresa registrada", "registered company", "r$", "us$"):
                self.assertNotIn(proibido, t)

    def test_contato_do_dominio(self):
        for h in self.h.values():
            self.assertIn("contato@iluminarapps.com", h)
            self.assertNotIn("gmail.com", h)

    def test_inicial_chama_para_a_pagina(self):
        self.assertIn('href="sob-medida/"', self.pt)
        self.assertIn('href="custom/"', self.en)
        self.assertIn("<option>Quero um jogo ou app sob medida</option>", self.pt)
        self.assertIn(">I want a custom game or app</option>", self.en)

    def test_caminhos_relativos_existem(self):
        for lang, pagina in self.PAGINAS.items():
            for ref in re.findall(r'(?:src|href)="([^"#:?]+)"', self.h[lang]):
                alvo = (pagina.parent / ref).resolve()
                if alvo.is_dir():
                    alvo = alvo / "index.html"
                self.assertTrue(alvo.exists(), (lang, ref))


class EmailDeContato(unittest.TestCase):
    """O site mostra o e-mail do dominio, nunca o pessoal (21/12/2026)."""

    @classmethod
    def setUpClass(cls):
        import gerar
        gerar.main()

    def test_nenhuma_pagina_com_o_gmail(self):
        for p in RAIZ.rglob("*"):
            if p.suffix in (".html", ".md") and ".git" not in p.parts:
                self.assertNotIn("eduardo.jose184@gmail.com", p.read_text(encoding="utf-8"), p)

    def test_politicas_com_o_contato_do_dominio(self):
        for slug in ("orbita", "laboratorio-de-fotons", "laboratorio-periodico", "harpa-crista"):
            h = (RAIZ / f"{slug}-privacidade/index.html").read_text(encoding="utf-8")
            self.assertIn("contato@iluminarapps.com", h, slug)

if __name__ == "__main__":
    unittest.main()
