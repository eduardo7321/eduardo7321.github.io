titulo: Por que a órbita é uma queda que nunca chega ao chão
descricao: Um astronauta não flutua por falta de gravidade: ele está caindo. Disparamos um canhão de Newton na física do Órbita para ver onde cada tiro cai.
data: 2026-12-13
app: orbita
serie: Ciência dos jogos
---
Nas fotos da Estação Espacial Internacional, os astronautas flutuam, e a explicação que muita gente ouviu na escola é que "lá em cima não tem gravidade". Não é verdade. A estação passa a cerca de 400 km de altura, e ali a gravidade ainda é quase 90% da que você sente agora.

Os astronautas flutuam porque estão **caindo**. A estação inteira está caindo em direção à Terra, o tempo todo, há mais de vinte anos. Ela só nunca chega ao chão. Este artigo explica por quê, com as contas e com um experimento que fizemos usando a física do Órbita.

## Lá em cima a gravidade quase não muda

A força da gravidade diminui com a distância ao centro da Terra, e não com a distância ao chão. A aceleração da gravidade a uma distância *r* do centro é:

$$ <var>g</var> = <var>GM</var> / <var>r</var><sup>2</sup>

*g* é a aceleração da gravidade, em metros por segundo ao quadrado. *G* é a constante da gravitação universal e *M* é a massa da Terra; os dois aparecem sempre juntos, e o produto *GM* vale 3,986 × 10¹⁴ m³/s², o mesmo número que o Órbita usa. *r* é a distância ao **centro** da Terra.

No chão, *r* é o raio da Terra, 6.371 km, e a conta dá 9,82 m/s². A 400 km de altura, *r* passa a ser 6.771 km, só 6% maior. Como *r* aparece ao quadrado, a gravidade cai para 8,69 m/s². São **88,5%** da gravidade do chão. Se a estação parasse no lugar, cairia como uma pedra.

## O segredo é andar de lado

Então por que ela não cai? Porque ela anda muito rápido **de lado**. Isaac Newton explicou isso com uma imagem que ficou famosa: um canhão no alto de uma montanha muito alta, atirando na horizontal.

Com pouca pólvora, a bala cai perto. Com mais, cai mais longe. Mas a Terra é redonda: quanto mais longe a bala vai, mais o chão "se curva para baixo" na frente dela. Com a velocidade certa, o chão se curva exatamente tanto quanto a bala cai. Ela continua caindo, mas nunca acerta o chão. Isso é uma órbita.

Fizemos esse experimento na física do Órbita: a gravidade real da Terra, o mesmo integrador do jogo (Velocity Verlet) e o mesmo passo de 1 segundo. O disparo é horizontal, a 400 km de altura, com velocidades diferentes:

| Velocidade do disparo | O que aconteceu |
|---|---|
| 3 km/s | caiu a 961 km de distância, em 5 minutos e meio |
| 5 km/s | caiu a 1.950 km |
| 6,5 km/s | caiu a 3.651 km |
| 7,3 km/s | caiu a 7.388 km, depois de 17 minutos |
| 7,67 km/s | não caiu: deu a volta na Terra, sempre a 400 km |
| 9 km/s | órbita elíptica, de 400 km até 8.558 km de altura |
| 11 km/s | escapou da Terra |

![Gráfico: a Terra no centro e os disparos do canhão de Newton, das quedas curtas até a órbita circular, a elipse e o escape](img/artigos/orbita-canhao-de-newton.svg "Os sete disparos da tabela, desenhados em escala. A órbita circular (verde) passa rente à Terra; a 9 km/s, a elipse azul se afasta até o outro lado.")

Repare no salto entre 7,3 e 7,67 km/s. Com 7,3 km/s, a bala já percorria quase um quinto da volta ao mundo antes de cair. Com só mais 0,37 km/s, ela não cai nunca mais.

## A conta da velocidade certa

Para uma órbita circular, a velocidade necessária sai de uma fórmula curta:

$$ <var>v</var> = √(<var>GM</var> / <var>r</var>)

*v* é a velocidade da órbita circular, e *GM* e *r* são os mesmos de antes. Para *r* = 6.771 km, a conta dá **7.673 m/s**, ou cerca de 27.600 km/h. É exatamente a velocidade em que o nosso disparo deixou de cair. Uma volta completa, nessa velocidade, leva **92,4 minutos**. É por isso que a tripulação da estação vê cerca de dezesseis nasceres do Sol por dia.

## A prova em um segundo

Dá para ver a órbita "caindo" com uma conta de um segundo só. Em 1 segundo, a 8,69 m/s², qualquer coisa solta cai:

$$ <var>d</var> = ½ <var>g</var> <var>t</var><sup>2</sup> = ½ × 8,69 × 1<sup>2</sup> ≈ 4,35 m

*d* é a distância da queda, *g* é a gravidade a 400 km e *t* é o tempo, 1 segundo.

Nesse mesmo segundo, a estação anda 7.673 m de lado. E quanto o chão "desce", por causa da curvatura da Terra, ao longo de 7.673 m? Para uma distância *x* pequena perto do raio *r*, a queda da curva é:

