titulo: Tetris: por que a peça comprida às vezes não vem
descricao: O Tetris tem 7 peças, e não 5 nem 18. E a peça comprida podia sumir por 20 jogadas até o sorteio mudar. Contamos as peças e medimos três sorteios.
data: 2027-01-03
app: laboratorio-periodico
serie: História dos games
---
Todo mundo que já jogou Tetris conhece a cena: o buraco fundo e estreito está pronto, esperando a peça comprida, e ela não vem. Vem um quadrado, depois um S, depois outro quadrado. Parece perseguição, mas é só o sorteio. E o sorteio mudou ao longo da história do jogo justamente por causa dessa peça.

Neste artigo contamos por que o Tetris tem exatamente **7 peças**, simulamos **três jeitos de sortear** a próxima peça (2 milhões de peças em cada um) e medimos quanto tempo a peça comprida pode demorar em cada jeito.

## Um jogo feito com colchetes

O Tetris foi criado por **Alexey Pajitnov**, um engenheiro de software soviético, nas horas vagas do trabalho no **Centro de Computação Dorodnitsyn**, da Academia de Ciências, em Moscou, em meados dos anos 1980. Segundo a Wikipedia, a primeira versão ficou pronta em cerca de **três semanas**.

O computador era um **Elektronika 60**, uma cópia soviética do PDP-11 americano, programado na linguagem Pascal. Ele não tinha tela gráfica: só mostrava letras e símbolos. Por isso Pajitnov desenhou as peças com **colchetes e espaços**, cada quadradinho feito de um par de caracteres como `[]`.

![Um computador bege e preto, do tamanho de uma maleta deitada, com o nome Электроника 60М escrito em vermelho na frente](img/artigos/tetris-elektronika-60.jpg "Um Elektronika 60M, versão do computador em que o Tetris nasceu. Foto: Sergei Frolov, coleção Soviet Calculators, licença CC BY-SA 3.0, via Wikimedia Commons.")

A ideia veio de um brinquedo. Pajitnov tinha comprado um quebra-cabeça de **pentaminós**, peças formadas por cinco quadrados, e brincava com ele no escritório. Achou as 12 formas complicadas demais para um jogo rápido e reduziu a ideia para peças de quatro quadrados. O nome junta **"tetra"**, que quer dizer quatro em grego, com **tênis**, o esporte preferido dele.

![Alexey Pajitnov, de cabelo e barba grisalhos, sorrindo](img/artigos/tetris-pajitnov.jpg "Alexey Pajitnov na Game Developers Conference de 2024. Foto: Official GDC, licença CC BY 2.0, via Wikimedia Commons.")

## Por que são 7 peças

Uma peça de Tetris é um **tetraminó**: quatro quadrados iguais, colados lado com lado. Quantos existem? Depende do que se conta como "a mesma peça".

- Se girar e virar do avesso (como espelho) valem, só existem **5 formas**.
- Se só girar vale, as formas espelhadas passam a ser peças diferentes: o S e o Z são espelho um do outro, e o J e o L também. Aí são **7**.

No Tetris a peça gira, mas nunca vira do avesso. Por isso o jogo tem 7 peças: I, O, T, S, Z, J e L.

![As sete peças do Tetris em cores: I azul-claro, O amarela, T roxa, S verde, Z vermelha, J azul e L laranja](img/artigos/tetris-as-7-pecas.svg "Desenho e contagem nossos.")

Para ter certeza, escrevemos um programa que monta todas as peças possíveis, quadrado por quadrado, e descarta as repetidas. Ele confirma a conta:

| Quadrados por peça | Sem contar giro nem espelho | Girar vale, espelho não (como no Tetris) | Girar e espelhar valem |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 1 | 1 |
| 3 | 6 | 2 | 2 |
| 4 | 19 | **7** | 5 |
| 5 | 63 | 18 | **12** |

Os **12 pentaminós** do quebra-cabeça de Pajitnov estão na última linha. Se o jogo tivesse usado cinco quadrados, como no brinquedo, seriam **18 peças** diferentes caindo, muitas delas difíceis de encaixar. Com quatro, são só sete.

