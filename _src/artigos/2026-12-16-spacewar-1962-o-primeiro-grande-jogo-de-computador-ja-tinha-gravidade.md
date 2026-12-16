titulo: Spacewar!, de 1962: o primeiro grande jogo de computador já tinha gravidade de verdade
descricao: Em 1962, estudantes do MIT criaram um duelo de naves em volta de uma estrela que atraía tudo. Como a gravidade cabia num computador daquela época.
data: 2026-12-16
app: orbita
serie: História dos games
---
Em 1962, muito antes do Atari, do fliperama e do videogame em casa, um grupo de estudantes e funcionários do MIT, nos Estados Unidos, criou um jogo de duas naves que duelavam no espaço. No meio da tela brilhava uma estrela, e ela puxava tudo com gravidade. Quem chegava perto demais caía nela.

O jogo se chamava **Spacewar!**, com ponto de exclamação. Ele não foi o primeiro jogo eletrônico da história, mas foi o primeiro a se espalhar por computadores de vários lugares e a influenciar diretamente os primeiros jogos comerciais. E já tinha física de verdade dentro.

![Foto do monitor redondo do PDP-1 com o Spacewar! rodando: duas naves desenhadas em linhas verdes, a estrela brilhando e o fundo de pontos que reproduz o céu noturno](img/artigos/spacewar-pdp1-joi-ito.jpg "O Spacewar! rodando no PDP-1 restaurado do Museu de História do Computador, na Califórnia, em 2007. Foto: Joi Ito, licença CC BY 2.0, via Wikimedia Commons.")

## Um computador de 730 quilos

Em 1961, o MIT recebeu um **PDP-1**, da empresa Digital Equipment Corporation. Para a época, era um computador moderno: em vez de cartões perfurados e filas de espera, ele tinha uma **tela**, um monitor redondo de raios catódicos, parecido com o de um radar, que desenhava pontos de luz.

Mas, comparado com qualquer celular de hoje, era minúsculo. A ficha técnica dá a dimensão:

| Peça | PDP-1 |
|---|---|
| Processador | não havia chip: os circuitos eram montados com cerca de 2.700 transistores e 3.000 diodos avulsos, em placas |
| Memória | 4.096 palavras de 18 bits (cerca de 9 KB), em núcleos magnéticos; dava para ampliar até 65.536 palavras |
| Velocidade | ciclo de memória de pouco mais de 5 milionésimos de segundo: cerca de 93 mil operações de aritmética por segundo |
| Multiplicação | sem circuito próprio: multiplicar e dividir eram feitos por uma sub-rotina, um pequeno programa |
| Tela | Type 30, redonda, de 16 polegadas: 1.024 × 1.024 posições, desenhando até 20 mil pontos por segundo |
| Guardar programas | fita de papel perfurada |
| Teclado | uma máquina de escrever elétrica adaptada |
| Peso | cerca de 730 kg |
| Preço | US$ 120 mil; só 53 unidades foram entregues |

Para comparar: uma única foto tirada com um celular de hoje ocupa centenas de vezes mais espaço que a memória inteira do PDP-1. E ela não guardava só o jogo: o programa, a tabela de senos e cossenos, o mapa das estrelas e tudo o mais tinham de caber nessas 4 mil palavras.

## Do "e se?" ao jogo

A ideia nasceu em 1961, numa brincadeira de três amigos que se chamavam, de propósito com pompa, de "Grupo de Estudos sobre Guerra Espacial do Instituto Hingham": **Wayne Wiitanen**, **Martin Graetz** e **Steve Russell**. Eles liam ficção científica e queriam um programa que mostrasse do que o PDP-1 era capaz. Wiitanen resumiu a ideia: tinha de ser um jogo em que você controlasse coisas se movendo na tela.

**Steve Russell** escreveu o primeiro programa de objetos em movimento em janeiro de 1962. Em fevereiro, o primeiro jogo já funcionava: duas naves, um estoque de combustível e um estoque de torpedos. Para girar as naves, Russell precisava calcular senos e cossenos, e quem conseguiu essa rotina pronta foi **Alan Kotok**, buscando-a na própria fábrica da DEC.

Nas semanas seguintes, outros colegas foram somando peças:

- **Dan Edwards** pôs a **estrela com gravidade** no centro da tela. Segundo o relato de Russell, Edwards achava as naves "simples demais" e defendia que o jogo precisava de gravidade.
- **Peter Samson** escreveu o fundo de estrelas, apelidado de **"Planetário Caro"**. Não eram pontos aleatórios: era o céu noturno de verdade, com as estrelas até perto da quinta magnitude, tiradas de um almanaque astronômico oficial, o *American Ephemeris and Nautical Almanac*.
- **Martin Graetz** criou o **hiperespaço**, o botão de pânico: a nave sumia e reaparecia em outro lugar da tela, com o limite de três saltos.
- **Alan Kotok** e **Bob Saunders** construíram **controles** com peças que sobravam no clube de ferromodelismo da universidade. Jogar nas chaves do painel do computador, com duas pessoas espremidas num lugar feito para uma, estava pondo a máquina em risco. Um detalhe esperto: o botão do torpedo era silencioso, para o adversário não ouvir quando você tentava atirar.

