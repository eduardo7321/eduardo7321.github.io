titulo: Como o Órbita calcula a trajetória do foguete (e por que a conta mais simples o faria fugir da Terra)
descricao: O foguete do Órbita obedece à gravidade real. Medimos três jeitos de fazer a conta: um deles leva a órbita de 400 para 1.243 km em 10 voltas.
data: 2026-12-12
app: orbita
serie: Bastidores dos jogos
---
No Órbita, o foguete não anda sobre trilhos. Ele obedece à gravidade real da Terra: se você acelerar demais, ele escapa; se acelerar de menos, ele cai; se acertar, ele fica dando voltas para sempre. Para isso funcionar, o jogo precisa calcular, várias vezes por segundo, onde o foguete está e para onde ele vai.

![Tela do Órbita com o foguete em voo e a linha da trajetória prevista](img/orbita-tela-4-voo.jpg "No jogo, a linha mostra para onde o foguete vai, recalculada enquanto você pilota.")

Parece simples, mas existe um jeito de fazer essa conta que está certo no papel e dá errado na prática: o foguete ganha energia do nada e vai se afastando da Terra sozinho. Este artigo conta como o jogo evita isso, com números que medimos.

## O computador não resolve a órbita de uma vez

Na escola, a órbita aparece como uma fórmula pronta. No jogo não dá para usar só a fórmula, porque o jogador liga e desliga o motor quando quer. O caminho é dar passos pequenos:

- olhar onde o foguete está e com que velocidade;
- calcular a força da gravidade naquele ponto;
- andar um pouquinho no tempo e atualizar posição e velocidade;
- repetir.

No Órbita, cada passo vale **1 segundo** de voo. A gravidade usa os valores reais da Terra: raio de 6.371 km e o parâmetro gravitacional μ (a letra grega "mi") de 398.600 km³/s², que é a massa da Terra multiplicada pela constante da gravitação. A aceleração da gravidade a uma distância *r* do centro da Terra é:

$$ <var>a</var> = <var>μ</var> / <var>r</var><sup>2</sup>

Aqui, *a* é a aceleração que a gravidade dá ao foguete, em m/s², e *r* é a distância até o centro da Terra, não até o chão. A 400 km de altura, *r* é 6.371 + 400 = 6.771 km, e a gravidade ainda vale 8,69 m/s², quase os 9,8 m/s² do chão. Quem está em órbita não flutua por falta de gravidade: flutua porque está caindo junto com a nave.

Para ficar numa órbita circular, a velocidade e o tempo de uma volta saem de duas fórmulas:

$$ <var>v</var> = √(<var>μ</var> / <var>r</var>) &nbsp;&nbsp;&nbsp;&nbsp; <var>T</var> = 2π √(<var>r</var><sup>3</sup> / <var>μ</var>)

*v* é a velocidade que o foguete precisa ter para a queda acompanhar a curva da Terra, e *T* é o tempo de uma volta completa. O 2π aparece porque uma volta é um círculo inteiro: π é o mesmo 3,14 da circunferência. A 400 km, perto da altura da Estação Espacial Internacional, isso dá 7,67 km/s e 92,4 minutos por volta.

A pergunta é: **como** dar cada passo. Existem vários métodos, e a diferença entre eles é enorme.

## A conta mais simples: o método de Euler

O jeito mais direto é usar a velocidade de agora para andar e a gravidade de agora para mudar a velocidade. É o método de Euler, o primeiro que aparece nos livros. Com *x* para a posição, *v* para a velocidade, *a* para a gravidade e Δ*t* para o passo de 1 segundo:

$$ <var>x</var><sub>novo</sub> = <var>x</var> + <var>v</var> · Δ<var>t</var> &nbsp;&nbsp;&nbsp;&nbsp; <var>v</var><sub>novo</sub> = <var>v</var> + <var>a</var> · Δ<var>t</var>

O problema é que, durante aquele segundo, o foguete faz uma curva, e o Euler anda em linha reta. A cada passo ele termina um pouco mais longe da Terra do que deveria. O erro é pequeno, mas sempre para o mesmo lado, e se acumula.

Medimos o efeito colocando um foguete numa órbita circular a 400 km e deixando ele voar sem motor, com passo de 1 segundo:

| Método | Depois de 1 volta | Depois de 10 voltas | Depois de 100 voltas |
|---|---|---|---|
| Euler | 496 km | 1.243 km | 5.441 km |
| Verlet (o do jogo) | 400 km | 400 km | 400 km |

