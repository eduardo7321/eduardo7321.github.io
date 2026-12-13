titulo: Como o Laboratório de Fótons simula um fóton que passa por dois caminhos ao mesmo tempo
descricao: No jogo, o fóton não é uma bolinha: é uma soma de setas. Disparamos 1.000 fótons no interferômetro do jogo e todos caíram no mesmo detector.
data: 2026-12-13
app: laboratorio-de-fotons
serie: Bastidores dos jogos
---
No Laboratório de Fótons, você monta experimentos com espelhos e divisores de feixe e dispara fótons, um de cada vez. A regra mais importante do jogo é a mesma da natureza: um único fóton pode seguir dois caminhos ao mesmo tempo, e esses dois caminhos podem se apagar um ao outro.

Isso parece mágica, mas no código é uma conta bem definida. Este artigo mostra como o jogo faz essa conta e o que acontece quando colocamos o simulador do jogo para disparar milhares de fótons.

![Tela do Laboratório de Fótons com um interferômetro montado: dois divisores, dois espelhos e dois detectores](img/fotons-tela-3-interferencia.jpg "Fase de interferência no jogo: o feixe se divide no primeiro divisor e os dois caminhos se reencontram no segundo.")

## A primeira surpresa: um divisor de feixe sozinho

Um divisor de feixe é um espelho que deixa passar metade da luz e reflete a outra metade. Com um feixe forte de laser, ele divide a luz em dois feixes mais fracos. Mas o que acontece com **um** fóton, que não pode ser dividido?

Ele aparece inteiro em um lado ou no outro, sorteado. Colocamos dois detectores depois de um divisor, um de cada lado, e disparamos 1.000 fótons no simulador do jogo: **518** foram detectados de um lado e **482** do outro. A chance calculada é de 50% para cada lado; o resultado de cada disparo é um sorteio, como uma moeda.

Até aqui, daria para pensar que o fóton "escolhe" um caminho no divisor. A próxima montagem mostra que não é isso.

## O interferômetro: 1.000 fótons, 1.000 no mesmo detector

Agora juntamos os dois caminhos de novo. Depois do primeiro divisor, dois espelhos levam os dois feixes até um segundo divisor, e depois dele há dois detectores, A e B. Essa montagem se chama **interferômetro de Mach-Zehnder**.

Se cada fóton escolhesse um caminho no primeiro divisor, o segundo divisor faria outro sorteio, e cada detector receberia metade dos fótons. Não é o que acontece. No simulador do jogo:

| Montagem | Detector A | Detector B | Peça no caminho de cima |
|---|---|---|---|
| Só um divisor (dois detectores) | 518 | 482 | não tem |
| Interferômetro | 1.000 | 0 | não tem |
| Interferômetro com atrasador | 0 | 1.000 | atrasador (vidro) |
| Interferômetro com detector "espiando" | 270 | 212 | 518 no detector espião |
| Interferômetro com bomba | 25% | 25% | 50% de explosão |

Os números são contagens de 1.000 fótons disparados, sorteados com as probabilidades que o jogo calcula, exceto na linha da bomba, que mostra as probabilidades calculadas. O detector B fica **sempre** em silêncio no interferômetro simples. Os dois caminhos chegam a ele e se cancelam. Para entender por quê, é preciso ver como o jogo representa o fóton.

## O fóton do jogo é uma soma de setas

O jogo não guarda "onde está a bolinha". Ele guarda, em cada casa do tabuleiro, uma **amplitude**: um número que dá para imaginar como uma seta, com tamanho e direção. É a mesma imagem que o físico Richard Feynman usava para explicar a luz.

Tecnicamente, essas setas são números complexos, e no código cada uma é guardada como um par de números. Como a luz também tem polarização (a direção em que ela vibra), cada casa guarda duas setas, uma para a polarização horizontal e outra para a vertical.

A cada passo, a onda inteira anda uma casa, e cada peça mexe nas setas de um jeito:

- **Espelho:** inverte a seta (multiplica por −1).
- **Divisor de feixe:** a parte que passa reto fica com a seta encolhida; a parte refletida fica encolhida **e** girada um quarto de volta.
- **Atrasador (placa de vidro):** gira a seta sem mudar o caminho; o atrasador padrão dá meia volta.
- **Detector ou bomba:** absorve tudo o que chega.

No divisor, as contas são estas:

