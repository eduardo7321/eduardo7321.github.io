titulo: Atari 2600: um console com 128 bytes de memória
descricao: O Atari não tinha memória nem para guardar a tela: o programa desenhava linha por linha. E o Pitfall! gerava 255 salas com um byte. As contas.
data: 2027-01-02
app: orbita
serie: História dos games
---
Este parágrafo, sozinho, tem mais de 128 letras. **128 bytes** era toda a memória de trabalho do Atari 2600, o console que levou os videogames para dentro de milhões de casas a partir de 1977. Com tão pouco, o Atari não conseguia nem guardar a imagem da tela. Os programadores tiveram de desenhar cada linha no instante em que a televisão a mostrava, uma técnica que ficou conhecida como **correr atrás do feixe**.

Este artigo explica como isso funcionava, faz as contas do tempo que o programa tinha para cada linha e refaz, em poucas linhas de código, o truque que permitiu ao *Pitfall!* ter 255 salas diferentes num cartucho de 4 KB.

![Console Atari 2600 com acabamento imitando madeira na frente, quatro chaves no painel e um joystick preto com botão vermelho ao lado](img/artigos/atari-2600-console.jpg "Um Atari 2600 de quatro chaves, fabricado entre 1980 e 1982, com o joystick de um botão. Foto: Evan Amos, domínio público, via Wikimedia Commons.")

## O console

O aparelho foi lançado nos Estados Unidos por volta de setembro de 1977 com o nome de **Atari Video Computer System**, ou VCS. O nome Atari 2600 só veio em 1982. No Brasil, ele chegou em setembro de 1983. Foi vendido até 1992, e estima-se que tenham saído cerca de **30 milhões** de unidades.

| Peça | O que tinha |
|---|---|
| processador | MOS 6507, a 1,19 MHz |
| memória de trabalho | 128 bytes |
| cartuchos | 2 KB nos jogos de lançamento, depois 4 KB; mais tarde, truques de troca de bancos para 8 KB ou mais |
| chip de vídeo e som | TIA (*Television Interface Adaptor*), projeto liderado por Jay Miner |
| cores | 128 na versão para televisões americanas (NTSC) |
| objetos na tela | um fundo de 40 blocos, 2 jogadores de 8 pontos, 2 mísseis e 1 bola |

O jogo que vinha na caixa era o *Combat*, de tanques e aviões.

## Por que a tela não cabia na memória

Uma televisão antiga desenha a imagem com um **feixe de elétrons** que varre a tela linha por linha, de cima para baixo, 60 vezes por segundo. No Atari, cada quadro tem 262 linhas, das quais 192 aparecem na tela. Cada linha visível tem 160 pontos de largura.

Para guardar uma tela inteira na memória, com um byte por ponto, seriam precisos:

$$ 160 × 192 = 30.720 bytes

São **240 vezes** a memória do console. Mesmo guardando só "aceso ou apagado", com um bit por ponto, seriam 3.840 bytes, 30 vezes mais do que havia. O chip de vídeo foi projetado sem essa memória de tela.

![Diagrama em duas partes. À esquerda, uma tela de televisão com as linhas do feixe, uma delas sendo desenhada. À direita, um quadrado grande que representa 30.720 bytes e, no canto, um quadradinho laranja que representa os 128 bytes do Atari](img/artigos/atari-corrida-do-feixe.svg "Contas nossas. Os dois quadrados estão na mesma escala de área.")

Então o programa faz outra coisa: enquanto o feixe desenha uma linha, ele prepara os registros do chip de vídeo para a linha seguinte, dizendo onde fica cada jogador, que cor usar e quais blocos do fundo acender. O livro *Racing the Beam* ("correndo atrás do feixe"), de Nick Montfort e Ian Bogost, de 2009, deu nome a essa técnica.

## Quanto tempo o programa tinha por linha

O processador do Atari roda a um terço da frequência do sinal de cor da televisão americana. Fizemos a conta:

$$ <var>f</var> = 3,579545 MHz / 3 = 1,1932 MHz

$$ <var>c</var> = <var>f</var> / (262 × 59,94) ≈ 76 ciclos por linha