No fim de abril de 1962, o jogo estava praticamente pronto, a tempo da feira de ciências anual do MIT, em maio.

## Como cabe gravidade num computador de 1962

A gravidade da estrela segue a mesma lei que segura a Lua em volta da Terra: a **lei da gravitação de Newton**. A força fica mais fraca com o quadrado da distância:

$$ <var>a</var> = <var>k</var> / <var>r</var><sup>2</sup>

*a* é a aceleração que a estrela provoca na nave. *k* é uma constante que diz o quanto a estrela "puxa": no universo real, ela depende da massa da estrela; num jogo, quem escolhe o valor é o programador. *r* é a distância entre a nave e a estrela.

Parece uma conta curta, mas o computador não sabe *r* de cara. Ele sabe só a posição da nave e a da estrela na tela, ou seja, as distâncias na horizontal (*dx*) e na vertical (*dy*). Para chegar à força, precisa de:

$$ <var>r</var> = √(<var>dx</var><sup>2</sup> + <var>dy</var><sup>2</sup>)

*r* é a distância em linha reta, *dx* é a distância na horizontal e *dy*, na vertical. É o teorema de Pitágoras.

![Diagrama: a estrela, a nave, a distância r entre elas, as componentes dx e dy, a seta da gravidade e a lista da conta: duas multiplicações, uma raiz quadrada, uma divisão e mais multiplicações para separar a força em x e y](img/artigos/spacewar-conta-da-gravidade.svg "A conta da gravidade para uma nave. É um diagrama nosso, para explicar a ideia, e não o código original do jogo.")

São multiplicações, uma raiz quadrada e uma divisão para cada nave, várias vezes por segundo, para o movimento parecer contínuo. Num computador que multiplicava por sub-rotina, isso pesava. Graetz conta que a gravidade das duas naves era **tudo o que o programa aguentava**. Por isso os torpedos ficaram de fora: eles **não sentiam a estrela**, e dava para atirar através dela.

## Fazer um jogo bom com quase nada

A gravidade foi só uma das brigas com a máquina. Fazer Spacewar! era negociar com o computador o tempo todo.

**A tela não tinha memória.** Hoje, a placa de vídeo guarda a imagem e o processador só muda o que precisa. No PDP-1, o brilho de cada ponto se apagava pouco depois de aceso, e o programa tinha de redesenhar tudo, ponto por ponto, várias vezes por segundo: cada estrela, cada linha das naves, cada torpedo. A tela desenhava no máximo 20 mil pontos por segundo. Se a imagem fosse redesenhada 30 vezes por segundo, sobrariam uns **670 pontos por quadro** para a cena inteira. Quanto mais coisas na tela, menos vezes por segundo dava para redesenhar, e a imagem começava a **piscar**.

