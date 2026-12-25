titulo: Unity, Unreal ou Godot: qual motor usar para fazer jogos?
descricao: Os três motores de jogos mais usados comparados com as regras de dezembro de 2026: preço, linguagem, quem usa e por que os nossos jogos são feitos em Godot.
data: 2026-12-25
app: orbita
serie: Como se faz um jogo
---
Quase ninguém faz um jogo do zero. Desenhar na tela, tocar som, ler o toque do dedo, calcular colisões e exportar para Android, iPhone e computador são problemas já resolvidos, e quem resolve é o **motor de jogo** (*game engine*, em inglês). Escolher o motor é a primeira grande decisão de quem quer fazer um jogo, e hoje três nomes dominam a conversa: **Unity**, **Unreal** e **Godot**.

Este artigo compara os três com as regras que valiam em dezembro de 2026, mostra uma conta de quanto cada um custa e conta por que os jogos da Iluminar Apps são feitos em Godot. Uma ressalva antes: preços e licenças mudam, e é sempre bom conferir a página oficial de cada motor antes de decidir.

![Estande da Godot na Tokyo Game Show de 2026: um banner branco com o mascote azul da Godot, um robozinho sorridente, e as palavras "Godot Game engine", ao lado de monitores](img/artigos/motores-godot-tokyo-game-show-2026.jpg "O estande da Godot na Tokyo Game Show, no Japão, em setembro de 2026. Foto: Syced, domínio público (CC0), via Wikimedia Commons.")

## O que um motor faz

Um motor de jogo é um conjunto de programas prontos, mais um **editor**, onde você monta as fases, posiciona personagens, escreve o código e testa. Por baixo, ele cuida de:

- **desenho:** transformar os objetos do jogo em pixels, 60 ou mais vezes por segundo;
- **física:** gravidade, colisões, objetos que quicam e caem;
- **entrada:** teclado, mouse, controle e toque na tela;
- **som:** tocar músicas e efeitos, misturá-los e controlar o volume;
- **exportação:** gerar o arquivo do jogo para cada plataforma, como o APK do Android.

Sem motor, cada uma dessas peças seria meses de trabalho. Com um motor, quem faz o jogo pode se concentrar no que o torna único.

## Os três, lado a lado

| | Unity | Unreal Engine | Godot |
|---|---|---|---|
| Quem faz | Unity Technologies (EUA) | Epic Games (EUA) | comunidade de código aberto, mantida pela Godot Foundation |
| Desde | 2005 | 1998 | código aberto desde 2014 |
| Linguagem principal | C# | C++ e Blueprints (programação visual, com blocos) | GDScript (parecida com Python), também C# e C++ |
| Licença | comercial, com plano grátis | comercial, uso grátis com royalties | MIT, código aberto |
| Quanto custa | grátis abaixo de US$ 200 mil de receita e investimento nos últimos 12 meses; acima disso, plano Pro a partir de US$ 2.310 por ano por pessoa | grátis até US$ 1 milhão de receita bruta por jogo; acima disso, 5% da receita bruta | grátis, sempre, sem royalties |
| Ponto forte | muitos tutoriais e ferramentas prontas; muito usado em celular | gráficos 3D de ponta | leve, livre e simples de aprender |
| Jogos conhecidos | Hollow Knight, Cuphead, Among Us, Pokémon GO | Fortnite, Black Myth: Wukong | Brotato, Dome Keeper, Cassette Beasts, Buckshot Roulette |

Dois detalhes ajudam a ler a tabela. No Unreal, os primeiros US$ 1 milhão de receita bruta de cada jogo, somados ao longo de toda a vida dele, ficam livres de royalties, e há uma taxa menor, de 3,5%, para quem também lança o jogo na loja da Epic. No Unity, a polêmica "taxa por instalação", anunciada em 2023, foi cancelada em setembro de 2024, depois de muita reclamação dos desenvolvedores.

## Quanto cada um custa: uma conta

As regras de preço são diferentes demais para comparar de olho, então fizemos a conta para um desenvolvedor sozinho, com um jogo só, em um ano:

