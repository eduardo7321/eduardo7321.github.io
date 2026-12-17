titulo: Transferência de Hohmann: o caminho mais barato até Marte
descricao: Por que as viagens a Marte saem a cada 26 meses e levam uns 8 meses. Fizemos a conta e medimos a mesma manobra no Órbita: 2,94 km/s na teoria, 2,95 no jogo.
data: 2026-12-20
app: orbita
serie: Ciência dos jogos
---
Em 30 de julho de 2020, um foguete Atlas V decolou da Flórida levando o robô Perseverance para Marte. Ele pousou em 18 de fevereiro de 2021, quase sete meses depois. Nesse mesmo mês de julho, mais duas missões partiram para Marte: a dos Emirados Árabes Unidos e a da China.

Não foi coincidência. As viagens a Marte saem em grupos, a cada 26 meses, porque só nessas épocas existe um caminho barato. Esse caminho tem nome: **transferência de Hohmann**. Este artigo explica de onde ele vem, faz as contas e mostra a mesma manobra no Órbita, onde o estágio 4.1 pede exatamente isso.

![Foguete Atlas V subindo entre as torres da plataforma de lançamento, com uma nuvem de fumaça e chamas embaixo, em céu azul](img/artigos/orbita-lancamento-mars2020.jpg "O lançamento da missão Mars 2020, com o robô Perseverance, no Cabo Canaveral, em 30 de julho de 2020. Foto: NASA/Tony Gray e Tim Powers (domínio público).")

## Não dá para apontar e ir

A primeira ideia de quem nunca pensou nisso é apontar o foguete para Marte e acelerar. Não funciona, por dois motivos.

O primeiro é que você já está andando muito rápido. A Terra dá a volta no Sol a quase **30 km/s**, e você vai junto. Qualquer viagem começa nessa órbita, e mudar uma velocidade tão grande de direção custaria uma fortuna em combustível.

O segundo é que Marte também anda. Mirar onde ele está agora é chegar onde ele **estava**.