## Sorteio 1: totalmente ao acaso

O jeito mais simples de escolher a próxima peça é sortear uma das sete, sempre com a mesma chance, **1 em 7**, como num dado de sete faces. Era mais ou menos o que faziam as primeiras versões.

O problema é que o acaso de verdade não tem memória. A chance de a próxima peça não ser a comprida é 6 em 7. A chance de **n** peças seguidas sem nenhuma comprida é essa fração multiplicada por ela mesma **n** vezes:

$$ <var>P</var>(<var>n</var> peças sem a I) = (6/7)<sup>n</sup>

Para 20 peças, a conta dá **4,6%**. Numa partida longa, com centenas de peças, uma seca de 20 jogadas sem a peça comprida não é azar raro: acontece. A nossa simulação, com 2 milhões de peças, chegou a uma seca de **80 peças**. O mesmo acaso também repete a peça anterior em 1 de cada 7 vezes, e às vezes três ou quatro iguais seguidas.

## Sorteio 2: o Tetris do NES, de 1989

A versão da Nintendo para o NES, de 1989, tentou amenizar as repetições. Segundo a descrição do código no site tetris.wiki, o jogo sorteia um número de 0 a 7. Os números de 0 a 6 são as peças, e o 7 é um número "falso". Se sair o 7, ou a mesma peça da vez anterior, o jogo sorteia **de novo**, agora de 0 a 6, e aceita o que vier.

Com essa regra, as chances mudam:

$$ repetir a anterior: 2/8 × 1/7 = 1/28 ≈ 3,6%

$$ cada uma das outras: 1/8 + 1/28 = 9/56 ≈ 16,1%

A repetição caiu de 14,3% para 3,6%, e a nossa simulação confirma: **3,58%**. Mas a seca da peça comprida quase não melhorou. O segundo sorteio não tem memória nenhuma, e a peça I continua podendo sumir: **3,5%** das esperas chegaram a 20 peças, e a maior passou de **79**.

## Sorteio 3: o saco de 7

Os Tetris modernos usam outra ideia, chamada de **saco de 7** (em inglês, *7-bag*). Segundo o tetris.wiki, ela foi criada para o jogo *The New Tetris*, do Nintendo 64, e depois virou regra nos jogos oficiais da marca.

Funciona como tirar peças de um saco. Coloque as 7 peças dentro, embaralhe e tire uma por uma. Quando o saco esvaziar, encha de novo com as 7 e embaralhe outra vez. Assim, a cada 7 peças, cada uma aparece exatamente uma vez.

Com o saco, a pior seca possível é fácil de calcular: a peça I sai **primeiro** num saco e **por último** no saco seguinte. Entre as duas ficam as outras 6 de um saco e as outras 6 do outro: **12 peças**, nunca mais que isso. A simulação bate: nos 2 milhões de peças, a maior espera foi exatamente **12**. A repetição também ficou rara, cerca de **2%**: só acontece quando a última peça de um saco é a primeira do próximo.

![Gráfico de linhas: a porcentagem de esperas pela peça I que chegam a cada tamanho; as curvas do acaso e do NES descem devagar e passam de 20 peças, e a do saco de 7 chega a zero em 13](img/artigos/tetris-espera-da-peca-i.svg "Simulação nossa, com 2 milhões de peças em cada sorteio.")

O gráfico resume a diferença. Nos três sorteios a espera **média** é a mesma, 6 peças entre uma I e a próxima. O que muda é o pior caso. O acaso e o NES deixam a curva escorrer para a direita, e o saco de 7 corta a curva em 12.

| Sorteio | Repete a peça anterior | Esperas de 20 peças ou mais | Maior espera medida |
|---|---|---|---|
| Ao acaso | 14,3% | 4,6% | 80 peças |
| Tetris do NES (1989) | 3,6% | 3,5% | 79 peças |
| Saco de 7 | 2,0% | nenhuma | 12 peças |

