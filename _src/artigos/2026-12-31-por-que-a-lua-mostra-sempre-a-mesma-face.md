titulo: Por que a Lua mostra sempre a mesma face
descricao: A Lua gira, sim: uma volta a cada volta em torno da Terra. Como a maré travou esse giro, por que vemos 59% dela e o que isso tem a ver com o Órbita.
data: 2026-12-31
app: orbita
serie: Ciência dos jogos
---
Todo ser humano que já olhou para a Lua viu as mesmas manchas. As mesmas que, no Brasil, muita gente aprendeu a enxergar como São Jorge enfrentando o dragão. Nenhuma pessoa na Terra viu o outro lado da Lua com os próprios olhos antes de 1968, e só com uma nave em volta dela.

Parece que a Lua não gira. Mas é o contrário: ela gira exatamente na medida certa para esconder sempre o mesmo lado. Este artigo explica por que isso acontece, quanto da Lua dá para ver de verdade, e usa o simulador do Órbita para medir o "balanço" que deixa a gente espiar um pouquinho do lado de trás.

![Duas fotos da Lua lado a lado: à esquerda, a face que vemos da Terra, com grandes manchas escuras; à direita, a face oculta, clara e cheia de crateras, quase sem manchas escuras](img/artigos/orbita-lua-face-visivel-e-oculta.jpg "À esquerda, a face que vemos da Terra (foto: Gregory H. Revera, CC BY-SA 3.0). À direita, a face oculta, montada com imagens da sonda Lunar Reconnaissance Orbiter (NASA/GSFC/Arizona State University, domínio público). Montagem nossa, sob CC BY-SA 3.0, via Wikimedia Commons.")

## Ela gira, sim

A Lua leva cerca de **27,3 dias** para dar uma volta em torno da Terra, medindo em relação às estrelas. E leva exatamente o mesmo tempo para dar uma volta em torno de si mesma. Como os dois giros têm o mesmo ritmo, a face que estava virada para a Terra continua virada para a Terra o mês inteiro.

![Dois desenhos da Lua em quatro pontos da órbita em volta da Terra, cada uma com uma marca laranja: à esquerda, a Lua não gira e a marca aponta sempre para o mesmo lado da página; à direita, a Lua gira uma vez por volta e a marca aponta sempre para a Terra](img/artigos/orbita-lua-gira-uma-vez.svg "Se a Lua não girasse, a Terra veria todos os lados dela ao longo do mês. Girando uma vez por volta, ela mostra sempre a mesma face. Desenho nosso.")

Esse acerto tem nome: **rotação sincronizada**, ou **travamento por maré**. E não é exclusividade da Lua. Todas as dezenove luas do Sistema Solar grandes o bastante para serem redondas estão travadas assim com o seu planeta.

## Fase e volta não são a mesma coisa

Se a Lua dá uma volta em 27,3 dias, por que de uma lua cheia à outra passam uns 29,5 dias? Porque, enquanto a Lua dá a volta na Terra, a Terra anda na sua órbita em torno do Sol. Para a Lua voltar à mesma posição em relação ao Sol, e repetir a fase, ela precisa andar um pouco mais. A conta é:

$$ 1/<var>S</var> = 1/<var>P</var> − 1/<var>A</var>

*S* é o tempo entre duas luas cheias (o **mês sinódico**), *P* é o tempo de uma volta em relação às estrelas (o **mês sideral**, 27,32 dias) e *A* é o ano, 365,26 dias. A conta dá **29,53 dias**, o mês das fases que aparece nos calendários.

## A maré que travou o giro

A gravidade fica mais fraca com a distância. Por isso a Terra puxa o lado da Lua que está mais perto um pouco mais forte do que o lado mais longe. Essa diferença estica a Lua ao longo da linha que a liga à Terra e cria dois pequenos calombos, um de cada lado. É a mesma **força de maré** que a Lua faz nos nossos oceanos, só que ao contrário. Para um corpo de raio *R* a uma distância *d* de uma massa *M*, a diferença de puxão entre os dois lados é cerca de:

$$ Δ<var>a</var> ≈ 2 · <var>G</var><var>M</var> · <var>R</var> / <var>d</var><sup>3</sup>

*Δa* é a diferença de aceleração entre o lado de perto e o centro; *G* é a constante da gravitação; *M* é a massa de quem puxa; *R* é o raio de quem é puxado; e *d* é a distância entre os dois. Fizemos a conta nos dois sentidos, com os valores reais:

| | Maré |
|---|---|
| da Terra sobre a Lua | 0,0000244 m/s² |
| da Lua sobre a Terra | 0,0000011 m/s² |
| razão | a Terra estica a Lua **22 vezes** mais |

