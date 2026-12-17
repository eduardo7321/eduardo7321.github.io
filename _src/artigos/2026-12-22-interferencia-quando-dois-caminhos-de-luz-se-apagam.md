titulo: Interferência: quando dois caminhos de luz se apagam
descricao: Luz mais luz pode dar escuridão. Das cores da bolha de sabão ao LIGO, que mediu um movimento 400 vezes menor que um próton, com as contas.
data: 2026-12-22
app: laboratorio-de-fotons
serie: Ciência dos jogos
---
Acenda duas lanternas apontadas para o mesmo lugar da parede, e o lugar fica mais claro. É o que todo mundo espera: luz mais luz dá mais luz. Mas existe um jeito de juntar dois feixes de luz e conseguir **escuridão**.

Esse fenômeno se chama **interferência**. Ele é o coração do Laboratório de Fótons, aparece numa bolha de sabão e nos fones que cancelam ruído, e foi usado em 2015 para detectar, pela primeira vez, uma onda gravitacional. Este artigo explica como ele funciona, com as contas.

![Desenho antigo em preto e branco: dois conjuntos de ondas circulares saindo dos pontos A e B se cruzam, formando faixas onde as ondas se reforçam e linhas, rumo a C, D, E e F, onde a água fica quase lisa](img/artigos/fotons-young-1807.png "O desenho de Thomas Young, publicado em 1807: ondas de água saindo de dois pontos, A e B. Nas linhas que vão para C, D, E e F, as ondas se cancelam e a água fica quase parada. Imagem em domínio público, via Wikimedia Commons.")

## Ondas que se somam e se cancelam

Imagine duas pedras jogadas num lago, uma ao lado da outra. Cada uma cria anéis de ondas, e os anéis se cruzam. Onde uma crista encontra outra crista, a água sobe o dobro. Onde uma crista encontra um vale, uma onda empurra para cima e a outra para baixo, e a água **fica parada**.

Foi exatamente esse desenho que o médico e físico inglês **Thomas Young** publicou em 1807. Poucos anos antes, ele tinha feito o mesmo com luz: passou um feixe de luz por duas aberturas estreitas e viu, na parede, **faixas claras e escuras**. Era a prova de que a luz se comporta como uma onda.

A regra para saber se as ondas se reforçam ou se apagam é a **diferença de caminho**, Δ: quanto um caminho é mais comprido que o outro.

$$ Δ = <var>m</var> · <var>λ</var> → reforço &nbsp;&nbsp;&nbsp;&nbsp; Δ = (<var>m</var> + ½) · <var>λ</var> → cancelamento

*λ* (a letra grega "lambda") é o comprimento de onda: a distância entre duas cristas, cerca de 650 nanômetros para a luz vermelha. *m* é um número inteiro qualquer: 0, 1, 2... Se um caminho é mais comprido que o outro por um número inteiro de ondas, as cristas chegam juntas. Se a diferença for meia onda a mais, crista encontra vale, e a luz some.

## As faixas da fenda dupla

Com duas fendas, a diferença de caminho muda conforme o ponto da parede para onde olhamos, e as faixas aparecem uma ao lado da outra. A distância entre duas faixas claras é:

$$ Δ<var>y</var> = <var>λ</var> · <var>L</var> / <var>d</var>

Δ*y* é a distância entre duas faixas claras vizinhas, *L* é a distância das fendas até a parede e *d* é a distância entre as duas fendas.

Fizemos a conta para um experimento que cabe numa mesa: um laser vermelho de 650 nm, duas fendas com 0,25 milímetro entre elas e uma parede a 2 metros. As faixas ficam a **5,2 milímetros** umas das outras, um tamanho fácil de ver a olho nu:

![Gráfico do brilho na parede atrás de duas fendas: picos de luz a cada 5,2 milímetros, mais fortes no centro, e embaixo a faixa vermelha correspondente com listras claras e escuras](img/artigos/fotons-fenda-dupla.svg "Cálculo nosso para um laser de 650 nm e fendas a 0,25 mm, com a parede a 2 m. Os picos diminuem para os lados porque cada fenda, sozinha, também espalha a luz.")

Nas faixas escuras, chega luz das duas fendas, e mesmo assim ali fica escuro. É a luz cancelando luz.

## Um fóton de cada vez

