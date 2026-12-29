titulo: Lunar Lander, 1969: rodamos o código original e achamos o pouso perfeito
descricao: Um jogo de texto de 1969 que já tinha a equação do foguete. Refizemos o programa, conferimos a física e buscamos o pouso perfeito: sobram 117 libras.
data: 2027-01-01
app: orbita
serie: História dos games
---
No outono de 1969, poucos meses depois de a Apollo 11 pousar na Lua, um estudante da escola de ensino médio de Lexington, nos Estados Unidos, escreveu um jogo sobre isso. Jim Storer usou o computador da escola, um PDP-8, e a linguagem FOCAL. O jogo não tinha tela nem gráfico: tudo saía impresso em papel, num teletipo, uma linha a cada 10 segundos de descida.

Esse programa curto é o avô de todo jogo de pousar na Lua que veio depois, inclusive o fliperama da Atari de 1979. E ele escondia uma física surpreendentemente séria. Refizemos o código linha por linha em Python, conferimos o resultado com uma impressão original da época e usamos o computador para responder à pergunta que todo jogador fazia: **dá para pousar perfeitamente, e com quanto combustível sobrando?**

![Módulo lunar Eagle da Apollo 11 em voo, fotografado de cima, com a Lua ao fundo](img/artigos/lunar-eagle-apollo11.jpg "O módulo Eagle da Apollo 11 em julho de 1969, o pouso que inspirou o jogo. Foto: NASA, domínio público, via Wikimedia Commons.")

## Um jogo jogado em papel

O PDP-8 era um minicomputador do tamanho de um armário, com memória de 4.096 palavras de 12 bits, dividida entre os alunos. A conversa com ele era por teletipo: uma máquina de escrever ligada ao computador, que imprimia as respostas num rolo de papel.

![Um PDP-8/I em exposição: um armário alto com painéis de luzes e chaves e, à frente, um gabinete menor com o painel de controle](img/artigos/lunar-pdp8i.jpg "Um PDP-8/I, da mesma família do computador em que o jogo foi escrito. Foto: Ray Swi-hymn, licença CC BY-SA 2.0, via Wikimedia Commons.")

O jogo começa com o módulo a **120 milhas** de altura (193 km), caindo a **3.600 milhas por hora** (5.794 km/h). A cada rodada, o jogador digita quanto combustível queimar por segundo, de 8 a 200 libras, ou zero. O computador calcula os 10 segundos seguintes e imprime uma nova linha: tempo, altitude, velocidade e combustível que sobrou. Uma partida inteira cabe numa folha.

![Um teletipo ASR-33 em exposição: uma máquina bege com teclado, rolo de papel em cima e uma leitora de fita perfurada ao lado](img/artigos/lunar-teletipo-asr33.jpg "Um teletipo ASR-33, o tipo de terminal usado com computadores como o PDP-8. Foto: Arnold Reinhold, licença CC BY-SA 3.0, via Wikimedia Commons.")

## A física que estava escondida no código

Abrindo o programa, os números são de verdade, só que em milhas e libras:

| No código | Valor | Em unidades do dia a dia |
|---|---|---|
| altitude inicial | 120 milhas | 193 km |
| velocidade inicial | 1 milha por segundo | 5.794 km/h |
| massa total | 32.500 libras | 14,7 toneladas |
| combustível | 16.000 libras | 7,3 toneladas |
| gravidade da Lua | 0,001 milha/s² | 1,609 m/s² (a real é 1,62) |
| velocidade de saída dos gases | 1,8 milha/s | 2.897 m/s |

A parte mais bonita é que o jogo leva em conta que **o módulo fica mais leve** conforme queima combustível. Com o mesmo motor, um foguete mais leve acelera mais: na queima máxima, a aceleração começa em 17,8 m/s² e chega a 35,1 m/s² com o tanque vazio. Isso é a **equação do foguete**, de Tsiolkovsky:

$$ Δ<var>v</var> = <var>v</var><sub>e</sub> · ln(<var>m</var><sub>0</sub> / <var>m</var><sub>1</sub>)

*Δv* é quanto a velocidade muda; *v*ₑ é a velocidade com que os gases saem do motor; *m*₀ é a massa antes da queima; *m*₁ é a massa depois; e *ln* é o logaritmo natural.

Calcular um logaritmo num computador de 1969 era trabalhoso, e o FOCAL não precisava disso. Storer usou um atalho de matemática: a **série de Taylor**, que troca o logaritmo por uma soma de potências:

$$ −ln(1 − <var>Q</var>) ≈ <var>Q</var> + <var>Q</var><sup>2</sup>/2 + <var>Q</var><sup>3</sup>/3 + <var>Q</var><sup>4</sup>/4 + <var>Q</var><sup>5</sup>/5