$$ <var>h</var> ≈ <var>x</var><sup>2</sup> / (2<var>r</var>) = 7.673<sup>2</sup> / (2 × 6.771.000) ≈ 4,35 m

*h* é o quanto a superfície da curva fica abaixo da linha reta, *x* é a distância percorrida de lado e *r* é o raio da órbita.

Os dois números são iguais: **a estação cai 4,35 m a cada segundo, e o chão se afasta 4,35 m no mesmo segundo**. Ela cai para sempre e nunca chega mais perto.

## Por que os astronautas flutuam, então

Porque tudo cai junto: a estação, o astronauta, a caneta que ele soltou e a água da garrafa. Galileu já tinha mostrado que, sem o ar atrapalhando, coisas de pesos diferentes caem com a mesma aceleração. Se tudo à sua volta cai exatamente como você, nada empurra você contra o chão, e você "flutua" em relação às coisas.

É a mesma sensação do frio na barriga quando um elevador desce de repente ou quando a montanha-russa despenca, só que contínua. O nome técnico é **queda livre**. "Gravidade zero" é um apelido, e um apelido enganoso.

## Onde o Órbita entra nisso

O Órbita foi feito para o jogador descobrir isso com as mãos. Nos primeiros estágios, a tentação é apontar o foguete para cima e acelerar. Ele sobe, sobe, e volta, porque toda a velocidade foi para cima e nenhuma foi de lado. Para entrar em órbita, é preciso inclinar o foguete na subida e, lá no alto, acelerar **de lado**.

![Duas telas do Órbita: à esquerda, a linha prevista atravessa a Terra, com o aviso "perigeu abaixo do solo"; à direita, a órbita circular completa em volta do planeta](img/artigos/orbita-queda-e-orbita.jpg "À esquerda, a trajetória ainda é uma queda: a elipse prevista entra na Terra. À direita, depois de acelerar de lado no ponto mais alto, a mesma elipse vira um círculo que não toca o chão.")

A linha tracejada do jogo mostra a órbita inteira, inclusive a parte que passaria por dentro da Terra. Enquanto o ponto mais baixo dela, o **perigeu**, fica abaixo do chão, o jogo avisa "perigeu abaixo do solo". Isso quer dizer que o foguete está numa órbita que bate na Terra, ou seja, numa queda. O jogador vê, na tela, que uma queda e uma órbita são a mesma curva: a diferença é só onde ela passa.

O jogo usa os valores reais da Terra, o mesmo *GM* e o mesmo raio deste artigo. Uma simplificação, para não cansar: o tempo passa 120 vezes mais rápido, e a volta de 92 minutos leva cerca de 48 segundos de jogo. A velocidade que aparece na tela é a real.

## De onde vem essa ideia

**Galileu Galilei**, nos *Discursos sobre duas novas ciências* (1638), mostrou que a queda dos corpos não depende do peso deles e que um projétil lançado na horizontal segue uma curva, combinando o movimento para frente com a queda.

**Isaac Newton** juntou tudo nos *Principia* (1687), com a lei da gravitação universal: a mesma força que derruba a maçã segura a Lua. A imagem do canhão na montanha aparece em *O Sistema do Mundo*, um texto que ele escreveu na mesma época e que foi publicado depois da morte dele, em 1728. É a primeira explicação de uma órbita como queda.

Quase oitenta anos antes, em 1609, **Johannes Kepler** já tinha descoberto, olhando os dados de Marte, que as órbitas são elipses. Newton explicou o porquê. A elipse azul do nosso disparo a 9 km/s é exatamente isso.

E a ideia saiu do papel em 4 de outubro de 1957, quando o **Sputnik 1** se tornou o primeiro objeto feito por pessoas a cair em volta da Terra sem chegar ao chão.

## O que dá para aprender com isso

Uma órbita não é escapar da gravidade. É usar a gravidade: sem ela, a estação seguiria em linha reta para o espaço. A gravidade é exatamente o que mantém a curva.

E a diferença entre cair e orbitar não está na altura, está na **velocidade de lado**. A 400 km de altura, a 7 km/s, você cai; a 7,67 km/s, você dá a volta no mundo a cada hora e meia.

O Órbita é grátis na Google Play. O primeiro desafio é justamente esse: fazer um foguete parar de cair.

## Fontes

- Newton, I. *Philosophiæ Naturalis Principia Mathematica* (1687) e *A Treatise of the System of the World* (1728), com a figura do canhão na montanha.
- Galilei, G. *Discorsi e dimostrazioni matematiche intorno a due nuove scienze* (1638).
- Kepler, J. *Astronomia Nova* (1609).
- NASA. *International Space Station Facts and Figures*: altitude e voltas por dia da estação.
- *GM* da Terra: 3,986004418 × 10¹⁴ m³/s² (IERS Conventions, 2010), o mesmo valor usado no Órbita.
- As medições foram feitas por nós: simulamos os disparos com a física do Órbita (Velocity Verlet, passo de 1 s, valores reais da Terra).