$$ <var>R</var><sub>Unreal</sub> = 0,05 × (<var>F</var> − 1.000.000), se <var>F</var> > 1.000.000

*F* é o faturamento bruto do jogo em dólares, o dinheiro das vendas antes de descontar a parte das lojas e os impostos, e *R* com o índice "Unreal" é o royalty devido à Epic. Abaixo de 1 milhão, o royalty é zero. No Unity, a conta é outra: abaixo de US$ 200 mil o plano Personal é grátis, e acima disso cada pessoa da equipe precisa de uma licença Pro. Na Godot, não há conta.

| Faturamento bruto do jogo no ano | Godot | Unity (1 pessoa) | Unreal |
|---|---|---|---|
| US$ 50 mil | 0 | 0 | 0 |
| US$ 500 mil | 0 | US$ 2.310 | 0 |
| US$ 2 milhões | 0 | US$ 2.310 | US$ 50 mil |
| US$ 10 milhões | 0 | US$ 2.310 | US$ 450 mil |

A conta tem limites: considera um único jogo no primeiro ano e ignora a taxa reduzida da loja da Epic e os planos de empresas grandes do Unity. Mas mostra o desenho de cada modelo. O Unity cobra por pessoa, e o custo não cresce com o sucesso. O Unreal cobra uma parte do sucesso, mas nada antes do primeiro milhão. A Godot não cobra nada.

Para quem está começando, os três são grátis. A diferença só aparece quando o jogo dá certo, ou quando a equipe cresce.

## Quem está usando o quê

Não existe um censo oficial de motores, mas um termômetro interessante é a **GMTK Game Jam**, uma maratona online em que milhares de pessoas fazem um jogo em poucos dias. É um público de iniciantes e independentes, então não representa os grandes estúdios, mas mostra a tendência entre quem está chegando:

| Ano da GMTK Game Jam | Jogos feitos em Unity | Jogos feitos em Godot |
|---|---|---|
| 2023 | 59% | 19% |
| 2024 | 43% | 37% |
| 2026 | 34% | 47% |

Em 2026, pela primeira vez, a Godot passou o Unity e virou o motor mais usado na maratona. Boa parte dessa virada começou em 2023, quando o anúncio da taxa por instalação do Unity fez muitos desenvolvedores procurarem alternativas. Entre os grandes estúdios de jogos 3D com gráficos realistas, o Unreal continua sendo a escolha mais comum.

## Por que a Iluminar Apps usa Godot

Os três jogos da Iluminar Apps são feitos em Godot 4: o Órbita, o Laboratório de Fótons e o Laboratório Periódico. Os motivos são bem práticos:

