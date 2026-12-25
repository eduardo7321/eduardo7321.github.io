titulo: O GPS do seu celular precisa da relatividade de Einstein
descricao: O relógio de um satélite de GPS adianta 38 microssegundos por dia. Sem a correção de Einstein, o mapa erraria uns 11 km por dia. Fizemos as contas.
data: 2026-12-24
app: orbita
serie: Ciência dos jogos
---
Quando você abre o mapa no celular e vê a bolinha azul no lugar certo da rua, está usando duas teorias de Albert Einstein. Parece exagero, mas não é: sem a **relatividade**, o GPS acumularia um erro de mais de 10 quilômetros por dia e ficaria inútil em pouco tempo.

Este artigo explica como o GPS descobre onde você está, por que os relógios dos satélites andam num ritmo diferente dos nossos e quanto isso dá em números. Para conferir a órbita, voamos um satélite de GPS no simulador do Órbita.

![Ilustração de um satélite de GPS em órbita: um corpo central com antenas apontadas para a Terra e dois grandes painéis solares abertos dos lados, com a Terra azul ao fundo](img/artigos/orbita-satelite-gps.jpg "Ilustração de um satélite de GPS do bloco IIF em órbita. Imagem: NASA (domínio público), via Wikimedia Commons.")

## Medir distância com o tempo

O GPS é uma rede de satélites dos Estados Unidos: pelo menos 24, e hoje cerca de 30 em funcionamento, a uns 20 mil quilômetros de altitude. Cada um leva **relógios atômicos** muito precisos e transmite, sem parar, uma mensagem com a hora exata em que ela saiu e a posição do satélite.

O seu celular só escuta. Quando a mensagem chega, ele compara a hora de envio com a hora de chegada e sabe quanto tempo o sinal levou. Como o sinal viaja à velocidade da luz, o tempo vira distância:

$$ <var>d</var> = <var>c</var> · Δ<var>t</var>

*d* é a distância até o satélite, *c* é a velocidade da luz, quase 300 mil quilômetros por segundo, e Δ*t* é o tempo que o sinal levou para chegar. Com a distância até um satélite, você sabe que está em algum ponto de uma esfera em volta dele. Com três satélites, as três esferas se cruzam num ponto. O celular usa **quatro**, porque o relógio dele é comum, e o quarto satélite serve para descobrir também o erro desse relógio.

O problema está no tamanho de *c*. Como a luz é muito rápida, um erro minúsculo no tempo vira um erro grande na distância: **um milionésimo de segundo**, um microssegundo, dá **300 metros**. Para acertar a sua posição em poucos metros, os relógios dos satélites precisam concordar com uma precisão de alguns bilionésimos de segundo.

## A órbita do GPS, no simulador do Órbita

Os satélites de GPS ficam a cerca de 26.560 km do centro da Terra. Pegamos o integrador de física do Órbita, o mesmo método Velocity Verlet, com passo de 1 segundo e a gravidade real da Terra, e voamos uma órbita circular nessa distância:

| Órbita | Velocidade | Uma volta (medida no simulador) |
|---|---|---|
| Estação Espacial Internacional, 400 km de altitude | 7,67 km/s | 1 h 32 min |
| Satélite de GPS, 26.560 km do centro | 3,87 km/s | 11 h 58 min |

