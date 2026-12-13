"""Uma pagina por app, em portugues (/<slug>/) e ingles (/en/<slug>/).

Chamado pelo gerar.py. Os textos saem das fichas da Play Store de cada app
(docs/play-store.md ou LOJA.md de cada projeto) e do proprio site: nada de
numero que o app nao tenha. Regra da casa: so a Harpa diz "sem anuncios".
"""
import html
import json
import pathlib

SRC = pathlib.Path(__file__).parent
RAIZ = SRC.parent
URL = "https://iluminarapps.com/"
PLAY = "https://play.google.com/store/apps/details?id="

UI = {
    "pt": {"html_lang": "pt-BR", "inicio": "Início", "apps": "Jogos e apps", "play": "Baixar grátis na Google Play",
           "web": "Jogar no navegador, grátis", "ficha": "Ficha", "outros": "Outros apps da Iluminar Apps",
           "politica": "Política de privacidade", "contato": "Fale com a gente", "voltar": "Todos os jogos e apps",
           "rodape": "Jogos para aprender, feitos no Brasil por Eduardo Silva.", "telas": "Telas do app"},
    "en": {"html_lang": "en", "inicio": "Home", "apps": "Games and apps", "play": "Get it free on Google Play",
           "web": "Play free in your browser", "ficha": "At a glance", "outros": "More from Iluminar Apps",
           "politica": "Privacy policy", "contato": "Contact us", "voltar": "All games and apps",
           "rodape": "Games for learning, made in Brazil by Eduardo Silva.", "telas": "App screens"},
}

PLAY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.8v18.4c0 .5.5.8 1 '
            '.6l15.6-8.9c.5-.3.5-1 0-1.3L5 2.2c-.5-.2-1 .1-1 .6Z"/></svg>')