![Gráfico: a Terra no centro, a órbita do Verlet fechando em 400 km e a do Euler em espiral até 1.243 km](img/artigos/orbita-euler-verlet.svg "As mesmas 10 voltas da tabela, desenhadas em escala. A linha amarela (Verlet) passa sempre pelo mesmo lugar; a vermelha (Euler) abre uma espiral, e o ponto marca onde o foguete termina.")

Com Euler, o foguete sobe quase 100 km na primeira volta, sem ninguém tocar no motor. Em 100 voltas ele está a mais de 5 mil km de altura. Num jogo sobre órbitas, seria um desastre: o jogador faria tudo certo e veria a órbita fugir.

## O método que o jogo usa: Velocity Verlet

O Órbita usa um método chamado **Velocity Verlet**. A ideia é usar a gravidade do começo **e** a do fim de cada passo, e mudar a velocidade pela média das duas. Assim a curva que o foguete faz durante aquele segundo entra na conta:

$$ <var>x</var><sub>novo</sub> = <var>x</var> + <var>v</var> · Δ<var>t</var> + ½ <var>a</var> · Δ<var>t</var><sup>2</sup>

$$ <var>v</var><sub>novo</sub> = <var>v</var> + ½ (<var>a</var> + <var>a</var><sub>novo</sub>) · Δ<var>t</var>

O índice "novo" indica o valor ao fim do passo, e *a* novo é a gravidade já na posição nova. O ½ é o que faz a média entre a gravidade do começo e a do fim. Repare que a diferença para o Euler é pequena no papel: um termo a mais na posição e uma média na velocidade. Na prática, é a diferença entre uma órbita que fecha e uma que foge.

O Verlet tem uma propriedade especial: ele é **simplético**. Na prática, isso quer dizer que o erro de energia não se acumula. Ele oscila um pouquinho para cima e para baixo e volta, em vez de crescer sem parar. A órbita fecha.

Dá para medir isso com a energia da órbita por quilo de foguete, que soma o movimento e a altura:

$$ <var>E</var> = <var>v</var><sup>2</sup> / 2 − <var>μ</var> / <var>r</var>