- **Jogos 2D leves.** O Órbita desenha tudo em código, o planeta, o foguete e o céu, e sintetiza os sons amostra por amostra, sem arquivos de imagem ou áudio externos. A Godot faz isso com facilidade, e o jogo fica pequeno.
- **Roda em computador modesto.** O Laboratório Periódico usa o modo de compatibilidade da Godot, com OpenGL, e foi planejado para rodar num computador com gráfico integrado Intel HD 4600, de 2013.
- **Testes sem abrir a tela.** A Godot roda scripts em modo *headless*, sem janela. É assim que conferimos a física dos jogos com testes automáticos, e foi assim que medimos os números de vários artigos deste site, como o piloto da dica do Órbita voando até Marte em [Transferência de Hohmann](https://iluminarapps.com/artigos/transferencia-de-hohmann-o-caminho-mais-barato-ate-marte/) (aprenda sobre testes automatizados em [software.iluminarapps.com](https://software.iluminarapps.com/)).
- **Sem surpresas de licença.** A licença MIT não muda depois que o jogo está pronto. Nenhum anúncio de empresa pode criar, da noite para o dia, uma taxa sobre um jogo já publicado.
- **GDScript é fácil de ler.** A linguagem lembra Python, e o código dos jogos fica perto da física que ele descreve.

Também existem limites, e é justo dizer quais. Para um jogo 3D com gráficos realistas, o Unreal está muito à frente. O Unity tem uma loja de ferramentas prontas muito maior, e mais vagas de emprego pedem Unity do que Godot. E, como a Godot é mantida pela comunidade, alguns recursos chegam mais devagar do que nos motores das grandes empresas.

## Godot tem sotaque latino

A Godot nasceu na Argentina. Os programadores **Juan Linietsky** e **Ariel Manzur** começaram a desenvolvê-la nos anos 2000, para uso nos projetos das empresas onde trabalhavam, e abriram o código em 2014, sob a licença MIT. Desde então, milhares de pessoas no mundo inteiro contribuíram com o motor.

![Palestra num auditório: um palestrante de camiseta preta fala ao microfone num púlpito, com a plateia sentada assistindo](img/artigos/motores-godot-fisl-porto-alegre.jpg "Palestra de apresentação da Godot, com Relsi Maron, no Fórum Internacional Software Livre (FISL16), em Porto Alegre, em 2015. Foto: Camila Domingues, CC BY-SA 2.0, via Wikimedia Commons.")

No Brasil, a Godot aparece em eventos de software livre há mais de dez anos, como o FISL, em Porto Alegre, e tem uma comunidade grande em português, com tutoriais, grupos e traduções do editor.

## Como escolher

Não existe motor melhor para tudo. Algumas perguntas ajudam:

- **Seu jogo é 2D ou 3D simples, e você está começando?** Godot é leve, grátis e fácil de aprender.
- **Você quer trabalhar num estúdio, ou precisa de muitas ferramentas prontas?** Unity tem mais vagas e mais material pronto.
- **Seu jogo é 3D, com gráficos realistas?** Unreal é a escolha natural.
- **Você já sabe programar em alguma linguagem?** Quem sabe C# vai se sentir em casa no Unity; quem sabe Python, na Godot; e quem sabe C++, no Unreal.

E, mais importante que o motor: termine um jogo pequeno. Qualquer um dos três serve para isso, e o que se aprende fazendo o primeiro jogo vale para todos.

## O que dá para aprender com isso

Os três motores resolvem os mesmos problemas de jeitos diferentes, e a escolha depende do jogo, da equipe e do bolso. O modelo de negócio também conta: um motor de código aberto não pode mudar as regras depois que você já começou, e esse foi um dos motivos de a Godot crescer tanto nos últimos anos.

Se quiser ver o que dá para fazer com a Godot, os nossos jogos são grátis na Google Play: o [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita), o [Laboratório de Fótons](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons) e o [Laboratório Periódico](https://play.google.com/store/apps/details?id=com.eduardo.laboratorioperiodico).

## Fontes

- Unity Technologies. Páginas *Pricing* e *Pricing updates* (consultadas em dezembro de 2026): limite de US$ 200 mil para o plano Personal e plano Pro a partir de US$ 2.310 por ano.
- Unity Technologies. Anúncio do cancelamento da *Runtime Fee* (setembro de 2024).
- Epic Games. *Unreal Engine EULA* e perguntas frequentes sobre o licenciamento: royalty de 5% acima do primeiro US$ 1 milhão de receita bruta por jogo; taxa de 3,5% para jogos também lançados na Epic Games Store (anúncio de março de 2025).
- Godot Engine. *License* (godotengine.org/license): licença MIT, sem royalties.
- Game World Observer. "Unity is no longer the leader — Godot has become the most popular engine at GMTK Game Jam 2026" (29 de julho de 2026), com os números de 2023, 2024 e 2026.
- Godot Engine. *History* e documentação oficial: origem do motor com Juan Linietsky e Ariel Manzur e abertura do código em 2014.
- Projetos da Iluminar Apps: versões da Godot e escolhas técnicas registradas nos documentos de cada jogo.
- Fotos: Syced, estande da Godot na Tokyo Game Show 2026 (CC0); Camila Domingues, FISL16 (CC BY-SA 2.0); ambas via Wikimedia Commons.
