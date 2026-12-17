titulo: Pong, de 1972: a física do quique e a regra que a quebrou de propósito
descricao: O Pong não tinha processador, só chips de lógica. E, para ser divertido, ignorava a lei da reflexão. Como a física do quique virou jogo.
data: 2026-12-21
app: orbita
serie: História dos games
---
Duas barrinhas, uma bola quadrada e um placar. Em 1972, o **Pong** foi o primeiro videogame a fazer sucesso de verdade em bares e fliperamas, e ajudou a transformar a Atari, fundada naquele mesmo ano, numa das empresas mais famosas da história dos jogos.

Parece o jogo mais simples do mundo, e é quase isso. Mas dentro dele há uma escolha de projeto que vale uma aula de física: a bola do Pong **não quica como uma bola de verdade**. Ela quebra a lei da reflexão de propósito, e é isso que faz o jogo funcionar.

![Gabinete amarelo e marrom do Pong original, com a tela mostrando o placar e a rede pontilhada, e dois botões giratórios no painel](img/artigos/pong-gabinete-atari.jpg "Um gabinete do Pong original, da Atari. Os dois botões giratórios do painel são os controles. Foto: Rob Boudon (montagem de Ubcule), licença CC BY 2.0, via Wikimedia Commons.")

## Um exercício que virou empresa