O primeiro termo, *v*²/2, é a energia do movimento; o segundo, −*μ*/*r*, é a energia da altura, negativa porque o foguete está preso à Terra. Sem motor, *E* não pode mudar: é a conservação da energia. Nas 10 voltas da tabela, o Euler mudou a energia em 11%. O Verlet mudou em 0,00000000004%, ou seja, praticamente nada.

Nas mesmas 100 voltas da tabela, a altura do foguete variou entre 400,000 e 400,004 km, ou seja, **4 metros**. Fizemos o mesmo teste com uma órbita bem esticada, de 300 km no ponto mais baixo e 40.000 km no mais alto. Depois de 100 voltas, as duas alturas continuavam iguais às do começo.

## E o famoso RK4?

Quem estuda programação científica conhece o RK4, o método de Runge-Kutta de quarta ordem, muito usado por ser preciso. Os livros avisam que ele não é simplético: em voos muito longos, o erro de energia vai para um lado só, e a órbita pode encolher devagar.

Resolvemos medir em vez de só repetir o aviso. Com passo de 1 segundo, o RK4 também segurou a órbita circular e a esticada pelas mesmas 100 voltas, sem diferença visível. Nessa escala, os dois métodos servem.

O jogo ficou com o Verlet por dois motivos. Primeiro, a garantia dele vale para qualquer duração, não só para os voos que testamos. Segundo, ele é mais simples e mais barato: calcula a gravidade 2 vezes por passo, contra 4 do RK4. Num celular, isso conta.

## O relógio da física não é o relógio da tela

No celular de testes, a tela do Órbita é redesenhada cerca de 90 vezes por segundo, mas esse ritmo varia: se o celular engasga, um quadro demora mais. Se a física usasse o tempo de cada quadro, a órbita mudaria conforme o celular, e o mesmo voo daria resultados diferentes.

Por isso a física tem o próprio relógio: o passo é sempre de 1 segundo simulado. A cada quadro, o jogo calcula quantos passos cabem no tempo que passou e roda exatamente esse número.

Também tem a questão da espera. Uma órbita baixa leva 92 minutos de verdade, e ninguém quer esperar isso olhando para a tela. O jogo acelera o tempo **120 vezes**, e a mesma órbita passa em 46 segundos. Isso é uma simplificação de jogo, e o próprio jogo diz isso: o tempo anda mais rápido, mas a física continua a mesma.

Quando você aperta o botão TEMPO, que acelera para 2x, 4x ou 8x, o jogo roda **mais passos** por quadro, nunca passos maiores. Isso foi medido: rodar os mesmos passos em grupos diferentes dá exatamente a mesma trajetória, sem diferença de nem um milímetro. Já aumentar o tamanho do passo desviou a trajetória em 35 a 66 km nos voos de teste.

E o TEMPO fica bloqueado enquanto o motor está ligado. O botão do motor é lido uma vez por quadro; se cada quadro valesse 8 vezes mais tempo, a duração da queima ficaria arredondada em pedaços grandes, e um toque curto viraria uma queima comprida.

## Um bug de verdade: o foguete que não decolava

Nem tudo saiu certo de primeira. Numa das primeiras versões, o foguete funcionava no computador e não decolava no celular.

A causa era uma palavra: `UP`. No Godot, o motor do jogo, `Vector2.UP` quer dizer "para cima **na tela**". Só que na tela o eixo vertical cresce para baixo, e na física ele cresce para cima. Resultado: o código que deveria empurrar o foguete para longe da Terra empurrava em direção ao centro dela. No computador o erro não aparecia porque o primeiro movimento do mouse redefinia a mira.

Hoje existe uma regra escrita no projeto: na parte da física, ninguém usa `Vector2.UP`. A direção "para cima" é sempre calculada a partir da posição do foguete em relação ao centro do planeta.

## De onde vêm essas contas

Nenhuma dessas fórmulas foi inventada para o jogo. Elas têm séculos de história:

- **Johannes Kepler**, astrônomo alemão, estudou as observações de Marte feitas por Tycho Brahe e concluiu que as órbitas dos planetas são elipses (*Astronomia Nova*, 1609). Em 1619 (*Harmonices Mundi*), mostrou que o quadrado do tempo de uma volta é proporcional ao cubo do tamanho da órbita. É de onde vem o *r*³ dentro da fórmula de *T*.
- **Isaac Newton** explicou por que Kepler estava certo. A lei da gravitação universal, publicada nos *Principia* em 1687, é a fórmula *a* = *μ*/*r*², e as leis de Kepler saem dela. A imagem da órbita como queda que nunca chega ao chão também é dele: o "canhão de Newton", que dispara do alto de uma montanha cada vez mais rápido, até a bala dar a volta na Terra.
- **Leonhard Euler**, matemático suíço, publicou o método do passo a passo em 1768, no livro *Institutiones calculi integralis*. Foi um dos primeiros jeitos de resolver esse tipo de equação com contas repetidas, muito antes de existir computador.
- **Carl Størmer**, matemático norueguês, usou em 1907 o método que hoje chamamos de Verlet para calcular o caminho de partículas elétricas vindas do Sol no campo magnético da Terra, para entender a aurora boreal. **Loup Verlet**, físico francês, chegou ao mesmo método em 1967 para simular o movimento de moléculas, e o nome dele ficou. A forma que o Órbita usa, chamada Velocity Verlet, foi publicada por William Swope e colegas em 1982.
- **Carl Runge** (1895) e **Wilhelm Kutta** (1901), matemáticos alemães, criaram a família de métodos que leva os dois nomes. O RK4 é o mais famoso deles.

## O que dá para aprender com isso

A lição vale para além dos jogos: uma conta pode estar certa no papel e errada no computador, porque o computador anda em passos. Escolher **como** dar cada passo é tão importante quanto conhecer a lei da física.

No Órbita, você não vê nada disso na tela, e é essa a ideia. Você vê o foguete subir, a linha da trajetória se fechar e a órbita se manter volta após volta, como aconteceria no espaço.

## Fontes

- Kepler, J. *Astronomia Nova* (1609) e *Harmonices Mundi* (1619).
- Newton, I. *Philosophiæ Naturalis Principia Mathematica* (1687).
- Euler, L. *Institutiones calculi integralis*, volume 1 (1768).
- Verlet, L. "Computer experiments on classical fluids". *Physical Review* 159 (1967).
- Swope, W. C.; Andersen, H. C.; Berens, P. H.; Wilson, K. R. *Journal of Chemical Physics* 76 (1982).
- Hairer, E.; Lubich, C.; Wanner, G. "Geometric numerical integration illustrated by the Störmer–Verlet method". *Acta Numerica* 12 (2003). Conta a história do método, de Størmer a Verlet.
- Runge, C. *Mathematische Annalen* 46 (1895); Kutta, W. *Zeitschrift für Mathematik und Physik* 46 (1901).
- Valores da Terra: raio médio de 6.371 km e μ = 398.600,4418 km³/s², os mesmos usados no código do jogo.
- As medições de Euler, Verlet e RK4 foram feitas por nós, com a gravidade e o passo de 1 segundo do jogo.