A saída é aproveitar a órbita em vez de lutar contra ela. Como contamos em [Por que a órbita é uma queda que nunca chega ao chão](https://iluminarapps.com/artigos/por-que-a-orbita-e-uma-queda-que-nunca-chega-ao-chao/), acelerar a favor do movimento não faz o foguete "ir para a frente": faz o outro lado da órbita subir. Acelerando na órbita da Terra, o lado oposto da sua órbita em volta do Sol se afasta, até encostar na órbita de Marte.

## Meia elipse

Em 1925, o engenheiro alemão **Walter Hohmann** publicou um livro chamado *Die Erreichbarkeit der Himmelskörper* ("A acessibilidade dos corpos celestes"). Nele, mostrou qual é o jeito de passar de uma órbita circular para outra gastando o mínimo de combustível com duas queimas: uma **meia elipse** que encosta na órbita de dentro num ponto e na de fora no ponto oposto.

![Diagrama em escala: o Sol no centro, a órbita da Terra e a de Marte, e a meia elipse tracejada que vai da Terra na partida até Marte na chegada, com as duas queimas e o ângulo de 44 graus](img/artigos/orbita-hohmann-terra-marte.svg "A transferência de Hohmann da Terra para Marte, em escala. Na partida, Marte precisa estar 44° à frente da Terra.")

A viagem tem dois empurrões:

- **1ª queima, na órbita da Terra:** acelerar a favor do movimento até o ponto mais distante do Sol, o **afélio**, chegar à órbita de Marte.
- **2ª queima, na chegada:** lá longe, a nave está mais lenta que Marte. Acelerar de novo iguala as velocidades, e a nave passa a acompanhar o planeta.

A velocidade em cada ponto sai da **equação vis-viva**, a mesma que o Órbita usa para prever as trajetórias:

$$ <var>v</var><sup>2</sup> = <var>μ</var> (2/<var>r</var> − 1/<var>a</var>)

*v* é a velocidade da nave, *r* é a distância até o Sol naquele ponto, *a* é o semieixo maior da órbita (metade do comprimento da elipse) e *μ* (a letra grega "mi") é a constante gravitacional do Sol: a constante de Newton vezes a massa do Sol, 1,327 × 10²⁰ m³/s². Para uma órbita circular, *a* = *r*, e a fórmula vira *v*² = *μ*/*r*.

## As contas da viagem

A Terra está a 1 UA do Sol (uma **unidade astronômica**, cerca de 150 milhões de quilômetros) e Marte, em média, a 1,52 UA. A elipse de transferência vai de uma à outra, então o semieixo maior é a média das duas:

$$ <var>a</var> = (1 + 1,52) / 2 = 1,26 UA

Com a equação vis-viva, calculamos a velocidade em cada ponto da viagem:

| Ponto | Velocidade |
|---|---|
| Terra na órbita dela (1 UA) | 29,78 km/s |
| Nave logo depois da 1ª queima, no periélio da elipse | 32,73 km/s |
| Nave ao chegar à órbita de Marte, no afélio da elipse | 21,48 km/s |
| Marte na órbita dele (1,52 UA) | 24,13 km/s |

A diferença entre a primeira e a segunda linha é o custo da partida: **2,94 km/s**. A diferença entre as duas últimas é o custo da chegada: **2,65 km/s**. Esse custo em mudança de velocidade, que é o que o combustível compra, se chama **delta-v**.

E quanto tempo dura a viagem? A nave percorre meia elipse, e a terceira lei de Kepler diz quanto tempo isso leva:

$$ <var>t</var> = π √(<var>a</var><sup>3</sup> / <var>μ</var>)

*t* é a duração da meia volta, π é o número pi (3,14...) e *a* e *μ* são os mesmos de antes. O resultado é **259 dias**, cerca de oito meses e meio.

## A janela: Marte 44 graus à frente

Durante esses 259 dias, Marte anda pela órbita dele. Para que os dois cheguem ao mesmo lugar ao mesmo tempo, na partida Marte tem de estar **44 graus à frente** da Terra, medidos a partir do Sol. Esse alinhamento é a **janela de lançamento**.

A Terra dá a volta no Sol mais depressa que Marte, então o ângulo entre os dois vai mudando, e o mesmo alinhamento só se repete depois de:

$$ <var>T</var><sub>sin</sub> = 1 / (1/<var>T</var><sub>Terra</sub> − 1/<var>T</var><sub>Marte</sub>)

*T*, com o índice "Terra", é o ano da Terra (1 ano), *T* com o índice "Marte" é o ano de Marte (1,88 ano), e *T* com o índice "sin" é o **período sinódico**, o tempo até a Terra "dar uma volta a mais" que Marte. O resultado é **780 dias**: cerca de 26 meses. Por isso, em julho de 2020, três missões saíram juntas, e por isso a janela seguinte só abriu em 2022.

## A mesma manobra no Órbita

No Órbita, a fase 4 se passa em volta do Sol, e o estágio 4.1, **JANELA PARA MARTE**, pede exatamente a transferência de Hohmann. O jogador já começa na órbita da Terra, a 29,8 km/s, espera Marte ficar uns 44 graus à frente, com o ângulo mostrado no painel, acelera até o afélio chegar a 1,52 UA e solta.

![Duas telas do Órbita no estágio 4.1: a nave na meia elipse entre a órbita da Terra e a de Marte, com o afélio marcado em 1,53 UA, e a tela de missão cumprida explicando a transferência de Hohmann](img/artigos/orbita-janela-para-marte.jpg "O estágio 4.1 do Órbita: a meia elipse até Marte e a tela de vitória, que lembra que a janela real abre a cada 26 meses.")

Para conferir se o jogo faz a conta direito, rodamos o piloto automático do botão DICA nos cinco estágios da fase 4, com o mesmo avaliador que julga o jogador, e medimos quanto combustível cada um gastou. O piloto é um pequeno algoritmo que espera a janela, acelera até o afélio certo e solta (aprenda sobre algoritmos em [software.iluminarapps.com](https://software.iluminarapps.com/)).

| Estágio | Manobra | Delta-v medido no jogo | Conta de Hohmann |
|---|---|---|---|
| 4.1 Janela para Marte | partida da Terra para Marte | 2,95 km/s | 2,94 km/s |
| 4.2 Vênus por dentro | partida da Terra para Vênus, freando | 2,50 km/s | 2,50 km/s |
| 4.3 De volta para casa | partida de Marte para a Terra | 2,65 km/s | 2,65 km/s |

A diferença no 4.1 é de 0,01 km/s, porque o motor do jogo não liga e desliga num instante: ele queima por quadros, e o último quadro passa um pouquinho do ponto. Com o tanque padrão, a viagem até Marte usa só 17,9% do combustível.

Repare também no 4.2: para ir até **Vênus**, que fica mais perto do Sol, a manobra é **frear**. Perdendo velocidade, a nave cai em direção ao Sol, e o lado oposto da órbita desce até encostar na de Vênus. A viagem de volta de Marte (4.3) custa 2,65 km/s, o mesmo valor da 2ª queima da ida, porque é o mesmo caminho percorrido ao contrário.

## O que no jogo é simplificação

O Órbita separa sempre o que é física real do que é ajuste de jogo, e na fase 4 a lista é esta:

- **Maquete do sistema solar.** As distâncias e os tempos são divididos pelo mesmo fator, 1.578. Assim, as **velocidades ficam reais** e o delta-v da tabela é o de verdade, mas a viagem de oito meses cabe em minutos.
- **Planetas sem gravidade.** Na fase 4, a Terra e Marte não puxam a nave. Por isso a partida custa 2,94 km/s. Na vida real, um foguete sai de uma órbita baixa em volta da Terra e precisa vencer também a gravidade dela: a partir de 300 km de altitude, a conta dá cerca de **3,6 km/s**.
- **Chegar perto basta.** O jogo dá a vitória a quem passa a menos de 0,08 UA de Marte, uma distância 20 vezes maior que a região onde a gravidade de Marte realmente manda. Sem essa folga, a janela pediria precisão de décimo de grau com o polegar. Pelo mesmo motivo, o jogo não cobra a 2ª queima.
- **Órbitas redondas e no mesmo plano.** A órbita real de Marte é um pouco alongada e inclinada em relação à da Terra. As missões reais saem de pontos levemente diferentes e por isso não seguem uma Hohmann perfeita.

## As viagens de verdade

As sondas reais seguem caminhos parecidos com o de Hohmann, mas raramente iguais. Gastando um pouco mais de combustível, dá para encurtar a viagem; aproveitando a posição de Marte na órbita alongada dele, às vezes ela fica mais barata.

| Missão | Partida | Chegada a Marte | Viagem |
|---|---|---|---|
| Mariner 4 (passou perto) | 28/11/1964 | 14/07/1965 | 228 dias |
| Viking 1 (entrou em órbita) | 20/08/1975 | 19/06/1976 | 304 dias |
| Curiosity (pousou) | 26/11/2011 | 06/08/2012 | 254 dias |
| Perseverance (pousou) | 30/07/2020 | 18/02/2021 | 203 dias |

Todas ficam perto dos 259 dias da conta de Hohmann, e todas saíram dentro de uma janela.

## O que dá para aprender com isso

No espaço, o caminho mais curto não é o mais barato. A nave não vai em linha reta até Marte: ela dá meia volta em torno do Sol, subindo devagar, e chega no lugar onde Marte vai estar. Quem decide a viagem não é o motor, e sim a gravidade do Sol, e o trabalho do piloto é empurrar na hora certa.

Se quiser tentar acertar a janela com o próprio polegar, o estágio 4.1 está no Órbita, [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita). E, para ver como o jogo calcula a trajetória passo a passo, leia [Como o Órbita calcula a trajetória do foguete](https://iluminarapps.com/artigos/como-o-orbita-calcula-a-trajetoria-do-foguete/).

## Fontes

- Hohmann, W. *Die Erreichbarkeit der Himmelskörper* (Munique: Oldenbourg, 1925).
- NASA Jet Propulsion Laboratory. *Basics of Space Flight*, capítulo 4 ("Interplanetary Trajectories"): transferência de Hohmann e janelas de lançamento.
- NASA: páginas das missões Mariner 4, Viking 1, Mars Science Laboratory (Curiosity) e Mars 2020 (Perseverance), para as datas de partida e chegada.
- IAU (2012): valor da unidade astronômica; constante gravitacional do Sol (*μ* = 1,327 × 10²⁰ m³/s²) e semieixo maior de Marte (1,5237 UA), do JPL.
- Medições próprias: o piloto da DICA do Órbita voando os estágios 4.1 a 4.5 com o avaliador do jogo, e um script com as contas de Hohmann; os dois estão guardados com os arquivos do artigo.
- Foto do lançamento: NASA/Tony Gray e Tim Powers, "Mars 2020 Liftoff" (KSC-20200730-PH-AWG02_0025), domínio público.