Quando a Lua girava mais depressa, no começo da história, os calombos eram arrastados pelo giro para fora da linha da Terra. A Terra puxava esses calombos de volta, e isso funcionava como um freio. O freio só para de agir quando o calombo fica parado, apontado para a Terra, ou seja, quando a Lua gira exatamente uma vez por volta. A Lua, pequena e esticada 22 vezes mais forte, chegou lá há muito tempo.

## Por que vemos 59%, e não 50%

Se o travamento fosse perfeito, veríamos exatamente metade da Lua. Mas a órbita da Lua não é um círculo: é uma elipse, com excentricidade 0,055. Pela segunda lei de Kepler, a Lua anda mais rápido quando está mais perto da Terra e mais devagar quando está mais longe. Já o giro em torno de si mesma tem ritmo constante. Os dois ficam um pouco desencontrados ao longo do mês, e a Lua parece balançar de um lado para o outro. Esse balanço se chama **libração**.

Para medir, voamos a órbita da Lua com o integrador de física do Órbita, o mesmo método Velocity Verlet do jogo, com a gravidade real da Terra e da Lua, e pusemos a Lua para girar em ritmo constante. Uma volta levou **27,28 dias** no simulador. Os 27,32 dias reais incluem o puxão do Sol, que a nossa conta deixa de fora. E a face da Lua se desviou da direção da Terra assim:

![Gráfico de dois meses: o ângulo entre a face da Lua e a direção da Terra oscila como uma onda entre mais e menos 6,3 graus, passando por zero no perigeu e no apogeu](img/artigos/orbita-libracao-da-lua.svg "Simulação nossa com a órbita elíptica da Lua e um giro de ritmo constante. O desvio chega a 6,3 graus para cada lado.")

O balanço de **6,3 graus** para cada lado que medimos é o dobro da excentricidade, convertido em graus, como a teoria prevê. Na Lua de verdade, ele chega a 7°54′, porque o Sol vai mudando a forma da órbita ao longo do ano. Há também um balanço para cima e para baixo, de uns 6,7 graus, porque o eixo da Lua é inclinado em relação ao plano da órbita. E há um efeito menor: duas pessoas em lados opostos da Terra veem a Lua de ângulos um pouco diferentes.

| Balanço | Tamanho | Causa |
|---|---|---|
| para os lados (longitude) | até 7°54′ | órbita elíptica: a velocidade muda, o giro não |
| para cima e para baixo (latitude) | cerca de 6,7° | eixo da Lua inclinado em relação à órbita |
| total visível da Terra ao longo do tempo | **59%** da superfície | soma dos balanços |

## O lado oculto não é escuro

É comum chamar a face oculta de "lado escuro da Lua", mas ele recebe tanta luz do Sol quanto o lado que vemos. Quando é lua nova para nós, é dia cheio do lado de lá. "Escuro", nesse caso, só quer dizer "desconhecido".

![Foto em preto e branco, granulada e com listras, da face oculta da Lua: um disco claro com poucas manchas escuras](img/artigos/orbita-luna3-1959.jpg "A primeira foto da face oculta, feita pela sonda soviética Luna 3 em outubro de 1959 e transmitida para a Terra. Foto: OKB-1, domínio público, via Wikimedia Commons.")

| Ano | Primeira vez |
|---|---|
| 1959 | a sonda soviética Luna 3 fotografa a face oculta, em 7 de outubro |
| 1968 | os astronautas da Apollo 8 veem a face oculta com os próprios olhos |
| 2019 | a sonda chinesa Chang'e 4 pousa na face oculta, em 3 de janeiro |

## A maré também mexe na Terra

A Lua não só foi travada pela Terra: ela também freia a Terra, devagar. A maré que a Lua levanta nos oceanos atrita com o fundo e com o giro do planeta, e o dia fica cerca de **2,3 milissegundos mais longo a cada século**. Parece pouco, mas em um milhão de anos são uns 23 segundos. Corais fósseis de uns 400 milhões de anos guardam anéis de crescimento diários e anuais, como as árvores, e mostram anos com uns 400 dias: naquela época, o dia tinha só umas 22 horas.