# Cada app: pacote, visual, midia e os textos por idioma.
APPS = {
    "orbita": {
        "pacote": "com.eduardo.orbita", "icone": "orbita-icone.png", "categoria": "GameApplication",
        "cores": ("#120f2e", "#ece9ff", "#b3acd9"), "web": None,
        "video": ("poster-{lang}-16x9.jpg", "orbita-{lang}-16x9.mp4"),
        "telas": [("orbita-tela-4-voo.jpg", 360, 640, "Foguete em voo com a trajetória prevista",
                   "Rocket in flight with the predicted trajectory"),
                  ("orbita-tela-5-dica.jpg", 360, 640, "Dica animada mostrando a manobra certa",
                   "Animated hint showing the right manoeuvre"),
                  ("orbita-tela-7-marte.jpg", 360, 640, "Órbita em volta de Marte", "Orbit around Mars")],
        "pt": {
            "nome": "Órbita",
            "title": "Órbita: jogo grátis de mecânica orbital para Android | Iluminar Apps",
            "desc": "Pilote um foguete com a gravidade real da Terra e descubra como as órbitas funcionam. "
                    "23 estágios, da primeira órbita a Marte. Grátis.",
            "h1": "Órbita: jogo de mecânica orbital",
            "tag": "Pilote um foguete com a física de verdade e descubra, voando, como as órbitas funcionam.",
            "intro": [
                "Em Órbita você controla o motor e a direção de um foguete que obedece à gravidade real da "
                "Terra. Nada de trilhos: o foguete cai, sobe, escapa ou entra em órbita conforme o que você "
                "fizer, e a linha da trajetória mostra, ao vivo, para onde ele vai.",
                "A física é newtoniana, com os valores reais da Terra. Onde o jogo simplifica alguma coisa para "
                "caber na tela, como a Lua mais perto do que a real, ele diz isso no próprio jogo, sem fingir.",
            ],
            "aprende_h": "O que você descobre jogando",
            "aprende": [
                "Por que órbita é uma queda que nunca chega ao chão",
                "Apogeu e perigeu: acelerar num ponto levanta o ponto oposto da órbita",
                "Como arredondar uma órbita e como subir para uma órbita alta",
                "Velocidade de escape: quanto custa se libertar da Terra",
                "Encontro com a Lua: mirar onde ela vai estar, não onde está",
                "Frear para reentrar na atmosfera e atravessar um cinturão de asteroides",
                "Orbitar Marte, Vênus e a Lua",
                "Viajar entre planetas com a transferência de Hohmann",
            ],
            "jogo_h": "Como é o jogo",
            "jogo": [
                "23 estágios em 4 fases: Escola de Voo, Piloto Orbital, Espaço Profundo e Sistema Solar",
                "Dicas que mostram a manobra certa sendo voada, não um desenho",
                "Estrelas por precisão, economia de combustível e tempo",
                "Aceleração do tempo para esperar o apogeu sem tédio",
                "Botão FINO para ajustes pequenos no motor, como os propulsores de correção das naves de verdade",
                "Visuais do foguete para escolher",
            ],
            "aula_h": "Na sala de aula",
            "aula": "Órbita cabe numa aula de física do ensino médio sobre gravitação: o aluno vê na tela o que "
                    "as leis de Newton e de Kepler dizem no livro. Não pede cadastro, guarda o progresso no "
                    "próprio aparelho e, fora os anúncios entre os estágios, funciona sem internet.",
            "ficha": [("Plataforma", "Android"), ("Idiomas", "Português e inglês"), ("Idade", "A partir de 13 anos"),
                      ("Preço", "Grátis, com anúncios entre os estágios, nunca durante o voo"),
                      ("Cadastro", "Não pede")],
        },
        "en": {
            "nome": "Orbita",
            "title": "Orbita: free orbital mechanics game for Android | Iluminar Apps",
            "desc": "Fly a rocket under Earth's real gravity and discover how orbits really work. "
                    "23 stages, from your first orbit to Mars. Free.",
            "h1": "Orbita: an orbital mechanics game",
            "tag": "Fly a rocket with real physics and discover, hands-on, how orbits work.",
            "intro": [
                "In Orbita you control the engine and the direction of a rocket that obeys Earth's real "
                "gravity. No rails: the rocket falls, climbs, escapes or settles into orbit depending on what "
                "you do, and the trajectory line shows, live, where it is going.",
                "The physics is Newtonian, with Earth's real values. Where the game simplifies something to fit "
                "the screen, like a Moon much closer than the real one, it says so in the game itself.",
            ],
            "aprende_h": "What you discover by playing",
            "aprende": [
                "Why an orbit is a fall that never reaches the ground",
                "Apoapsis and periapsis: thrusting at one point raises the opposite side of the orbit",
                "How to circularise an orbit and how to climb to a high orbit",
                "Escape velocity: what it costs to break free from Earth",
                "Meeting the Moon: aim where it will be, not where it is",
                "Braking to re-enter the atmosphere and crossing an asteroid belt",
                "Orbiting Mars, Venus and the Moon",
                "Travelling between planets with the Hohmann transfer",
            ],
            "jogo_h": "How the game works",
            "jogo": [
                "23 stages in 4 phases: Flight School, Orbital Pilot, Deep Space and Solar System",
                "Hints that show the right manoeuvre actually being flown, not a drawing",
                "Stars for precision, fuel economy and time",
                "Time acceleration so you can wait for the apoapsis",
                "A FINE button for small engine nudges, like the correction thrusters of real spacecraft",
                "Rocket looks to choose from",
            ],
            "aula_h": "In the classroom",
            "aula": "Orbita fits a high-school physics lesson on gravitation: students see on screen what "
                    "Newton's and Kepler's laws say in the textbook. No sign-up, progress stays on the device "
                    "and, apart from the ads between stages, it works offline.",
            "ficha": [("Platform", "Android"), ("Languages", "English and Portuguese"), ("Age", "13 and up"),
                      ("Price", "Free, with ads between stages, never during a flight"), ("Sign-up", "None")],
        },
    },
    "laboratorio-de-fotons": {
        "pacote": "com.eduardo.laboratoriodefotons", "icone": "fotons-icone.png", "categoria": "GameApplication",
        "cores": ("#10161f", "#eaf2f8", "#9fb1c2"), "web": None,
        "video": ("poster-fotons-{lang}-16x9.jpg", "laboratorio-de-fotons-{lang}-16x9.mp4"),
        "telas": [("fotons-tela-3-interferencia.jpg", 720, 405, "Puzzle de interferência", "Interference puzzle"),
                  ("fotons-tela-4-bomba.jpg", 720, 405, "Puzzle do teste da bomba", "Bomb-tester puzzle"),
                  ("fotons-tela-6-desafio.jpg", 720, 405, "Desafio com vários espelhos",
                   "Challenge with several mirrors")],
        "pt": {
            "nome": "Laboratório de Fótons",
            "title": "Laboratório de Fótons: jogo grátis de física quântica | Iluminar Apps",
            "desc": "Quebra-cabeças com espelhos e fótons que ensinam física quântica de verdade, sem fórmulas. "
                    "42 fases, a partir de 8 anos. Grátis para Android.",
            "h1": "Laboratório de Fótons: quebra-cabeças de física quântica",
            "tag": "Monte experimentos com luz e descubra, brincando, como a física quântica funciona de verdade.",
            "intro": [
                "No Laboratório de Fótons você arrasta espelhos, divisores de feixe, filtros e detectores pelo "
                "tabuleiro e dispara fótons, um de cada vez. As regras do jogo são uma simulação quântica real, "
                "simplificada mas correta: você vê o fenômeno acontecer antes de ler qualquer explicação.",
                "Ninguém precisa saber matemática. Cada descoberta é explicada em poucas frases, e os cartões "
                "“No mundo real” mostram onde essa física é usada hoje.",
            ],
            "aprende_h": "O que você descobre jogando",
            "aprende": [
                "A luz obedece: guie o feixe com espelhos",
                "Cara ou coroa da natureza: um fóton segue dois caminhos ao mesmo tempo",
                "Caminhos que se apagam: a interferência",
                "Quem espia, muda: medir altera o resultado",
                "A bomba silenciosa: descobrir uma bomba sem encostar nela",
                "Filtros mágicos: polarização e borracha quântica",
                "Atravessando paredes: o tunelamento",
                "Gêmeos quânticos: fótons emaranhados",
            ],
            "jogo_h": "Como é o jogo",
            "jogo": [
                "42 fases em 9 capítulos, do tutorial ao nível difícil",
                "Sem pressa e sem reflexo: nada acontece até você disparar",
                "Dicas em três níveis, estrelas e medalhas",
                "Tela de conquistas com a medalha de cada capítulo",
                "Laboratório livre para montar o experimento que quiser",
                "O jogo inteiro em português e inglês, inclusive as explicações de física",
            ],
            "aula_h": "Na sala de aula",
            "aula": "Física quântica costuma chegar ao aluno como fórmula ou como mistério. Aqui ela chega como "
                    "experimento: a turma pode prever o que o fóton vai fazer, disparar e discutir o resultado. "
                    "Feito para crianças a partir de 8 anos, adolescentes, adultos e idosos.",
            "ficha": [("Plataforma", "Android"), ("Idiomas", "Português e inglês"), ("Idade", "A partir de 8 anos"),
                      ("Preço", "Grátis, com um anúncio curto de vez em quando, numa pausa entre as fases"),
                      ("Cadastro", "Não pede")],
        },
        "en": {
            "nome": "Photon Lab",
            "title": "Photon Lab: free quantum physics puzzle game | Iluminar Apps",
            "desc": "Mirror-and-light puzzles that teach real quantum physics without formulas. "
                    "42 levels, ages 8 and up. Free on Android.",
            "h1": "Photon Lab: quantum physics puzzles",
            "tag": "Build experiments with light and discover, by playing, how quantum physics really works.",
            "intro": [
                "In Photon Lab you drag mirrors, beam splitters, filters and detectors around the board and fire "
                "photons, one at a time. The rules are a real quantum simulation, simplified but correct: you "
                "see the phenomenon happen before you read any explanation.",
                "No maths needed. Every discovery is explained in a few sentences, and the “In the real "
                "world” cards show where this physics is used today.",
            ],
            "aprende_h": "What you discover by playing",
            "aprende": [
                "Light obeys: steer the beam with mirrors",
                "Nature's coin toss: one photon takes two paths at once",
                "Paths that cancel out: interference",
                "Looking changes things: measuring alters the result",
                "The silent bomb: detecting a bomb without touching it",
                "Magic filters: polarisation and the quantum eraser",
                "Walking through walls: tunnelling",
                "Quantum twins: entangled photons",
            ],
            "jogo_h": "How the game works",
            "jogo": [
                "42 levels in 9 chapters, from tutorial to hard",
                "No rush, no reflexes: nothing happens until you fire",
                "Three-level hints, stars and medals",
                "An achievements screen with a medal for each chapter",
                "A free lab to build any experiment you like",
                "The whole game in English and Portuguese, physics explanations included",
            ],
            "aula_h": "In the classroom",
            "aula": "Quantum physics usually reaches students as a formula or as a mystery. Here it arrives as "
                    "an experiment: the class can predict what the photon will do, fire it and discuss the "
                    "result. Made for children from 8, teenagers, adults and older players.",
            "ficha": [("Platform", "Android"), ("Languages", "English and Portuguese"), ("Age", "8 and up"),
                      ("Price", "Free, with a short ad now and then, in a pause between levels"),
                      ("Sign-up", "None")],
        },
    },
    "laboratorio-periodico": {
        "pacote": "com.eduardo.laboratorioperiodico", "icone": "periodico-icone.png", "categoria": "GameApplication",
        "cores": ("#0e2a28", "#e6f6f2", "#9cc7bd"), "web": "https://periodico.iluminarapps.com/",
        "video": ("poster-periodico-{lang}-16x9.jpg", "laboratorio-periodico-{lang}-16x9.mp4"),
        "telas": [("periodico-escolha_time.jpg", 720, 405, "Escolha do time na tabela periódica",
                   "Picking the team on the periodic table"),
                  ("periodico-golpe_anunciado.jpg", 720, 405, "Batalha: o vilão anuncia o golpe",
                   "Battle: the villain announces its move"),
                  ("periodico-caderno.jpg", 720, 405, "Caderno de reações descobertas",
                   "Notebook of discovered reactions")],
        "pt": {
            "nome": "Laboratório Periódico",
            "title": "Laboratório Periódico: RPG de química grátis | Iluminar Apps",
            "desc": "RPG de química em que os heróis são elementos da tabela periódica e as reações são reais. "
                    "7 ilhas, 35 fases. Grátis no Android e no navegador.",
            "h1": "Laboratório Periódico: RPG de química",
            "tag": "Um RPG de química em que os heróis são elementos da tabela periódica.",
            "intro": [
                "Monte um time de elementos químicos e enfrente vilões como a Ferrugem em batalhas por turnos. "
                "Junte dois heróis e eles reagem de verdade: sódio e cloro formam cloreto de sódio, hidrogênio e "
                "cloro formam ácido clorídrico, e cada reação aparece com a equação balanceada.",
                "Se a combinação ainda não tem fonte, o jogo diz isso, sem inventar química. Toda reação é "
                "conferida em fontes como IUPAC, NIST e PubChem.",
            ],
            "aprende_h": "O que você aprende jogando",
            "aprende": [
                "51 reações químicas reais, cada uma com a equação balanceada",
                "A tabela periódica como tela de escolha do time: grupo, período e número atômico à vista",
                "Propriedades reais viram estratégia: o alumínio se protege com uma camada de alumina",
                "Por que o cromo e o níquel resistem à corrosão",
                "Número atômico, família, massa e eletronegatividade no Duelo de Cartas",
            ],
            "jogo_h": "Como é o jogo",
            "jogo": [
                "32 elementos jogáveis, de hidrogênio a urânio",
                "7 ilhas: Metais, Sais, Ácidos e Bases, Ligas, Gases Nobres, Radioativos e Carbono, com 35 fases",
                "Um chefe no fim de cada ilha",
                "Quiz em cada batalha, com as condições da reação",
                "Duelo de Cartas com as 118 cartas da tabela periódica",
                "Caderno com todas as reações que você descobriu",
            ],
            "aula_h": "Na sala de aula",
            "aula": "O jogo explica o fenômeno, mas nunca ensina procedimento de laboratório, e reações perigosas "
                    "aparecem com um aviso. Roda no celular Android e no navegador do computador, o que ajuda "
                    "em laboratório de informática.",
            "ficha": [("Plataforma", "Android e navegador (computador)"), ("Idiomas", "Português e inglês"),
                      ("Idade", "A partir de 13 anos"), ("Preço", "Grátis, com anúncios entre as batalhas"),
                      ("Internet", "Funciona sem internet")],
        },
        "en": {
            "nome": "Laboratório Periódico",
            "title": "Laboratório Periódico: free chemistry RPG | Iluminar Apps",
            "desc": "A chemistry RPG where the heroes are elements of the periodic table and the reactions are "
                    "real. 7 islands, 35 stages. Free.",
            "h1": "Laboratório Periódico: a chemistry RPG",
            "tag": "A chemistry RPG where the heroes are elements of the periodic table.",
            "intro": [
                "Build a team of chemical elements and face villains like the Rust in turn-based battles. Put two "
                "heroes together and they really react: sodium and chlorine form sodium chloride, hydrogen and "
                "chlorine form hydrochloric acid, and every reaction shows its balanced equation.",
                "If a combination has no source yet, the game says so instead of inventing chemistry. Every "
                "reaction is checked against sources such as IUPAC, NIST and PubChem.",
            ],
            "aprende_h": "What you learn by playing",
            "aprende": [
                "51 real chemical reactions, each with its balanced equation",
                "The periodic table as the team-picking screen: group, period and atomic number in plain view",
                "Real properties become strategy: aluminium protects itself with a layer of alumina",
                "Why chromium and nickel resist corrosion",
                "Atomic number, family, mass and electronegativity in the Card Duel",
            ],
            "jogo_h": "How the game works",
            "jogo": [
                "32 playable elements, from hydrogen to uranium",
                "7 islands: Metals, Salts, Acids and Bases, Alloys, Noble Gases, Radioactive and Carbon, "
                "with 35 stages",
                "A boss at the end of each island",
                "A quiz in every battle, with the reaction conditions",
                "Card Duel with all 118 cards of the periodic table",
                "A notebook with every reaction you have discovered",
            ],
            "aula_h": "In the classroom",
            "aula": "The game explains the phenomenon but never teaches lab procedure, and dangerous reactions "
                    "come with a warning. It runs on Android phones and in a computer's web browser, which "
                    "helps in a computer lab.",
            "ficha": [("Platform", "Android and web browser (computer)"), ("Languages", "English and Portuguese"),
                      ("Age", "13 and up"), ("Price", "Free, with ads between battles"),
                      ("Internet", "Works offline")],
        },
    },
    "harpa-crista": {
        "pacote": "com.eduardo.harpacrista", "icone": "harpa-icone.png", "categoria": "ReferenceApplication",
        "cores": ("#3a1214", "#fbeee6", "#dcb9a9"), "web": None,
        "video": ("poster-harpa-{lang}-16x9.jpg", "harpa-crista-{lang}-16x9.mp4"),
        "telas": [("harpa-home.jpg", 360, 806, "Tela inicial com a busca", "Home screen with search"),
                  ("harpa-detail.jpg", 360, 806, "Leitura de um hino", "Reading a hymn"),
                  ("harpa-favorites.jpg", 360, 806, "Hinos favoritos", "Favourite hymns")],
        "pt": {
            "nome": "Harpa Cristã",
            "title": "Harpa Cristã: app grátis com os 640 hinos, sem internet | Iluminar Apps",
            "desc": "Os 640 hinos da Harpa Cristã no celular: busca pela letra, listas, modo escuro. "
                    "Funciona sem internet e sem anúncios. Grátis para Android.",
            "h1": "Harpa Cristã: os 640 hinos no celular",
            "tag": "Acompanhe os hinos da Harpa Cristã no culto, no ensaio ou em casa.",
            "intro": [
                "A Harpa Cristã é o hinário das Assembleias de Deus no Brasil, cantado também em muitas outras "
                "igrejas evangélicas. Para quem já não leva o livro ao culto, ou esqueceu em casa, o celular "
                "resolve.",
                "O app reúne os 640 hinos da Harpa Cristã com leitura confortável e busca rápida. Funciona "
                "totalmente sem internet, então dá para usar na igreja mesmo sem sinal.",
                "É grátis, sem anúncios, não pede cadastro e não coleta nenhum dado.",
            ],
            "aprende_h": "Encontre qualquer hino em segundos",
            "aprende": [
                "Busque pelo número, pelo título ou por um trecho da letra",
                "A busca ignora acentos: “graca” encontra “Graça”",
                "Os hinos abertos recentemente ficam no topo",
                "Passe para o hino anterior ou o próximo sem voltar à lista",
            ],
            "jogo_h": "Leitura confortável e suas listas",
            "jogo": [
                "Coro destacado e estrofes numeradas",
                "Aumente ou diminua a letra com um toque",
                "Modo claro, escuro ou igual ao do celular, e letra com ou sem serifa",
                "A tela não apaga enquanto o hino está aberto",
                "Favoritos e listas prontas: Pregação, Sangue, Oração e Consagração",
                "Crie suas próprias listas com nome e cor",
            ],
            "aula_h": "No culto e no ensaio",
            "aula": "Com a tela sempre acesa e a letra no tamanho que você escolher, o app serve para quem canta "
                    "no banco, para o grupo de louvor no ensaio e para quem quer estudar os hinos em casa.",
            "ficha": [("Plataforma", "Android"), ("Idioma", "Português"), ("Preço", "Grátis e sem anúncios"),
                      ("Internet", "Funciona sem internet"), ("Cadastro", "Não pede")],
        },
        "en": {
            "nome": "Harpa Cristã",
            "title": "Harpa Cristã: free offline hymnal app, all 640 hymns | Iluminar Apps",
            "desc": "All 640 hymns of the Harpa Cristã, the Brazilian Christian hymnal, on your phone: lyrics "
                    "search, lists, dark mode. Offline and ad-free.",
            "h1": "Harpa Cristã: all 640 hymns on your phone",
            "tag": "Follow the hymns of the Harpa Cristã at church, at rehearsal or at home.",
            "intro": [
                "The Harpa Cristã is the hymnal sung in Assemblies of God churches in Brazil. This app brings "
                "its 640 hymns with comfortable reading and fast search. The hymns and the app are in "
                "Portuguese.",
                "For anyone who no longer carries the book to church, or left it at home, the phone does the "
                "job. "
                "It works fully offline, so you can use it in church without signal. Free, with no ads, no "
                "sign-up and no data collected.",
            ],
            "aprende_h": "Find any hymn in seconds",
            "aprende": [
                "Search by number, by title or by a line of the lyrics",
                "Search ignores accents: “graca” finds “Graça”",
                "Recently opened hymns stay at the top",
                "Move to the previous or next hymn without going back to the list",
            ],
            "jogo_h": "Comfortable reading and your lists",
            "jogo": [
                "Highlighted chorus and numbered verses",
                "Make the text bigger or smaller with one tap",
                "Light, dark or system theme, and serif or sans-serif text",
                "The screen stays on while a hymn is open",
                "Favourites and ready-made lists for preaching, prayer and consecration",
                "Create your own lists with a name and a colour",
            ],
            "aula_h": "At church and at rehearsal",
            "aula": "With the screen always on and the text at the size you choose, the app works for people "
                    "singing from the pew, for the worship team at rehearsal and for anyone studying the hymns "
                    "at home.",
            "ficha": [("Platform", "Android"), ("Language", "Portuguese"), ("Price", "Free and ad-free"),
                      ("Internet", "Works offline"), ("Sign-up", "None")],
        },
    },
}

