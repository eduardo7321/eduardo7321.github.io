titulo: O que é um fóton, afinal?
descricao: A luz é feita de pacotes de energia que nunca se dividem. Quanta energia tem um fóton de cada cor, quantos saem de um laser e o que o jogo mostra.
data: 2026-12-13
app: laboratorio-de-fotons
serie: Ciência dos jogos
---
Acenda uma lanterna. Parece que dela sai um fluxo contínuo de luz, como água saindo de uma torneira. Mas, se você diminuir a luz o bastante e usar um detector sensível o bastante, ela deixa de ser contínua: chega em **cliques**, um de cada vez. Cada clique é um fóton.

Um fóton é a menor quantidade de luz que existe. Não dá para ter meio fóton nem um fóton e meio. Este artigo conta o que é esse pacotinho, quanta energia ele carrega e por que a ideia levou mais de dois séculos para ser aceita.

## A luz chega em pacotes

A ideia central cabe numa frase: a energia da luz vem em porções de tamanho fixo, e o tamanho de cada porção depende só da cor. A conta é esta:

$$ <var>E</var> = <var>h</var> <var>f</var> = <var>h</var> <var>c</var> / <var>λ</var>

*E* é a energia de **um** fóton, em joules. *h* é a constante de Planck, 6,626 × 10⁻³⁴ J·s, um dos números fundamentais da natureza. *f* é a frequência da luz, quantas vezes a onda oscila por segundo. *c* é a velocidade da luz, 299.792.458 m/s. *λ* (a letra grega lambda) é o comprimento de onda, a distância entre duas cristas da onda, que é o que nossos olhos percebem como cor.

Como *λ* está embaixo da fração, quanto menor o comprimento de onda, mais energia tem o fóton. A luz violeta tem comprimento de onda menor que a vermelha, então cada fóton violeta carrega mais energia que um vermelho.

![Gráfico de barras: a energia de um fóton de cada cor, de 3,10 eV no violeta a 1,77 eV no fim do vermelho](img/artigos/fotons-energia-por-cor.svg "Energia de um único fóton de cada cor, calculada com a fórmula acima. O fóton violeta tem quase o dobro da energia do vermelho.")

Os valores do gráfico estão em **elétron-volts** (eV), uma unidade de energia do tamanho certo para coisas do mundo atômico: 1 eV vale 1,602 × 10⁻¹⁹ joule. Um fóton de luz verde, de 532 nm, tem 2,33 eV, ou 3,7 × 10⁻¹⁹ J. É uma quantidade minúscula.

## Quantos fótons saem de uma caneta laser?

Uma caneta laser verde comum tem potência de cerca de 1 miliwatt, ou seja, emite 0,001 joule de luz por segundo. Dividindo pela energia de um fóton verde:

$$ <var>N</var> = <var>P</var> / <var>E</var> = 0,001 / (3,73 × 10<sup>−19</sup>) ≈ 2,7 × 10<sup>15</sup> fótons por segundo

*N* é o número de fótons por segundo, *P* é a potência do laser, em watts (joules por segundo), e *E* é a energia de um fóton verde.

São cerca de **2,7 quatrilhões de fótons por segundo**, saindo de uma caneta que cabe no bolso. É por isso que a luz do dia a dia parece contínua: os pacotes são tão pequenos e tão numerosos que ninguém percebe os cliques. Do mesmo jeito, a água parece contínua, mas é feita de moléculas.

## O fóton não tem massa, mas empurra

Um fóton sempre viaja à velocidade da luz e não tem massa. Mesmo assim, ele carrega **momento**, a "quantidade de movimento" que faz uma bola de bilhar empurrar outra:

$$ <var>p</var> = <var>h</var> / <var>λ</var>

*p* é o momento do fóton, *h* é a constante de Planck e *λ* é o comprimento de onda. Para a luz verde, *p* vale 1,25 × 10⁻²⁷ kg·m/s. Um empurrão quase nada, mas real: é ele que move as velas solares, naves empurradas só pela luz do Sol.

## O fóton nunca se divide

Esta é a parte mais estranha, e é o coração do Laboratório de Fótons. Quando um fóton chega a um **divisor de feixe**, um espelho que reflete metade da luz e deixa passar a outra metade, ele não se divide em dois meios-fótons. Em cada disparo, ele aparece **inteiro**, em um lado ou no outro, ao acaso.

No jogo, o botão "Disparar 1" solta um único fóton. Colocamos o simulador do próprio jogo para disparar 1.000 fótons num divisor: **518 saíram por um lado e 482 pelo outro**. Nenhum se dividiu. Cada um escolheu um caminho inteiro, e a contagem só fica perto de metade e metade no total.