A parte mais estranha veio no século 20. Quando a luz é tão fraca que passa **um fóton por vez**, cada fóton chega inteiro num ponto da parede, como um grãozinho. Só que, depois de milhares de fótons, os pontos desenham as mesmas faixas claras e escuras. Cada fóton, sozinho, "interferiu consigo mesmo", passando de algum modo pelas duas fendas ao mesmo tempo.

É isso que o Laboratório de Fótons simula. No jogo, cada fóton é uma **amplitude**, uma seta que se divide nos dois caminhos e se soma no fim. Como explicamos em [Como o Laboratório de Fótons simula um fóton que passa por dois caminhos](https://iluminarapps.com/artigos/como-o-laboratorio-de-fotons-simula-um-foton-em-dois-caminhos/), o jogo soma as setas **antes** de calcular a chance, e é essa ordem que produz a interferência: num interferômetro bem montado, 1.000 fótons vão todos para o mesmo detector, e o outro detector nunca dispara.

![Tela do Laboratório de Fótons com um interferômetro montado: dois divisores, dois espelhos e dois detectores](img/fotons-tela-3-interferencia.jpg "Fase de interferência no jogo: o feixe se divide no primeiro divisor e os dois caminhos se reencontram no segundo.")

O jogo também respeita a regra da diferença de caminho. Na fase "Na hora certa", do último capítulo, um dos caminhos é mais comprido que o outro, e os fótons se dividem meio a meio entre os detectores, como numa moeda. Só quando o jogador deixa os dois braços do mesmo tamanho a interferência volta. E o atrasador, uma placa de vidro, faz o papel de "aumentar o caminho" de um dos braços sem desviar a luz. No experimento da bomba, que contamos no artigo [O teste da bomba](https://iluminarapps.com/artigos/o-teste-da-bomba-como-descobrir-uma-bomba-sem-encostar-nela/), é justamente o fim do cancelamento que denuncia a bomba.

## As cores da bolha de sabão

Uma bolha de sabão não tem tinta nenhuma, e mesmo assim brilha em todas as cores. A explicação é interferência numa **película fina**.

A luz que bate na bolha é refletida duas vezes: uma na superfície de fora da película de água e sabão e outra na superfície de dentro. Os dois reflexos voltam juntos ao seu olho, mas um deles percorreu a espessura da película duas vezes, ida e volta. Essa é a diferença de caminho. Para uma película de água, a cor reforçada obedece a:

$$ 2 · <var>n</var> · <var>t</var> = (<var>m</var> + ½) · <var>λ</var>

*t* é a espessura da película e *n* é o **índice de refração** da água com sabão, cerca de 1,33, que mede quanto a luz fica mais lenta dentro dela. *m* é de novo um número inteiro. O "+ ½" aparece porque o reflexo na superfície de fora inverte a onda, como se ela ganhasse meia onda de caminho.

Fazendo a conta para uma película de 500 nanômetros, a única cor visível reforçada é o **verde**, perto de 532 nm. Já o vermelho, perto de 665 nm, e o azul, perto de 443 nm, saem apagados. Como a espessura da bolha varia de lugar para lugar e muda o tempo todo, escorrendo, as cores mudam junto. Pouco antes de estourar, a película fica tão fina que todas as cores se cancelam, e aparecem manchas pretas.

## Interferência em toda parte

| Onde | O que interfere | O que acontece |
|---|---|---|
| Bolha de sabão e mancha de óleo no asfalto molhado | luz refletida nas duas faces de uma película fina | cada espessura reforça uma cor |
| Asas de algumas borboletas, como a morfo azul | luz refletida em camadas microscópicas da asa | um azul brilhante, sem pigmento azul |
| Fone com cancelamento de ruído | o som de fora e um som "invertido" criado pelo fone | o ruído constante diminui |
| Laboratório de Fótons | as duas partes da amplitude de um fóton | um detector recebe tudo e o outro, nada |
| LIGO | dois feixes de laser que percorrem braços de 4 km | detecta ondas gravitacionais |

O fone com cancelamento de ruído usa a mesma regra da meia onda, só que com som: um microfone ouve o ruído de fora, e o fone toca a mesma onda invertida, com os vales no lugar das cristas. As duas se somam no seu ouvido e se cancelam em boa parte, principalmente nos ruídos graves e constantes, como o do motor de um avião.

## O instrumento mais sensível do mundo

Em 14 de setembro de 2015, dois detectores do **LIGO**, nos Estados Unidos, registraram uma vibração vinda da colisão de dois buracos negros a mais de um bilhão de anos-luz. Foi a primeira detecção direta de uma **onda gravitacional**, uma onda no próprio espaço, prevista por Einstein cem anos antes.

![Vista aérea do observatório LIGO de Hanford, no deserto do estado de Washington: dois tubos retos e compridos, cada um com 4 km, saem de um prédio central em ângulo reto](img/artigos/fotons-ligo-hanford.jpg "O observatório LIGO de Hanford, nos Estados Unidos. Cada braço tem 4 km, e o laser vai e volta dentro dele. Foto: LIGO Laboratory (domínio público), via Wikimedia Commons.")

O LIGO é um **interferômetro** gigante, primo do interferômetro do jogo. Um laser é dividido em dois feixes, que percorrem dois tubos de 4 km em ângulo reto, refletem em espelhos e voltam a se juntar. O aparelho é ajustado para que os dois feixes **se cancelem**, e o detector fique escuro. Quando uma onda gravitacional passa, ela estica um braço e encolhe o outro um tantinho, o cancelamento deixa de ser perfeito, e um pouco de luz chega ao detector.

O tamanho desse "tantinho" é o que impressiona. A onda de 2015 deformou o espaço por uma fração *h* de cerca de 1 parte em 10²¹:

$$ Δ<var>L</var> = <var>h</var> · <var>L</var> = 10<sup>−21</sup> × 4.000 m = 4 × 10<sup>−18</sup> m

Δ*L* é quanto o comprimento do braço mudou, *h* é a deformação do espaço causada pela onda e *L* é o comprimento do braço. O resultado é cerca de **400 vezes menor que o diâmetro de um próton**, a partícula do núcleo do átomo. Só a interferência, que transforma diferenças de caminho em claro e escuro, consegue enxergar algo assim. Em 2017, **Rainer Weiss**, **Barry Barish** e **Kip Thorne** ganharam o Nobel de Física pelo LIGO.

## De onde vem essa física

| Ano | Quem | O quê |
|---|---|---|
| 1801–1807 | Thomas Young | interferência da luz em duas fendas e o desenho das ondas de água |
| 1818 | Augustin Fresnel | teoria ondulatória da luz que explica interferência e difração |
| 1887 | Albert Michelson e Edward Morley | interferômetro para medir o movimento da Terra em relação ao "éter" (e não encontraram nada) |
| 1909 | Geoffrey Taylor | faixas de interferência com luz extremamente fraca |
| 1986 | Grangier, Roger e Aspect | interferência com um fóton de cada vez, comprovadamente |
| 2015 | LIGO | primeira detecção direta de uma onda gravitacional |

## O que dá para aprender com isso

A interferência mostra que luz não se soma como areia num balde: ela se soma como onda, com cristas e vales. Por isso dois caminhos podem se reforçar ou se apagar, dependendo só de quanto um é mais comprido que o outro. A mesma regra explica as cores de uma bolha, o silêncio de um fone e a detecção de buracos negros se chocando do outro lado do universo.

No Laboratório de Fótons, você monta interferômetros com espelhos e divisores e vê, fóton por fóton, a luz se apagando onde deveria chegar. O jogo é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons).

## Fontes

- Young, T. *A Course of Lectures on Natural Philosophy and the Mechanical Arts* (Londres, 1807): o desenho das ondas de água, em domínio público.
- Abbott, B. P. e outros (LIGO e Virgo). "Observation of Gravitational Waves from a Binary Black Hole Merger", *Physical Review Letters* 116, 061102 (2016): deformação máxima de 1,0 × 10⁻²¹.
- Nobel Prize Outreach. Prêmio Nobel de Física de 2017: Rainer Weiss, Barry Barish e Kip Thorne.
- Grangier, P.; Roger, G.; Aspect, A. "Experimental evidence for a photon anticorrelation effect on a beam splitter", *Europhysics Letters* 1, 173 (1986).
- Taylor, G. I. "Interference fringes with feeble light", *Proceedings of the Cambridge Philosophical Society* 15, 114 (1909).
- Contas próprias: fenda dupla, película de sabão e deformação do LIGO, num script curto guardado com os arquivos do artigo.
- Foto do LIGO de Hanford: LIGO Laboratory, "LIGO Hanford aerial 05.jpg" (2008), domínio público, via Wikimedia Commons.