CSS = """
  :root { --paper: #f6f8fc; --ink: #14213d; --ink-soft: #4a5875; --line: #d9e0ec; --gold: #ffcf5a;
          --display: "Bricolage Grotesque", system-ui, sans-serif; --body: "Atkinson Hyperlegible", system-ui, sans-serif; }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--paper); color: var(--ink); font: 18px/1.6 var(--body); }
  img { display: block; max-width: 100%; height: auto; }
  a { color: inherit; text-underline-offset: 3px; }
  a:focus-visible, .btn:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; border-radius: 6px; }
  .wrap { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
  h1, h2, h3 { font-family: var(--display); line-height: 1.1; margin: 0; }
  .top { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 18px; padding-bottom: 18px; }
  .brand { display: flex; align-items: center; gap: 10px; text-decoration: none; font-family: var(--display); font-weight: 800; font-size: 1.2rem; }
  .brand img { width: 40px; height: 40px; border-radius: 50%; }
  .lang { display: flex; gap: 4px; font-size: 0.95rem; font-weight: 700; }
  .lang a { padding: 6px 12px; border-radius: 999px; text-decoration: none; color: var(--ink-soft); }
  .lang a[aria-current] { background: var(--ink); color: #fff; }
  .trilha { font-size: 0.95rem; color: var(--ink-soft); padding-bottom: 14px; }
  .trilha a { color: var(--ink-soft); }
  .hero { background: var(--bg); color: var(--fg); padding: 56px 0 64px; }
  .hero-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 48px; align-items: center; }
  .hero-icone { width: 88px; height: 88px; border-radius: 20px; margin-bottom: 20px; }
  .hero h1 { font-size: clamp(2rem, 4.6vw, 3.3rem); font-weight: 800; letter-spacing: -0.015em; }
  .hero .tag { font-size: 1.2rem; margin: 16px 0 0; }
  .hero .intro p { color: var(--soft); margin: 14px 0 0; }
  .acoes { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 26px; }
  .btn { display: inline-flex; align-items: center; gap: 10px; padding: 14px 22px; border-radius: 999px; font-weight: 700; text-decoration: none; font-size: 1rem; }
  .btn svg { width: 20px; height: 20px; }
  .btn-gold { background: var(--gold); color: #1d1500; }
  .btn-gold:hover { background: #ffd977; }
  .btn-line { border: 2px solid currentColor; padding: 12px 20px; }
  video { display: block; width: 100%; height: auto; background: #000; border-radius: 18px; }
  .corpo { max-width: 780px; padding-top: 56px; padding-bottom: 40px; }
  .corpo h2 { font-size: clamp(1.5rem, 3vw, 2rem); font-weight: 800; margin: 44px 0 12px; }
  .corpo h2:first-child { margin-top: 0; }
  .corpo p { color: var(--ink-soft); }
  .lista { margin: 0; padding: 0; list-style: none; }
  .lista li { padding: 10px 0 10px 30px; position: relative; border-top: 1px solid var(--line); color: var(--ink-soft); }
  .lista li::before { content: ""; position: absolute; left: 4px; top: 21px; width: 10px; height: 10px; border-radius: 50%; background: var(--bg); }
  .telas { display: flex; gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; padding: 8px 0; }
  .telas img { flex: 0 0 auto; scroll-snap-align: start; border-radius: 14px; border: 1px solid var(--line); }
  .telas.retrato img { width: 200px; }
  .telas.paisagem img { width: 340px; }
  dl { display: grid; grid-template-columns: max-content 1fr; gap: 8px 24px; margin: 0; }
  dt { font-weight: 700; }
  dd { margin: 0; color: var(--ink-soft); }
  .outros { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; padding: 0; list-style: none; }
  .outros a { display: flex; align-items: center; gap: 12px; padding: 14px; border: 1px solid var(--line); border-radius: 16px; background: #fff; text-decoration: none; font-weight: 700; height: 100%; }
  .outros a:hover { border-color: var(--ink); }
  .outros img { width: 48px; height: 48px; border-radius: 12px; }
  footer { background: var(--ink); color: #cfd7e6; padding: 40px 0; margin-top: 64px; font-size: 0.98rem; }
  footer .wrap { display: flex; flex-wrap: wrap; gap: 14px 32px; justify-content: space-between; }
  footer a { color: #fff; }
  footer p { margin: 0; }
  @media (max-width: 860px) {
    .hero-grid { grid-template-columns: minmax(0, 1fr); gap: 32px; }
    .outros { grid-template-columns: minmax(0, 1fr); }
  }
  @media (max-width: 560px) {
    body { font-size: 17px; }
    .wrap { padding-left: 16px; padding-right: 16px; }
    .hero { padding: 36px 0 44px; }
    .telas.retrato img { width: 160px; }
    .telas.paisagem img { width: 270px; }
    dl { grid-template-columns: 1fr; gap: 2px; }
    dd { margin-bottom: 10px; }
  }
"""