$$ <var>passa</var> = 1/√2 &nbsp;&nbsp;&nbsp;&nbsp; <var>reflete</var> = <var>i</var>/√2

O 1/√2 (cerca de 0,707) é o quanto a seta encolhe. O *i* é o número imaginário, que aqui faz exatamente uma coisa: girar a seta um quarto de volta. Por que 1/√2, e não 1/2? Por causa da regra que transforma seta em chance.

## Da seta para a chance

Quando o fóton chega a um detector, a chance de ele ser detectado ali é o tamanho da seta ao quadrado:

$$ <var>P</var> = |<var>A</var>|<sup>2</sup>

*P* é a probabilidade e *A* é a amplitude, a seta que chegou ao detector; as barras indicam o tamanho dela. Essa é a **regra de Born**, proposta pelo físico Max Born em 1926. Como (1/√2)² = 1/2, cada lado do divisor fica com 50%, que é o que medimos na primeira montagem.

A parte decisiva é a **ordem**: o jogo primeiro **soma** as setas que chegam à mesma casa, na mesma direção e no mesmo passo, e só depois calcula o quadrado. Há um comentário no código do jogo que resume tudo: "somar antes de medir é o que produz interferência".

No interferômetro, cada detector recebe duas setas, uma de cada caminho. Seguindo as regras das peças, as duas setas que chegam ao detector A apontam para o mesmo lado e se somam:

$$ <var>A</var><sub>A</sub> = −<var>i</var>/2 + (−<var>i</var>/2) = −<var>i</var> &nbsp;&nbsp;&nbsp;&nbsp; <var>P</var><sub>A</sub> = |−<var>i</var>|<sup>2</sup> = 1

No detector B, as duas setas têm o mesmo tamanho e sentidos opostos, e se anulam:

$$ <var>A</var><sub>B</sub> = 1/2 + (−1/2) = 0 &nbsp;&nbsp;&nbsp;&nbsp; <var>P</var><sub>B</sub> = 0

Os índices A e B dizem de qual detector é cada seta. Se o jogo calculasse a chance de cada caminho separadamente e somasse as chances, teria 1/4 + 1/4 = 1/2 em cada detector, como numa moeda. Somar as setas antes dá 100% e 0%. É essa diferença que o jogo inteiro ensina.

## Girando um dos caminhos

O atrasador é uma placa de vidro no caminho de cima. Ele não desvia a luz, só gira a seta dela. Variando o quanto ela gira, de 0 a 360 graus, o simulador do jogo mostra a chance em cada detector:

![Gráfico: chance de cada detector conforme o atraso no caminho de cima, de 0 a 360 graus](img/artigos/fotons-interferencia.svg "Medido com o simulador do jogo, de 10 em 10 graus. Sem atraso, tudo vai para o detector A; com meia volta (180°), tudo vai para o B; com um quarto de volta (90°), metade para cada.")

A curva segue uma fórmula simples:

$$ <var>P</var><sub>A</sub> = cos<sup>2</sup>(<var>φ</var>/2)

*φ* (a letra grega "fi") é o ângulo que o atrasador gira a seta, e cos é o cosseno, que vai de 1 a −1 conforme o ângulo. Com *φ* = 0°, cos²(0°) = 1 e tudo vai para o A; com *φ* = 180°, cos²(90°) = 0 e tudo vai para o B. Os 37 pontos que o jogo calculou batem com a fórmula até a sexta casa decimal.

## Quem espia, muda

E se colocarmos um detector no caminho de cima, para saber por onde o fóton passou? O jogo responde como a natureza: a interferência some. Na tabela, o detector espião pega metade dos fótons (518 de 1.000), e os que passam pelo outro caminho se dividem entre A e B (270 e 212), porque agora só chega uma seta a cada detector, e não há mais nada para cancelar.

Com uma **bomba** no lugar do detector espião, a conta é a mesma, e aparece um resultado famoso. Em 25% das vezes, o fóton é detectado em B, o detector que ficava sempre em silêncio. Só existe uma explicação: o outro caminho estava bloqueado. Ou seja, descobrimos que a bomba está lá **sem que o fóton tenha passado por ela**. É o teste de bombas de Elitzur e Vaidman, que no jogo vira o capítulo "A Bomba Silenciosa".