Foi exatamente isso que a gravidade causou. Nas palavras de Graetz, a gravidade "empurrou o Spacewar! para além do limite da tela sem cintilação". A solução de Dan Edwards foi o "compilador" de contornos: em vez de interpretar o desenho de cada nave a todo instante, o programa, no começo da partida, transformava esse desenho num pequeno programa próprio, muito mais rápido. Foi uma otimização feita por necessidade, o mesmo tipo de problema que quem faz jogos enfrenta até hoje. Saber quanto cada conta custa, e o que dá para calcular uma vez só em vez de repetir, continua sendo uma habilidade de quem programa. Ela é o assunto do tópico "Big-O para decidir" no [curso grátis de Engenharia de software da Iluminar School](https://software.iluminarapps.com/).

**Não sobrava nada para um adversário de computador.** Spacewar! só podia ser jogado por duas pessoas, porque o computador não tinha recursos sobrando para controlar a outra nave sozinho. Os torpedos sem gravidade vieram da mesma falta de espaço e de tempo. Graetz resume: não havia "nem espaço nem tempo" para contas mais sofisticadas.

**Tudo era escrito à mão, na língua da máquina.** Não havia motor de jogo, biblioteca gráfica nem linguagem de alto nível para isso. O jogo foi escrito em linguagem de montagem (*assembly*), instrução por instrução, e Russell levou cerca de 200 horas, umas seis semanas, para a primeira versão. Até a conta de seno e cosseno, necessária para girar as naves, teve de vir emprestada da fábrica da DEC.

**Nem o controle existia.** Em 1962, não havia joystick à venda. Os jogadores usavam as chaves do painel do computador, até Kotok e Saunders montarem as caixas de controle com sucata do clube de ferromodelismo.

**E o computador era caro e disputado.** Uma máquina de US$ 120 mil existia para pesquisa, não para jogar. O laboratório logo proibiu partidas fora do horário de almoço e depois do expediente. O nome "Planetário Caro" é uma piada com isso: era um planetário feito num computador caríssimo, imitando o que um planetário comum fazia muito mais barato.

## O que a gravidade mudou no jogo

Sem gravidade, Spacewar! seria só um jogo de mira. Com ela, virou um jogo de **física**.

Uma nave parada começa a cair na estrela. Para não cair, ela precisa se mover **de lado**, e aí passa a contornar a estrela, como um planeta em volta do Sol. É a mesma ideia que explicamos no artigo [Por que a órbita é uma queda que nunca chega ao chão](https://iluminarapps.com/artigos/por-que-a-orbita-e-uma-queda-que-nunca-chega-ao-chao/). Os jogadores aprendiam isso sem fórmula nenhuma, porque a física cobrava: uma nave que cai em direção à estrela ganha velocidade, e quem não se movia de lado acabava dentro dela.

Hoje, a mesma lei de Newton roda num celular sem esforço. No [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita), um dos jogos da Iluminar Apps, a gravidade da Terra é calculada com os valores reais, centenas de vezes por segundo, e o jogador aprende do mesmo jeito: tentando, caindo e tentando de novo.

Em 1962, ninguém tinha ido à Lua, e o primeiro satélite, o Sputnik, tinha só cinco anos. Para quem jogava, pilotar uma nave sob gravidade era ficção científica com regras de verdade.

## O que veio depois

O MIT não vendeu o jogo. As fitas com o programa foram copiadas e levadas para outras universidades e centros de pesquisa. Segundo Graetz, elas logo apareciam pelo país inteiro, não só em PDP-1, mas em quase qualquer computador de pesquisa com uma tela programável. Uma geração de estudantes de computação cresceu jogando Spacewar!.

| Ano | O que aconteceu |
|---|---|
| 1961 | Wiitanen, Graetz e Russell têm a ideia; o MIT recebe o PDP-1 |
| 1962 | Spacewar! funciona em fevereiro e fica pronto em abril |
| 1971 | **Galaxy Game**, uma versão de Spacewar! que funcionava com moedas, é criada na Universidade Stanford |
| 1971 | **Computer Space**, de Nolan Bushnell e Ted Dabney, inspirado em Spacewar!, é o primeiro videogame vendido comercialmente |
| 1972 | Bushnell e Dabney fundam a **Atari**, que lança o Pong |
| 1972 | Em 19 de outubro, Stanford recebe as **"Olimpíadas Intergalácticas de Spacewar"**, o primeiro torneio de videogame conhecido |

O torneio de 1972 foi organizado pelo escritor **Stewart Brand** e contado por ele na revista *Rolling Stone*, em dezembro daquele ano. O prêmio era uma assinatura de um ano da revista. O vencedor da disputa entre cinco jogadores foi **Bruce Baumgart**.

E o jogo ainda roda. O Museu de História do Computador, na Califórnia, restaurou um PDP-1 original, o último fabricado, e em março de 2005 a equipe voltou a jogar Spacewar! na máquina de verdade.

## O que dá para aprender com isso

Spacewar! nasceu com tudo o que um bom jogo de ciência precisa: uma regra simples da natureza, a gravidade, e liberdade para o jogador descobrir o que ela faz. Ninguém precisava saber a fórmula de Newton para entender que chegar perto da estrela era perigoso e que era preciso andar de lado para não cair nela.

E nasceu também com a limitação que acompanha todo jogo: o computador nunca tem tempo para tudo. A equipe escolheu gastar o pouco que tinha na gravidade das naves e deixou os torpedos de fora. Mais de sessenta anos depois, quem faz jogos ainda faz esse mesmo tipo de escolha.

Se você gostou da ideia de pilotar sob gravidade de verdade, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Graetz, J. M. "The Origin of Spacewar", *Creative Computing* 7, n. 8 (agosto de 1981). Reproduzido em masswerk.at/spacewar. É a fonte dos detalhes sobre a criação, a gravidade, os torpedos, o Planetário Caro, o hiperespaço, os controles e o PDP-1.
- Computer History Museum. *PDP-1 Restoration Project*: a restauração do PDP-1 e a volta do Spacewar! em 2005.
- Wikipedia, "PDP-1" (com base no *PDP-1 Handbook* da DEC): transistores e diodos, memória, velocidade, tela Type 30, fita de papel, peso, preço e unidades entregues.
- Wikipedia, "Spacewar!": linguagem de montagem, as cerca de 200 horas da primeira versão, o jogo só para duas pessoas, a proibição fora do almoço e do expediente e a origem do nome "Planetário Caro".
- Brand, S. "SPACEWAR: Fanatic Life and Symbolic Death Among the Computer Bums", *Rolling Stone* (7 de dezembro de 1972).
- Guinness World Records. "First videogame tournament": as Olimpíadas Intergalácticas de Spacewar, Stanford, 19 de outubro de 1972.
- Foto do Spacewar! no PDP-1: Joi Ito, "Spacewar running on PDP-1" (2007), licença Creative Commons Atribuição 2.0 (CC BY 2.0), via Wikimedia Commons.
- Wikipedia: "Spacewar!", "Galaxy Game" e "Computer Space", para as datas de 1971 e 1972.