*Q* é a fração da massa queimada naquele trecho. Medimos o erro desse atalho. Numa rodada de queima máxima, a fração chega a 0,12 e o erro relativo fica em **4 milionésimos**. Em trechos menores, ele cai a 15 casas decimais. Para um jogo impresso com duas casas depois da vírgula, a aproximação é perfeita.

## Refazendo o programa

Para medir qualquer coisa, primeiro refizemos o jogo em Python, linha por linha do FOCAL, sem "melhorar" nada. Um detalhe pegou de surpresa: o FOCAL calcula **divisão antes de multiplicação**, e não da esquerda para a direita como a matemática da escola. Uma expressão como `M*G/Z*K` vira, no FOCAL, M·G dividido por (Z·K). Com essa regra, a nossa versão reproduz número por número uma impressão original de uma partida da época.

## Três jeitos de jogar

Jogamos três partidas no código original e registramos a velocidade a cada rodada:

![Gráfico da velocidade de descida em três partidas. A verde cai devagar no começo, despenca depois de 60 segundos e chega a zero perto de 208 s. A laranja desce em linha quase reta, quase para e volta a acelerar quando o combustível acaba. A vermelha despenca entre 70 e 140 s e termina batendo a uns 500 mph](img/artigos/lunar-velocidade-tres-partidas.svg "Velocidades calculadas pelo código de 1969, refeito por nós. Os pontos marcam o fim de cada partida.")

| Estratégia | Resultado | Velocidade no chão | Sobra |
|---|---|---|---|
| queimar 76 lb/s do começo ao fim | o combustível acaba a 273 s, e o módulo cai | 190 mph | 0 |
| esperar 70 s, frear no máximo por 70 s e parar | cratera de 143 pés de profundidade | 516 mph | 2.000 lb |
| esperar 60 s e frear forte até o fim, com ajustes | **PERFECT LANDING !-(LUCKY)** | 0,99 mph | 117 lb |

Frear um pouco o tempo todo parece a estratégia cautelosa, mas não funciona: o combustível acaba antes do chão. E frear forte cedo demais também não serve, porque o módulo ainda está alto quando o jogador para. O motivo está na próxima conta.

## O orçamento do pouso perfeito

Pela equação do foguete, o combustível do jogo consegue mudar a velocidade em 4.393 milhas por hora. Parece sobrar muito, porque o módulo começa a "só" 3.600 mph. Mas enquanto o motor trabalha, a gravidade da Lua continua puxando, e ela cobra por segundo: cada segundo de descida custa 3,6 mph de freada.

![Barra horizontal dividida em três: 3.600 mph em azul para desfazer a velocidade inicial, 748 mph em laranja para vencer a gravidade durante 208 segundos e uma fatia fina verde de 46 mph que sobra](img/artigos/lunar-orcamento-do-pouso.svg "Contas nossas para o pouso perfeito que achamos. As três partes somam os 4.393 mph do tanque.")

No pouso perfeito, a descida durou 208 segundos, e a gravidade cobrou 748 mph. Somando os 3.600 iniciais, sobram 46 mph, que é exatamente o que as 117 libras que restaram no tanque ainda poderiam fazer. A conta fecha.

Quanto mais longa a descida, maior a fatia da gravidade. Por isso o melhor é **cair livre no começo e frear forte o mais tarde possível**. Os pilotos chamam esse tipo de freada, deixada para o último momento, de *suicide burn*.

## A busca pelo pouso perfeito

Para achar a sequência de queimas, deixamos o computador tentar. Usamos uma busca chamada **recozimento simulado**: o programa parte de uma sequência qualquer, muda uma queima de cada vez, fica com as mudanças que melhoram o pouso e, de vez em quando, aceita uma pior para não ficar preso. Primeiro ele procura uma velocidade no chão abaixo de 1 mph, que é o limite do "pouso perfeito" no código. Depois tenta guardar o máximo de combustível. Esta é a melhor partida que ele achou, impressa como o teletipo imprimiria:

![Impressão de teletipo em papel amarelado com 21 linhas de tempo, altitude, velocidade e combustível; as queimas aparecem em vermelho, e no fim está escrito PERFECT LANDING !-(LUCKY)](img/artigos/lunar-impressao-pouso-perfeito.jpg "Partida achada pela nossa busca e jogada no código original refeito: pouso a 0,99 mph aos 207,79 segundos, com 116,57 libras de combustível sobrando.")

Repare como a margem é apertada: das 16.000 libras do tanque, sobram 117, menos de 1%. A busca achou muitos pousos bons, entre 2 e 10 mph, mas pouquíssimos abaixo de 1 mph. A própria mensagem do jogo sabia disso: "pouso perfeito (sorte)".

As mensagens do final dependem só da velocidade no chão:

| Velocidade | Mensagem do jogo |
|---|---|
| até 1 mph | PERFECT LANDING !-(LUCKY) |
| até 10 mph | GOOD LANDING-(COULD BE BETTER) |
| até 22 mph | CONGRATULATIONS ON A POOR LANDING |
| até 40 mph | CRAFT DAMAGE. GOOD LUCK |
| até 60 mph | CRASH LANDING-YOU'VE 5 HRS OXYGEN |
| acima disso | não há sobreviventes, e o jogo calcula a profundidade da cratera |

## Como o jogo se espalhou

Depois das férias de fim de ano, Storer deixou o programa na biblioteca do sistema com o nome *Rocket*. O professor dele mandou o jogo para o boletim dos usuários da DEC, a fabricante do PDP-8, e em 1970 ele entrou num livro de programas da empresa. David Ahl, que trabalhava na DEC, passou o jogo de FOCAL para BASIC, e ele apareceu no livro *101 BASIC Computer Games* (1973) e depois no *BASIC Computer Games* (1978). Ahl o chamou de "de longe o jogo de computador mais popular" daquela época.

| Ano | Passo |
|---|---|
| 1969 | Jim Storer escreve o jogo em FOCAL, num PDP-8 |
| 1970 | a DEC publica o jogo num livro de programas FOCAL |
| 1973 | ele entra no livro *101 BASIC Computer Games*, de David Ahl |
| 1973 | *Moonlander*, de Jack Burness, leva a ideia para uma tela gráfica |
| 1979 | a Atari lança o fliperama *Lunar Lander*, com gráficos vetoriais |

## E no Órbita?

O [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita) é parente direto desse jogo: também é um foguete com a gravidade de verdade, e também tem a Lua como destino, no encontro (2.8), na ida e volta (3.3) e na órbita rasante (3.6). Mas há uma diferença que este artigo deixa clara. O jogo de 1969 faz o módulo ficar mais leve e acelerar mais conforme queima combustível. No Órbita, a aceleração do motor é **constante**, 25 m/s² do começo ao fim. É uma **simplificação** de jogo, anotada no próprio código: assim, segurar o botão por um segundo tem sempre o mesmo efeito, e o jogador consegue prever o resultado.

O jeito de calcular também mudou. Storer resolvia cada rodada de 10 segundos de uma vez, com fórmulas e a série de Taylor. O Órbita avança a física em passos pequenos, com um método chamado Velocity Verlet, como contamos em [Como o Órbita calcula a trajetória do foguete](https://iluminarapps.com/artigos/como-o-orbita-calcula-a-trajetoria-do-foguete/). A ideia de que frear no momento certo economiza combustível aparece no jogo em [O estágio em que ninguém conseguia frear](https://iluminarapps.com/artigos/o-estagio-em-que-ninguem-conseguia-frear/).

Para saber como era o computador que pousou a Apollo 11 de verdade, leia [O computador da Apollo 11 e o alarme que quase cancelou o pouso](https://iluminarapps.com/artigos/o-computador-da-apollo-11-e-o-alarme-que-quase-cancelou-o-pouso/). E para o jogo que, sete anos antes, já tinha gravidade numa tela, leia [Spacewar!, 1962: o primeiro grande jogo de computador já tinha gravidade](https://iluminarapps.com/artigos/spacewar-1962-o-primeiro-grande-jogo-de-computador-ja-tinha-gravidade/).

## O que dá para aprender com isso

Um jogo de texto, escrito por um estudante do ensino médio, já tinha a equação do foguete, um atalho matemático preciso até a sexta casa e uma lição que vale para a NASA: a gravidade cobra por segundo, então quem demora gasta mais. Mais de 55 anos depois, o mesmo código roda igualzinho, e ainda dá para pousar com 117 libras de sobra, se você tiver sorte.

Se quiser pilotar um foguete com a gravidade de verdade, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Wikipedia. "Lunar Lander (video game genre)": Jim Storer, Lexington High School, outono de 1969, FOCAL no PDP-8, rodadas de 10 segundos, *Rocket*, o boletim da DEC, o livro de 1970, David Ahl e os livros de BASIC, *Moonlander* de 1973 e o fliperama da Atari de 1979.
- Wikipedia. "PDP-8": memória básica de 4.096 palavras de 12 bits.
- Código FOCAL original de Jim Storer (1969) e uma impressão de partida da época, usados para conferir a nossa versão.
- Medições próprias: o jogo refeito em Python, o erro da série de Taylor, as três partidas, o orçamento de velocidade e a busca pelo pouso perfeito (recozimento simulado), em scripts curtos guardados com os arquivos do artigo.
- Dados do jogo: `SimConfig.gd` do Órbita (aceleração constante de 25 m/s², anotada como simplificação).
- Fotos: módulo Eagle, NASA (domínio público); PDP-8/I por Ray Swi-hymn (CC BY-SA 2.0); teletipo ASR-33 por Arnold Reinhold (CC BY-SA 3.0); todas via Wikimedia Commons. Gráficos e impressão: nossos.