*f* é quantos ciclos o processador faz por segundo; 3,579545 MHz é a frequência do sinal de cor; *c* é o número de ciclos que cabem numa linha; 262 são as linhas de um quadro; e 59,94 é quantos quadros a televisão mostra por segundo. Uma linha dura **63,7 microssegundos**. Como uma instrução simples do 6507 leva de 2 a 7 ciclos, o programa tem tempo para umas **vinte instruções por linha**, e precisa contar cada uma. Boa parte do jogo em si, como ler o joystick, mover os inimigos e marcar pontos, fica para as linhas em que o feixe está fora da área visível.

## Pitfall!: 255 salas num byte

Em setembro de 1982, a Activision lançou o *Pitfall!*, de David Crane. O jogador corre por uma selva com **255 salas** e 32 tesouros escondidos, com 20 minutos para achá-los, tudo num cartucho de 4 KB. Guardar a descrição de cada sala ocuparia espaço demais. A solução foi não guardar: cada sala é **calculada** a partir de um único byte.

O byte passa por um circuito matemático chamado **registrador de deslocamento com realimentação linear**, ou LFSR. Para ir à sala da direita, os oito bits andam uma casa para a esquerda, e o bit que entra na ponta é calculado assim:

$$ <var>b</var><sub>novo</sub> = <var>b</var><sub>3</sub> ⊕ <var>b</var><sub>4</sub> ⊕ <var>b</var><sub>5</sub> ⊕ <var>b</var><sub>7</sub>

*b*₃, *b*₄, *b*₅ e *b*₇ são os bits nas posições 3, 4, 5 e 7 do byte da sala atual (contando do 0, à direita), e *⊕* é o **ou exclusivo**: dá 1 quando há uma quantidade ímpar de bits 1 e 0 quando é par. Para ir à esquerda, existe a conta inversa, que desfaz o passo.

Refizemos esse LFSR em Python, partindo da sala inicial, que tem o byte C4 (11000100 em binário). As medições:

- ele passa por **255 bytes diferentes** antes de voltar ao começo, todos menos o zero, que é a quantidade de salas do jogo;
- a conta da esquerda desfaz a da direita para todos os 255 bytes;
- os bits 3 a 5 escolhem o chão da sala, e o padrão 101 põe um tesouro. Como esse padrão aparece em exatamente um oitavo dos bytes, saem **32 tesouros**, o número do jogo.

Cada parte do byte decide uma coisa: os bits 0 a 2 escolhem os obstáculos (troncos, fogueira ou cobra), os bits 3 a 5 escolhem o chão (buracos, lagoa com crocodilos, piche ou areia movediça) e os bits 6 e 7 escolhem o desenho das árvores. As primeiras salas, andando para a direita:

| Sala | Byte | Chão | Obstáculo |
|---|---|---|---|
| 1 | C4 = 11000100 | um buraco | um tronco parado |
| 2 | 89 = 10001001 | três buracos | dois troncos rolando |
| 3 | 12 = 00010010 | sem buraco | dois troncos rolando |
| 4 | 25 = 00100101 | lagoa com crocodilos | três troncos parados |
| 5 | 4B = 01001011 | três buracos | três troncos rolando |
| 6 | 97 = 10010111 | sem buraco | cobra |

![Grade de 255 quadrados coloridos, um por sala, na ordem do jogo; as cores marcam o tipo de chão, e os 32 tesouros, em amarelo, aparecem espalhados sem padrão visível](img/artigos/atari-pitfall-255-salas.svg "As 255 salas geradas pelo nosso LFSR, a partir do byte C4. A legenda mostra quantas salas há de cada tipo de chão.")

O mapa parece aleatório, mas é sempre o mesmo, em todo cartucho e em toda partida. Segundo a Wikipedia, as 255 salas ocupam menos de 50 bytes do cartucho.

## A queda

O Atari 2600 viveu o auge e a queda dos videogames da primeira geração. Em 1980, *Adventure* trouxe o primeiro "segredo escondido" (*easter egg*) amplamente conhecido: uma sala secreta com o nome do programador, Warren Robinett. Em 1982, o jogo do filme *E.T.* foi feito às pressas para chegar às lojas no Natal, e jogos assim ajudaram a causar a **crise dos videogames de 1983** na América do Norte.