O saco não é perfeito para todo mundo. Como ele garante que todas as peças apareçam, o jogador experiente consegue prever parte do que vem e planejar. Para quem joga competição, isso é uma vantagem. Para quem gostava da surpresa, é uma perda.

## O Tetris no bolso

O Tetris saiu da União Soviética e se espalhou por vários computadores e consoles. A versão que mais o popularizou foi a do **Game Boy**, lançada em 1989 no Japão e nos Estados Unidos. Segundo a Wikipedia, ela passou de **35 milhões de cópias** vendidas.

![A parte de cima de um Game Boy original, cinza, com a tela verde e o nome Nintendo GAME BOY](img/artigos/tetris-game-boy.jpg "A parte de cima do Game Boy original, de 1989. Foto: Evan Amos, domínio público, via Wikimedia Commons.")

O Tetris pertence à mesma linhagem de jogos pequenos, feitos com pouquíssima memória, que contamos em [Atari 2600: um console com 128 bytes de memória](https://iluminarapps.com/artigos/atari-2600-um-console-com-128-bytes-de-memoria/) e em [Lunar Lander, 1969: rodamos o código original](https://iluminarapps.com/artigos/lunar-lander-1969-rodamos-o-codigo-original/).

## No Laboratório Periódico

O saco de 7 é um caso de um problema clássico da programação: **embaralhar uma lista** de modo que todas as ordens tenham a mesma chance. O método mais usado tem nome, **Fisher-Yates**: anda da última posição para a primeira e troca cada item com outro, sorteado entre os que ainda não foram fixados.

O [Laboratório Periódico](https://play.google.com/store/apps/details?id=com.eduardo.laboratorioperiodico) usa exatamente esse método no **Duelo de Cartas**. No começo de cada partida, o jogo embaralha as **118 cartas** da tabela periódica com Fisher-Yates e dá 10 para você e 10 para o computador. É o mesmo algoritmo, aplicado a um saco de 118 elementos químicos em vez de 7 peças. As cartas vêm da mesma tabela de dados com fontes que o jogo usa para tudo, como contamos em [A tabela periódica virou a tela de escolha do time](https://iluminarapps.com/artigos/a-tabela-periodica-virou-a-tela-de-escolha-do-time/).

## O que dá para aprender com isso

"Aleatório" não quer dizer "justo". O acaso de verdade produz secas longas e repetições, e as pessoas sentem isso como injustiça. Os criadores de jogos aprenderam a escolher **que tipo** de aleatório querem: o do NES reduz as repetições, e o saco de 7 limita o pior caso, sem mudar a média. As três regras cabem em poucas linhas de código, e a diferença entre elas só aparece quando se mede.

Se quiser ver o Fisher-Yates embaralhando elementos químicos, o Laboratório Periódico é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratorioperiodico).

## Fontes

- Wikipedia. "Tetris": Alexey Pajitnov, Centro de Computação Dorodnitsyn, Elektronika 60 (cópia do PDP-11), Pascal, peças desenhadas com colchetes e espaços, primeira versão em cerca de três semanas, inspiração nos pentaminós, origem do nome.
- Wikipedia. "Tetris (Game Boy video game)": lançamento em 1989 e mais de 35 milhões de cópias vendidas.
- Tetris Wiki. "Tetris (NES, Nintendo)": a regra de sorteio com o segundo lance.
- Tetris Wiki. "Random Generator": o saco de 7, criado para *The New Tetris*, e o limite de 12 peças entre duas peças I.
- Código do jogo: Duelo de Cartas do Laboratório Periódico (embaralhamento Fisher-Yates das 118 cartas, 10 para cada lado).
- Contas próprias: contagem dos poliominós de 1 a 5 quadrados e simulação dos três sorteios com 2 milhões de peças cada, num script curto guardado com os arquivos do artigo.
- Fotos: Elektronika 60M por Sergei Frolov (CC BY-SA 3.0); Alexey Pajitnov por Official GDC (CC BY 2.0); Game Boy por Evan Amos (domínio público); todas via Wikimedia Commons. Gráficos: nossos.