As 11 horas e 58 minutos não são acaso: é meio **dia sideral**, o tempo que a Terra leva para girar uma vez em relação às estrelas. Assim, cada satélite passa sobre os mesmos lugares duas vezes por dia. A velocidade sai da mesma conta que usamos no artigo [Por que a órbita é uma queda que nunca chega ao chão](https://iluminarapps.com/artigos/por-que-a-orbita-e-uma-queda-que-nunca-chega-ao-chao/): quanto mais longe da Terra, mais devagar se anda em órbita.

Essa velocidade de quase 4 km/s e essa altura de 20 mil quilômetros são justamente o que mexe com o tempo.

## Primeiro efeito: quem anda rápido envelhece devagar

Em 1905, Einstein publicou a **relatividade restrita**. Uma das consequências é que um relógio em movimento anda mais devagar do que um relógio parado, visto por quem está parado. O efeito é pequeno nas velocidades do dia a dia, mas existe:

$$ Δ<var>t</var>/<var>t</var> ≈ −<var>v</var><sup>2</sup> / (2<var>c</var><sup>2</sup>)

Δ*t*/*t* é a fração de tempo que o relógio ganha ou perde, *v* é a velocidade do relógio e *c* é a velocidade da luz. O sinal negativo quer dizer que o relógio atrasa. Com *v* = 3,87 km/s, a conta dá um atraso de **7,2 microssegundos por dia**.

## Segundo efeito: gravidade mais fraca, tempo mais rápido

Em 1915, Einstein publicou a **relatividade geral**, a teoria da gravidade. Ela diz que o tempo passa mais devagar perto de uma massa grande. No chão, mais perto do centro da Terra, o tempo corre um pouquinho mais devagar do que lá em cima, onde a gravidade é mais fraca:

$$ Δ<var>t</var>/<var>t</var> ≈ (<var>G</var><var>M</var>/<var>c</var><sup>2</sup>) · (1/<var>R</var> − 1/<var>r</var>)

*G* é a constante da gravitação, *M* é a massa da Terra (o produto *GM* é o mesmo número que o Órbita usa em toda a física do jogo), *R* é o raio da Terra, onde estamos, e *r* é a distância do satélite ao centro da Terra. Agora o sinal é positivo: o relógio do satélite **adianta**, e a conta dá **45,7 microssegundos por dia**.

## O saldo: 38 microssegundos por dia

Somando os dois efeitos:

$$ −7,2 + 45,7 = +38,5 microssegundos por dia

O relógio do satélite adianta cerca de 38 microssegundos por dia em relação a um relógio no chão. Parece nada, mas é aqui que a velocidade da luz cobra o preço:

$$ 38,5 × 10<sup>−6</sup> s × 300.000 km/s ≈ 11,5 km

Se ninguém corrigisse, a posição calculada pelo GPS se afastaria da real em cerca de **11 quilômetros a cada dia**. Em uma semana, o mapa colocaria você em outra cidade.

O efeito depende da altura da órbita, e muda de sinal. Perto da Terra, a velocidade ganha, e o relógio atrasa; mais longe, a gravidade mais fraca ganha, e o relógio adianta:

![Gráfico: quanto um relógio em órbita circular adianta ou atrasa por dia, conforme a altitude. A curva começa negativa, cruza o zero perto de 3.186 km e sobe: a Estação Espacial fica em −24,7, o GPS em +38,5 e a órbita geoestacionária em +46,5 microssegundos por dia](img/artigos/orbita-relogio-em-orbita.svg "Na Estação Espacial, o relógio atrasa uns 25 microssegundos por dia; no GPS, adianta uns 38. Os dois efeitos empatam numa órbita de 3.186 km de altitude.")

## Como o GPS se corrige

A solução foi decidida antes mesmo de o sistema existir. Os relógios atômicos dos satélites são ajustados, ainda no chão, para andar **um pouquinho mais devagar**. A frequência de referência do sistema é de 10,23 megahertz, e os relógios dos satélites são regulados para 10,22999999543 megahertz. Lá em cima, com a relatividade somada, eles marcam exatamente o ritmo certo.

A diferença está na décima casa decimal: uma parte em 2,2 bilhões. É a nossa conta de 38,5 microssegundos por dia, escrita como fração. Além desse ajuste fixo, o receptor faz uma pequena correção a mais, porque as órbitas não são perfeitamente circulares e o satélite ora está um pouco mais perto, ora um pouco mais longe da Terra.

Em 1977, antes dos primeiros satélites de GPS, um satélite de teste chamado NTS-2 levou um relógio atômico de césio para o espaço. Durante os primeiros 20 dias, os engenheiros deixaram o relógio sem correção nenhuma e mediram quanto ele adiantava. O resultado confirmou a previsão de Einstein.

## O Órbita usa Newton, e tudo bem

O Órbita calcula as trajetórias com a gravidade de **Newton**, sem relatividade. Isso é uma escolha consciente, e a conta deste artigo mostra por quê. A relatividade muda o ritmo dos relógios em partes por bilhão, o que é enorme para um sistema que mede distância pela luz, mas desprezível para a forma de uma órbita: nas velocidades dos foguetes, a trajetória de Newton e a de Einstein ficam praticamente coladas.

Ou seja, para pilotar um foguete, Newton basta. Para saber onde você está com precisão de metros usando relógios, não basta. Separar o que importa em cada caso é uma parte grande do trabalho de quem faz simulação (aprenda sobre algoritmos e simulação em [software.iluminarapps.com](https://software.iluminarapps.com/)). Para ver como o Órbita calcula cada passo da trajetória, leia [Como o Órbita calcula a trajetória do foguete](https://iluminarapps.com/artigos/como-o-orbita-calcula-a-trajetoria-do-foguete/).

## O tempo medido de verdade

![Retrato em preto e branco de Albert Einstein em 1921, com cabelo grisalho e bigode, de terno, olhando para o lado](img/artigos/orbita-einstein-1921.jpg "Albert Einstein durante uma palestra em Viena, em 1921. Foto: Ferdinand Schmutzer (restauração de Adam Cuerden), domínio público, via Wikimedia Commons.")

A relatividade do tempo não ficou só no papel. Ela foi medida várias vezes, com precisão cada vez maior:

| Ano | Experimento | O que mediu |
|---|---|---|
| 1905 | Einstein publica a relatividade restrita | relógios em movimento atrasam |
| 1915 | Einstein publica a relatividade geral | relógios mais perto de uma massa atrasam |
| 1959 | Pound e Rebka, numa torre de 22,5 m na Universidade Harvard | a luz que desce a torre muda de frequência, como a teoria previa |
| 1971 | Hafele e Keating levam relógios atômicos em aviões comerciais em volta do mundo | os relógios dos aviões se desencontram dos que ficaram no chão |
| 1976 | Gravity Probe A, um relógio atômico num foguete a 10 mil km de altura | o relógio adianta com a altura, de acordo com a teoria com precisão melhor que 0,01% |
| 1977 | satélite NTS-2 | o relógio em órbita adianta como a conta do GPS prevê |

## O que dá para aprender com isso

O tempo não passa igual para todo mundo. Ele depende da velocidade e da gravidade, e a diferença, embora minúscula, aparece toda vez que um sistema depende de relógios muito precisos. O GPS é o exemplo mais comum disso: uma teoria que parecia só filosofia em 1905 é hoje parte do que guia carros, aviões e entregas pelo mapa do celular.

Se quiser pilotar órbitas de verdade, da órbita baixa até o sistema solar, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Ashby, N. "Relativity in the Global Positioning System", *Living Reviews in Relativity* 6, 1 (2003): os efeitos de −7, +45 e +38 microssegundos por dia, a frequência de 10,22999999543 MHz e o teste do NTS-2.
- GPS.gov (governo dos Estados Unidos). *Space Segment*: número de satélites, altitude e período das órbitas.
- Pound, R. V.; Rebka, G. A. "Apparent Weight of Photons", *Physical Review Letters* 4, 337 (1960).
- Hafele, J. C.; Keating, R. E. "Around-the-World Atomic Clocks", *Science* 177, 166–170 (1972).
- Vessot, R. F. C. e outros. "Test of Relativistic Gravitation with a Space-Borne Hydrogen Maser", *Physical Review Letters* 45, 2081 (1980): o Gravity Probe A.
- Medições e contas próprias: órbita do GPS voada com o integrador do Órbita (Velocity Verlet, passo de 1 s) e as contas de relatividade num script curto, guardados com os arquivos do artigo.
- Ilustração do satélite: NASA, "GPS Satellite NASA art-iif.jpg", domínio público. Foto de Einstein: Ferdinand Schmutzer, 1921, restauração de Adam Cuerden, domínio público; ambas via Wikimedia Commons.