A energia que a Terra perde no giro vai para a Lua, que sobe devagar para uma órbita mais alta. Ela se afasta **3,8 centímetros por ano**, e isso é medido com laser. Os astronautas da Apollo 11, 14 e 15 e dois robôs soviéticos deixaram espelhos especiais na Lua. Observatórios disparam pulsos de laser até eles e cronometram a volta, como contamos em [Por que a luz do laser é tão diferente da luz de uma lâmpada](https://iluminarapps.com/artigos/por-que-a-luz-do-laser-e-tao-diferente-da-luz-de-uma-lampada/). Desde 1969, a Lua já se afastou mais de 2 metros.

![Equipamento instalado no chão da Lua: uma caixa quadrada inclinada, com a face coberta por pequenos espelhos redondos, com o módulo lunar e pegadas de astronauta em volta](img/artigos/orbita-refletor-apollo11.jpg "O conjunto de espelhos deixado pela Apollo 11 em julho de 1969, ainda usado para medir a distância da Lua com laser. Foto: NASA, domínio público, via Wikimedia Commons.")

E a Terra também vai travar com a Lua? Em teoria, sim: os dois acabariam mostrando sempre a mesma face um para o outro, como Plutão e a sua lua Caronte já fazem hoje. Mas isso levaria tanto tempo que o Sol vira uma gigante vermelha antes. Contamos mais sobre Plutão em [Por que Plutão deixou de ser planeta](https://iluminarapps.com/artigos/por-que-plutao-deixou-de-ser-planeta/).

## E no Órbita?

O [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita) tem três estágios com a Lua: o encontro (2.8), a ida e volta (3.3) e a órbita rasante (3.6). Ali há algumas **simplificações** de jogo, que o próprio jogo conta. A Lua fica a 40 mil quilômetros, e não a 384 mil, porque na distância real a Terra viraria um pontinho na tela e uma volta levaria muito tempo. Ela também não tem gravidade nos estágios de encontro, para a previsão da trajetória continuar exata.

E tem uma que este artigo revelou: no jogo, a Lua é desenhada **sem girar**. As crateras ficam sempre na mesma posição da tela, como no desenho da esquerda lá em cima. Para estar travada como a de verdade, ela teria de girar uma vez a cada volta, e mostrar sempre o mesmo lado para o planeta. É uma diferença só de desenho, que não muda nada no voo, mas agora você sabe que ela existe.

Para entender por que a Lua não cai na Terra, mesmo sendo puxada o tempo todo, leia [Por que a órbita é uma queda que nunca chega ao chão](https://iluminarapps.com/artigos/por-que-a-orbita-e-uma-queda-que-nunca-chega-ao-chao/). E para ver o caminho mais econômico entre duas órbitas, o mesmo raciocínio usado para chegar à Lua, leia [Transferência de Hohmann: o caminho mais barato até Marte](https://iluminarapps.com/artigos/transferencia-de-hohmann-o-caminho-mais-barato-ate-marte/).

## O que dá para aprender com isso

A Lua mostra sempre a mesma face não porque está parada, mas porque a maré da Terra freou o giro dela até ele bater exatamente com a volta. Esse acerto não é perfeito: a órbita elíptica e o eixo inclinado deixam a gente ver 59% dela. E a mesma maré continua trabalhando hoje, alongando os nossos dias e afastando a Lua alguns centímetros por ano, uma mudança que só dá para medir com laser e paciência.

Se quiser levar um foguete até a Lua com a física de verdade, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Wikipedia. "Tidal locking": a Lua com rotação e órbita sincronizadas, os calombos de maré, as dezenove luas redondas travadas, Plutão e Caronte, o dia 2,3 ms mais longo por século e a Terra que não chega a travar antes de o Sol virar gigante vermelha.
- Wikipedia. "Libration": 59% da superfície visível, 7°54′ em longitude por causa da excentricidade, cerca de 6,7° em latitude por causa da inclinação do eixo.
- Wikipedia. "Far side of the Moon": Luna 3 (7 de outubro de 1959), Apollo 8 (dezembro de 1968), Chang'e 4 (3 de janeiro de 2019) e o engano do "lado escuro".
- Wikipedia. "Lunar Laser Ranging experiments": afastamento de 3,8 cm por ano e os refletores da Apollo 11, 14 e 15 e dos Lunokhod 1 e 2.
- Wells, J. W. "Coral Growth and Geochronometry", *Nature* 197, 948–950 (1963): anos de cerca de 400 dias registrados em corais do Devoniano.
- NASA. *Moon Fact Sheet*: semieixo de 384.399 km, excentricidade 0,0549 e mês sideral de 27,32 dias.
- Medições e contas próprias: órbita da Lua voada com o integrador do Órbita (Velocity Verlet), libração em longitude, mês sinódico, marés nos dois sentidos e afastamento desde 1969, num script curto guardado com os arquivos do artigo. Desenho da Lua no jogo: `SpaceArt.moon`, no código do Órbita.
- Fotos: face visível por Gregory H. Revera (CC BY-SA 3.0); face oculta, NASA/GSFC/Arizona State University (domínio público); Luna 3, OKB-1 (domínio público); refletor da Apollo 11, NASA (domínio público); todas via Wikimedia Commons. Gráficos: nossos.