| Ano | Momento |
|---|---|
| 1977 | lançamento do Atari VCS nos Estados Unidos |
| 1980 | *Adventure* e o primeiro *easter egg* famoso |
| 1982 | *Pitfall!*; o console passa a se chamar Atari 2600 |
| 1983 | chegada ao Brasil e crise dos videogames na América do Norte |
| 1992 | fim da produção, com cerca de 30 milhões vendidos |

## E no Órbita?

O [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita) segue, de propósito, uma regra parecida com a dos jogos de Atari: **nada de imagens prontas**. O planeta, o foguete, o céu e a interface são desenhados por código, e os sons são sintetizados amostra por amostra. Mas a escala é outra. O arquivo de instalação do Órbita tem 28,7 milhões de bytes, o mesmo que **7.002 cartuchos de 4 KB**. Quase tudo isso é o motor Godot e as bibliotecas do Android: o código do jogo em si tem uns 300 mil bytes. E um celular atual guarda a tela inteira na memória sem esforço: no Órbita, o desenho é refeito de uma vez a cada quadro, e não linha por linha.

Contamos como escolher um motor de jogo hoje em [Unity, Unreal ou Godot: qual motor usar para fazer jogos?](https://iluminarapps.com/artigos/unity-unreal-ou-godot-qual-motor-usar-para-fazer-jogos/). A Atari ficou famosa antes do console, com um jogo que nem processador tinha, como contamos em [Pong, 1972: a física do quique e a regra que a quebrou](https://iluminarapps.com/artigos/pong-1972-a-fisica-do-quique-e-a-regra-que-a-quebrou/). E para outro computador que fez muito com pouco, leia [O computador da Apollo 11 e o alarme que quase cancelou o pouso](https://iluminarapps.com/artigos/o-computador-da-apollo-11-e-o-alarme-que-quase-cancelou-o-pouso/): a memória de trabalho dele, de 4 KB, era 32 vezes a do Atari.

## O que dá para aprender com isso

Limite não é só obstáculo: ele também obriga a ter boas ideias. Sem memória para a tela, os programadores do Atari aprenderam a desenhar no ritmo do feixe, contando ciclos. Sem espaço para um mapa, David Crane usou um único byte e uma conta de ou exclusivo para criar uma selva inteira. A mesma ideia de gerar conteúdo com uma regra, em vez de guardar tudo, continua viva em muitos jogos de hoje.

Se quiser jogar com física de verdade, desenhada em código, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Wikipedia. "Atari 2600": nome VCS e troca de nome em 1982, lançamento em 1977, chegada ao Brasil em 1983, processador 6507 a 1,19 MHz, 128 bytes de memória, cartuchos de 2 KB e troca de bancos, *Combat*, *Adventure*, *E.T.* e a crise de 1983, fim da produção em 1992 e cerca de 30 milhões vendidos.
- Wikipedia. "Television Interface Adaptor": Jay Miner, ausência de memória de tela, 192 linhas visíveis e 262 por quadro, fundo de 20 bits espelhado para 40, 2 jogadores, 2 mísseis e 1 bola, 128 cores, 160 pontos por linha.
- Wikipedia. "Pitfall!": David Crane, Activision, setembro de 1982, 255 cenas, 32 tesouros, 20 minutos, cartucho de 4 KB, salas geradas por um contador de 8 bits em menos de 50 bytes.
- Wikipedia. "Racing the Beam": livro de Nick Montfort e Ian Bogost (MIT Press, 2009).
- evoniuk. "How Pitfall Builds its World" (evoniuk.github.io/posts/pitfall.html): a fórmula do LFSR nos dois sentidos, a sala inicial C4 e o significado de cada bit; também cita Warren Robinett como autor de *Adventure*.
- Tempos das instruções do processador 6502 (família do 6507): de 2 a 7 ciclos.
- Contas próprias: memória de uma tela, ciclos por linha, o LFSR refeito (período, inversa, tipos de chão e tesouros) e o tamanho do Órbita em cartuchos (APK e código GDScript medidos para o artigo da Apollo 11), num script curto guardado com os arquivos do artigo.
- Foto: Atari 2600 por Evan Amos (domínio público), via Wikimedia Commons. Gráficos: nossos.