![Tela do Laboratório de Fótons na fase "Metade para cada lado": um divisor de feixe manda os fótons para dois detectores, que marcam 54% e 46% depois de 93 disparos](img/artigos/fotons-metade-para-cada-lado.jpg "Uma das primeiras fases do jogo. Depois de 93 fótons, os detectores marcam 54% e 46%: cada fóton foi inteiro para um lado, e só a soma de muitos se aproxima de metade para cada.")

Ao mesmo tempo, a luz se comporta como onda: dois caminhos podem se somar ou se apagar. Já explicamos isso em [outro artigo sobre o jogo](https://iluminarapps.com/artigos/como-o-laboratorio-de-fotons-simula-um-foton-em-dois-caminhos/). O fóton é detectado como partícula, sempre inteiro e num ponto só, mas a chance de ele aparecer em cada lugar segue as regras das ondas. Por isso os físicos não dizem que a luz é onda **ou** partícula: dizem que ela é quântica.

## Seu olho quase conta fótons

Os bastonetes da retina, as células que usamos para enxergar no escuro, são sensíveis a ponto de responder a um único fóton. Em 1942, Selig Hecht, Simon Shlaer e Maurice Pirenne mediram quanta luz uma pessoa no escuro precisa para dizer "vi um lampejo". A resposta foi algo entre 5 e 14 fótons absorvidos pela retina.

Em 2016, um grupo de pesquisadores usou uma fonte que emite exatamente um fóton por vez. As pessoas acertaram se o fóton tinha sido disparado um pouco mais vezes do que acertariam no chute. Foi pouco, mas o suficiente para sugerir que o olho humano, em condições ideais, chega a perceber um único fóton.

## Dois séculos de discussão

A natureza da luz é uma das brigas mais longas da física.

**Isaac Newton**, na *Óptica* (1704), defendia que a luz era feita de partículas, que ele chamava de corpúsculos. Cem anos depois, **Thomas Young** fez a luz passar por duas fendas e viu faixas claras e escuras, a assinatura de uma onda (1801–1803). Em 1865, **James Clerk Maxwell** mostrou que a luz é uma onda eletromagnética, e a questão parecia encerrada.

Não estava. Em 1900, **Max Planck** só conseguiu explicar a cor da luz emitida por corpos quentes supondo que a energia era trocada em porções de tamanho *h f*. Ele mesmo achava isso um truque de conta. Em 1905, **Albert Einstein** levou a ideia a sério: a própria luz vem em pacotes. Assim ele explicou o **efeito fotoelétrico**: luz vermelha muito forte não arranca elétrons de certos metais, mas luz violeta fraca arranca. O que importa é a energia de cada pacote, não quantos pacotes chegam. Foi por isso, e não pela relatividade, que Einstein recebeu o Nobel de Física de 1921.

Em 1923, **Arthur Compton** mostrou que raios X ricocheteiam em elétrons como bolinhas, trocando momento exatamente como a fórmula *p* = *h*/*λ* prevê. E o nome **fóton** foi proposto pelo químico **Gilbert Lewis** em 1926, numa carta à revista *Nature*.

## O que dá para aprender com isso

A luz que parece contínua é feita de pacotes que não se dividem, e o tamanho de cada pacote depende só da cor. Essa ideia simples deu origem à física quântica, aos lasers, às câmeras digitais e às células solares, que funcionam justamente porque um fóton com energia suficiente arranca um elétron.

No Laboratório de Fótons, você trabalha com um fóton de cada vez e vê, disparo por disparo, que ele nunca chega pela metade. Ele é grátis na Google Play.

## Fontes

- Planck, M. *Annalen der Physik* 4 (1901), sobre a radiação do corpo negro.
- Einstein, A. "Sobre um ponto de vista heurístico a respeito da produção e transformação da luz", *Annalen der Physik* 17 (1905).
- Compton, A. H. "A Quantum Theory of the Scattering of X-rays by Light Elements", *Physical Review* 21 (1923).
- Lewis, G. N. "The conservation of photons", *Nature* 118 (1926).
- Newton, I. *Opticks* (1704); Young, T. *Philosophical Transactions of the Royal Society* (1802 e 1804); Maxwell, J. C. "A Dynamical Theory of the Electromagnetic Field", *Philosophical Transactions* 155 (1865).
- Hecht, S.; Shlaer, S.; Pirenne, M. H. "Energy, quanta, and vision", *Journal of General Physiology* 25 (1942).
- Tinsley, J. N. et al. "Direct detection of a single photon by humans", *Nature Communications* 7 (2016).
- Valores exatos de *h*, *c* e da carga do elétron: Sistema Internacional de Unidades, revisão de 2019 (BIPM).
- As contagens de fótons foram medidas por nós, rodando o simulador do Laboratório de Fótons com 1.000 disparos.