def _e(t):
    return html.escape(t, quote=True)


def url_da_pagina(lang, slug):
    return URL + ("en/" if lang == "en" else "") + slug + "/"


def _dados_estruturados(lang, slug, app, t):
    pagina = url_da_pagina(lang, slug)
    inicio = URL + ("en/" if lang == "en" else "")
    dados = {"@context": "https://schema.org", "@graph": [
        {"@type": "MobileApplication", "name": t["nome"], "operatingSystem": "Android",
         "applicationCategory": app["categoria"], "description": t["desc"], "image": URL + "img/" + app["icone"],
         "url": PLAY + app["pacote"], "inLanguage": ["pt-BR", "en"] if slug != "harpa-crista" else "pt-BR",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"},
         "author": {"@type": "Organization", "@id": URL + "#org", "name": "Iluminar Apps", "url": URL}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Iluminar Apps", "item": inicio},
            {"@type": "ListItem", "position": 2, "name": t["nome"], "item": pagina}]},
    ]}
    return ('<script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False, indent=1)
            + "</script>")


def pagina(lang, slug, rotulo_video, artigos=()):
    app, t, ui = APPS[slug], APPS[slug][lang], UI[lang]
    raiz = "../../" if lang == "en" else "../"      # do diretorio da pagina ate a raiz do site
    inicio = "../"                                    # a pagina inicial do mesmo idioma
    bg, fg, soft = app["cores"]
    poster, mp4 = (m.format(lang=lang) for m in app["video"])
    href_outra = (f"../en/{slug}/" if lang == "pt" else f"../../{slug}/")
    atual = ' aria-current="true"'
    troca = "".join(
        f'<a href="{"./" if cod == lang else href_outra}" hreflang="{cod}" lang="{cod}"'
        f'{atual if cod == lang else ""}>{cod.upper()}</a>'
        for cod in ("pt", "en"))
    web = (f'<a class="btn btn-line" href="{app["web"]}">{ui["web"]}</a>' if app["web"] else "")
    retrato = app["telas"][0][2] > app["telas"][0][1]
    telas = "".join(
        f'<img src="{raiz}img/{arq}" alt="{_e(alt_pt if lang == "pt" else alt_en)}" width="{w}" height="{h}" loading="lazy">'
        for arq, w, h, alt_pt, alt_en in app["telas"])
    outros = "".join(
        f'<li><a href="../{s}/"><img src="{raiz}img/{a["icone"]}" alt="" width="192" height="192" loading="lazy">'
        f'{_e(a[lang]["nome"])}</a></li>'
        for s, a in APPS.items() if s != slug)
    ficha = "".join(f"<dt>{_e(k)}</dt><dd>{_e(v)}</dd>" for k, v in t["ficha"])
    privacidade = f"{raiz}{slug}-privacidade/"
    deste = [a for a in reversed(list(artigos)) if a["app"] == slug]
    artigos_html = ""
    if deste:
        artigo_o = "a" if slug == "harpa-crista" else "o"
        titulo = (f"Artigos sobre {artigo_o} {t['nome']}" if lang == "pt"
                  else f"Articles about {t['nome']} (in Portuguese)")
        itens = "".join(f'<li><a href="{raiz}artigos/{a["slug"]}/">{_e(a["titulo"])}</a></li>' for a in deste)
        artigos_html = f'<h2>{titulo}</h2><ul class="lista">{itens}</ul>'

    cabeca = "\n".join([
        f'<link rel="canonical" href="{url_da_pagina(lang, slug)}">',
        f'<link rel="alternate" hreflang="pt-BR" href="{url_da_pagina("pt", slug)}">',
        f'<link rel="alternate" hreflang="en" href="{url_da_pagina("en", slug)}">',
        f'<link rel="alternate" hreflang="x-default" href="{url_da_pagina("pt", slug)}">',
        _dados_estruturados(lang, slug, app, t),
    ])
    lista = lambda itens: "".join(f"<li>{_e(i)}</li>" for i in itens)
    return f"""<!doctype html>
<html lang="{ui["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(t["title"])}</title>
<meta name="description" content="{_e(t["desc"])}">
<meta property="og:site_name" content="Iluminar Apps">
<meta property="og:title" content="{_e(t["h1"])}">
<meta property="og:description" content="{_e(t["desc"])}">
<meta property="og:image" content="{URL}video/{poster}">
<meta property="og:url" content="{url_da_pagina(lang, slug)}">
{cabeca}
<link rel="icon" href="{raiz}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&display=swap" rel="stylesheet">
<style>{CSS}  :root {{ --bg: {bg}; --fg: {fg}; --soft: {soft}; }}
</style>
</head>
<body>
<header>
  <div class="wrap top">
    <a class="brand" href="{inicio}"><img src="{raiz}img/marca-simbolo.png" alt="">Iluminar Apps</a>
    <div class="lang" role="group" aria-label="Idioma / Language">{troca}</div>
  </div>
  <nav class="wrap trilha" aria-label="{"Você está em" if lang == "pt" else "You are here"}"><a href="{inicio}">{ui["inicio"]}</a> › <a href="{inicio}#jogos">{ui["apps"]}</a> › {_e(t["nome"])}</nav>
</header>
<main>
  <section class="hero" aria-labelledby="t-app">
    <div class="wrap hero-grid">
      <div>
        <img class="hero-icone" src="{raiz}img/{app["icone"]}" alt="" width="192" height="192">
        <h1 id="t-app">{_e(t["h1"])}</h1>
        <p class="tag">{_e(t["tag"])}</p>
        <div class="intro">{"".join(f"<p>{_e(p)}</p>" for p in t["intro"])}</div>
        <div class="acoes">
          <a class="btn btn-gold" href="{PLAY}{app["pacote"]}">{PLAY_SVG}{ui["play"]}</a>
          {web}
        </div>
      </div>
      <video controls preload="none" playsinline width="1920" height="1080" poster="{raiz}video/{poster}" aria-label="{_e(rotulo_video)}"><source src="{raiz}video/{mp4}" type="video/mp4"></video>
    </div>
  </section>
  <div class="wrap corpo">
    <h2>{_e(t["aprende_h"])}</h2>
    <ul class="lista">{lista(t["aprende"])}</ul>
    <h2>{_e(t["jogo_h"])}</h2>
    <ul class="lista">{lista(t["jogo"])}</ul>
    <h2>{ui["telas"]}</h2>
    <div class="telas {"retrato" if retrato else "paisagem"}" tabindex="0" aria-label="{ui["telas"]}">{telas}</div>
    <h2>{_e(t["aula_h"])}</h2>
    <p>{_e(t["aula"])}</p>
    <h2>{ui["ficha"]}</h2>
    <dl>{ficha}</dl>
    <p><a href="{privacidade}">{ui["politica"]}</a></p>
    {artigos_html}
    <h2>{ui["outros"]}</h2>
    <ul class="outros">{outros}</ul>
  </div>
</main>
<footer>
  <div class="wrap">
    <p>{ui["rodape"]}</p>
    <p><a href="{inicio}">{ui["voltar"]}</a> · <a href="{inicio}#fale">{ui["contato"]}</a> · <a href="https://www.instagram.com/iluminarapps/" target="_blank" rel="noopener">Instagram</a></p>
  </div>
</footer>
</body>
</html>
"""


def urls():
    """[(url_pt, url_en)] de todas as paginas de app, para o sitemap."""
    return [(url_da_pagina("pt", s), url_da_pagina("en", s)) for s in APPS]


def gerar(rotulos_video, artigos=()):
    """rotulos_video: {slug: {lang: texto}} com a duracao conferida de cada video."""
    for slug in APPS:
        for lang in ("pt", "en"):
            destino = RAIZ / ("en" if lang == "en" else "") / slug / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(pagina(lang, slug, rotulos_video[slug][lang], artigos), encoding="utf-8")


def link_da_inicial(lang, slug):
    """Link do cartao do app na pagina inicial (relativo: vale em / e em /en/)."""
    nome = APPS[slug][lang]["nome"]
    if lang == "en":
        rotulo = f"More about {nome}"
    else:
        rotulo = f"Mais sobre a {nome}" if slug == "harpa-crista" else f"Mais sobre o {nome}"
    return f'<a class="mais" href="{slug}/">{_e(rotulo)}</a>'