![Tela do Laboratório de Fótons com uma bomba num dos caminhos do interferômetro](img/fotons-tela-4-bomba.jpg "No capítulo da bomba, o objetivo é descobrir onde ela está sem explodir nada.")

## Decisões de projeto que vieram da física

Algumas regras do jogo nasceram de escolhas que tivemos de fazer ao escrever o simulador:

- **Caminhos de tamanhos diferentes não interferem.** No jogo, o fóton se comporta como um pacote de onda curto: setas que chegam à mesma casa em passos diferentes não se somam. Isso é física real, e virou desafio: na fase "Na hora certa", do último capítulo, o caminho mais curto dá 50% e 50%, e o jogador precisa descobrir que os dois braços têm de ter o mesmo tamanho.
- **O detector mostra "?" antes do disparo.** Numa decisão de 13 de setembro de 2026, as porcentagens calculadas deixaram de aparecer nas fases. O jogador aperta "Disparar 100", ouve os cliques e vê a contagem crescer, como num laboratório. Por isso a contagem nunca dá exatamente 50 e 50: cada fóton é um sorteio, como os 518 e 482 da tabela.
- **Zero nem sempre é zero no computador.** Quando duas setas se cancelam, a conta pode deixar restos minúsculos, como 0,00000000000000001. O simulador descarta qualquer parte com chance menor que um trilionésimo, para que um cancelamento perfeito não vire um fóton fantasma.
- **Toda fase tem a solução conferida.** Os testes automáticos do jogo verificam que a solução de cada fase funciona e vale três estrelas. As fases difíceis do último capítulo foram conferidas por busca exaustiva, testando todas as combinações de até 4 peças, para não haver atalho.

## De onde vem essa física

- **Thomas Young**, médico e físico inglês, mostrou entre 1801 e 1803 que a luz que passa por duas fendas forma faixas claras e escuras na parede. Era a interferência, e parecia provar que a luz é onda.
- **Albert Einstein** propôs em 1905 que a luz chega em pacotes de energia, para explicar o efeito fotoelétrico; foi por esse trabalho que ganhou o Nobel de 1921. O nome **fóton** foi sugerido pelo químico Gilbert Lewis em 1926.
- **Ludwig Zehnder** (1891) e **Ludwig Mach** (1892) descreveram o interferômetro que leva os nomes dos dois, o mesmo do jogo.
- **Max Born** propôs em 1926 a regra de que a chance é o quadrado da amplitude.
- **Philippe Grangier, Gérard Roger e Alain Aspect** fizeram em 1986 o experimento com um fóton de cada vez num interferômetro: cada fóton chega inteiro a um detector, e mesmo assim a interferência aparece. Aspect ganhou o Nobel de Física de 2022.
- **Avshalom Elitzur e Lev Vaidman** propuseram o teste da bomba em 1993. Dois anos depois, Paul Kwiat e colegas o realizaram em laboratório.

## O que dá para aprender com isso

A diferença entre o mundo quântico e o do dia a dia está numa ordem de operações: somar as setas e depois elevar ao quadrado, em vez de somar as chances. O Laboratório de Fótons faz exatamente essa conta, e nada além dela. Por isso o jogador vê no tabuleiro o mesmo resultado que os físicos veem em laboratório.

## Fontes

- Feynman, R. P. *QED: A estranha teoria da luz e da matéria* (1985). A explicação da luz com setas.
- Young, T. "On the theory of light and colours", *Philosophical Transactions of the Royal Society* (1802), e a palestra de 1803 sobre as duas fendas.
- Einstein, A. "Sobre um ponto de vista heurístico a respeito da produção e transformação da luz", *Annalen der Physik* 17 (1905).
- Lewis, G. N. "The conservation of photons", *Nature* 118 (1926).
- Zehnder, L. *Zeitschrift für Instrumentenkunde* 11 (1891); Mach, L. *Zeitschrift für Instrumentenkunde* 12 (1892).
- Born, M. *Zeitschrift für Physik* 37 (1926).
- Grangier, P.; Roger, G.; Aspect, A. *Europhysics Letters* 1 (1986).
- Elitzur, A. C.; Vaidman, L. "Quantum mechanical interaction-free measurements", *Foundations of Physics* 23 (1993).
- Kwiat, P. et al. "Interaction-free measurement", *Physical Review Letters* 74 (1995).
- As medições foram feitas por nós, rodando o simulador do Laboratório de Fótons com 1.000 fótons por montagem.