Em 1972, **Nolan Bushnell** e **Ted Dabney** tinham acabado de fundar a Atari. Os dois já tinham feito o **Computer Space**, uma versão de fliperama inspirada no Spacewar!, o jogo de 1962 que contamos no artigo [Spacewar!, de 1962: o primeiro grande jogo de computador já tinha gravidade de verdade](https://iluminarapps.com/artigos/spacewar-1962-o-primeiro-grande-jogo-de-computador-ja-tinha-gravidade/). O Computer Space era difícil demais para quem só queria jogar uma partida no bar, e vendeu pouco.

Bushnell contratou o engenheiro **Allan Alcorn** e, como exercício de treino, pediu a ele um jogo de pingue-pongue. A ideia vinha do jogo de tênis de mesa do **Magnavox Odyssey**, o primeiro console de videogame para casa, criado por Ralph Baer, que Bushnell tinha visto numa demonstração naquele ano.

O exercício ficou tão bom que virou produto. O primeiro gabinete foi testado num bar da Califórnia, o Andy Capp's Tavern, e logo parou de funcionar. Segundo a história contada por Alcorn, o defeito era o mais feliz possível: a caixa de moedas tinha enchido e travado a máquina. O Pong chegou às lojas em novembro de 1972.

## Um jogo sem processador

O Pong não tinha **processador** nenhum, nem programa. Todo o jogo era um circuito: chips de **lógica TTL**, peças simples que fazem operações como "e", "ou" e "não" com sinais elétricos, ligados uns aos outros por fios e trilhas na placa.

A posição da bola, a das raquetes e o placar eram contadores que acompanhavam o feixe de elétrons da televisão, que varre a tela linha por linha, dezenas de vezes por segundo. Quando o contador da bola batia com a posição do feixe, o circuito acendia aquele ponto. Até os sons, os famosos "bip" e "bop", saíram de sinais que já existiam no circuito de vídeo.

Para comparar: o Spacewar!, dez anos antes, precisava de um computador de 730 quilos. O Pong fazia um jogo inteiro sem computador, e por isso cabia num gabinete de bar.

## A física do quique de verdade

Quando uma bola bate numa parede lisa, ela obedece à **lei da reflexão**, a mesma que vale para a luz num espelho:

$$ <var>θ</var><sub>saída</sub> = <var>θ</var><sub>chegada</sub>

*θ* (a letra grega "teta") é o ângulo entre o caminho da bola e a linha perpendicular à parede. Os índices dizem se é o ângulo de chegada ou o de saída. A bola que chega inclinada a 35 graus sai inclinada a 35 graus, para o outro lado.

Separando a velocidade em duas partes, a conta fica ainda mais simples. Se a parede é horizontal, como o teto e o chão da quadra do Pong, só a parte vertical da velocidade muda de sinal:

$$ <var>v</var><sub>x</sub> → <var>v</var><sub>x</sub> &nbsp;&nbsp;&nbsp;&nbsp; <var>v</var><sub>y</sub> → −<var>v</var><sub>y</sub>

*v* é a velocidade da bola. O índice *x* indica a parte horizontal e o índice *y*, a parte vertical; a seta quer dizer "passa a valer". A bola continua indo para o mesmo lado, mas, se estava subindo, passa a descer. É exatamente isso que o Pong faz nas bordas de cima e de baixo da tela. Num circuito, trocar o sinal de um número é uma das operações mais baratas que existem.

## A regra que quebrou a física

Se as raquetes também refletissem como espelhos, o jogo ficaria chato: a bola sairia sempre com o ângulo com que chegou, e o jogador só precisaria pôr a raquete no caminho. Não haveria como **mirar**.

A solução de Alcorn foi dividir a raquete em **oito partes**. O ângulo de saída da bola passou a depender de **onde** ela bate, e não de como ela chega. Batendo no meio, a bola volta quase reta; batendo perto das pontas, volta bem inclinada.

![Diagrama em duas partes: à esquerda, uma bola batendo numa parede e saindo com o mesmo ângulo de 35 graus com que chegou; à direita, a raquete do Pong dividida em oito partes, com a bola saindo reta do meio e cada vez mais inclinada perto das pontas](img/artigos/pong-parede-x-raquete.svg "Na parede, quem decide o ângulo de saída é o ângulo de chegada. Na raquete do Pong, quem decide é o ponto em que a bola bate. Diagrama nosso; os ângulos da direita são ilustrativos.")

| | Parede (física real) | Raquete do Pong (regra de jogo) |
|---|---|---|
| O que decide o ângulo de saída | o ângulo de chegada | o ponto da raquete em que a bola bate |
| A velocidade muda? | não, numa parede ideal | sim: a bola acelera com as rebatidas e volta ao normal quando alguém erra |
| O jogador pode mirar? | não | sim, mexendo a raquete na hora do toque |

Alcorn somou mais dois detalhes. A bola **acelera** conforme as rebatidas se sucedem, e a velocidade volta ao normal quando alguém erra: assim, toda troca de bolas longa acaba ficando difícil. E as raquetes **não alcançavam o topo da tela**, uma limitação do circuito que acabou ficando no jogo, porque deixava um espaço por onde um bom jogador conseguia passar a bola.

Nada disso é física, e não precisa ser. É o mesmo tipo de escolha que separamos com cuidado nos nossos jogos: no [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita), por exemplo, a gravidade usa os valores reais da Terra, mas a rampa que segura o foguete na decolagem e o tempo acelerado são regras de jogo, e o próprio jogo diz isso. O importante é saber qual é qual.

## Como um jogo de hoje faz a mesma coisa

Num jogo atual, feito com programa e não com fios, o quique numa parede de qualquer inclinação cabe numa fórmula com vetores:

$$ <var>v</var>′ = <var>v</var> − 2 (<var>v</var> · <var>n</var>) <var>n</var>

*v* é a velocidade antes do choque e *v*′ a velocidade depois. *n* é a **normal**, uma seta de tamanho 1 que aponta para fora da parede. O ponto entre *v* e *n* é o **produto escalar**: ele mede quanto da velocidade aponta contra a parede, e é só essa parte que a fórmula inverte. Para uma parede horizontal, ela vira exatamente a troca de sinal da parte vertical da velocidade que o Pong fazia.

A parte difícil, nos jogos de hoje, costuma ser outra: descobrir **se** e **quando** a bola encostou na parede, sem que ela atravesse a parede entre um quadro e outro. Isso é a **detecção de colisão**, um dos problemas de algoritmo mais clássicos da programação de jogos (aprenda sobre algoritmos em [software.iluminarapps.com](https://software.iluminarapps.com/)).

## Antes do Pong: um tênis com gravidade

O Pong não foi o primeiro jogo de tênis numa tela. Em outubro de 1958, o físico **William Higinbotham** montou o **Tennis for Two** para o dia de visitas do Laboratório Nacional de Brookhaven, nos Estados Unidos. Era um computador analógico ligado a um **osciloscópio**, uma tela de medir sinais elétricos.

![Tela redonda de um osciloscópio antigo mostrando o Tennis for Two: uma linha verde horizontal como chão, um traço vertical como rede e o rastro curvo da bola](img/artigos/pong-tennis-for-two.jpg "O Tennis for Two num osciloscópio DuMont Type 304-A. A quadra é vista de lado, e a bola faz uma curva por causa da gravidade. Foto: Laboratório Nacional de Brookhaven (domínio público), via Wikimedia Commons.")

Ao contrário do Pong, o Tennis for Two mostrava a quadra **de lado**, e a bola seguia uma trajetória com **gravidade**: subia, fazia uma curva e caía, como uma bola de verdade. O computador analógico resolvia essa física com circuitos que imitavam as equações do movimento. Ele foi desmontado depois de duas temporadas de exposição, e só ficou conhecido como um dos primeiros videogames muitos anos depois.

## A linha do tempo

| Ano | O que aconteceu |
|---|---|
| 1958 | Tennis for Two, de William Higinbotham, no Laboratório de Brookhaven |
| 1962 | Spacewar!, no MIT, com gravidade de Newton num computador PDP-1 |
| 1971 | Computer Space, de Bushnell e Dabney, o primeiro videogame vendido comercialmente |
| 1972 | Magnavox Odyssey, o primeiro console para casa, com um jogo de tênis de mesa |
| 1972 | Pong, da Atari, chega aos bares em novembro |
| 1975 | a versão do Pong para ligar na televisão de casa |
| 1976 | Atari e Magnavox fecham um acordo no processo sobre a ideia do jogo de tênis |

## O que dá para aprender com isso

O Pong mostra que um jogo não precisa ser fiel à física para ser bom, mas precisa saber exatamente onde está mexendo nela. A bola quica no teto como manda a lei da reflexão, e quica na raquete como manda o jogo. Essa troca transformou um exercício de física num jogo de habilidade.

Nos jogos da Iluminar Apps, a ordem é a inversa: a física real vem primeiro, e cada simplificação de jogo vem escrita. Se quiser sentir a gravidade de verdade num foguete, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Computer History Museum. "50 Years of Fun With Pong" (2022).
- IEEE Spectrum. "The Lies that Powered the Invention of Pong", com o relato de Allan Alcorn sobre o exercício de treino e os circuitos TTL.
- Wikipedia, "Pong": as oito partes da raquete, a aceleração da bola, o espaço no topo da tela, o teste no Andy Capp's Tavern, a versão doméstica de 1975 e o acordo com a Magnavox em 1976.
- Brookhaven National Laboratory. "The First Video Game?": a história do Tennis for Two, de 1958.
- Wikipedia: "Computer Space" e "Magnavox Odyssey", para as datas de 1971 e 1972.
- Foto do gabinete do Pong: Rob Boudon (montagem de Ubcule), "Atari Pong arcade game cabinet.jpg", licença Creative Commons Atribuição 2.0 (CC BY 2.0), via Wikimedia Commons.
- Foto do Tennis for Two: Brookhaven National Laboratory, domínio público, via Wikimedia Commons.
