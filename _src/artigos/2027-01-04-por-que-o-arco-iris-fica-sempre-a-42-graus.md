titulo: Por que o arco-íris fica sempre a 42 graus
descricao: O arco-íris não está num lugar: está num ângulo. Seguimos a luz dentro da gota, sorteamos um milhão de raios e achamos os 42 graus e a faixa escura.
data: 2027-01-04
app: laboratorio-de-fotons
serie: Ciência do dia a dia
---
Um arco-íris parece estar em algum lugar: sobre o morro, no fim da rua, encostado numa nuvem. Mas ninguém consegue chegar perto dele. Quando você anda, ele anda junto. É que o arco-íris não é um objeto. Ele é uma **direção**: todo arco-íris principal aparece a cerca de **42 graus** do ponto do céu exatamente oposto ao Sol.

Neste artigo seguimos a luz do Sol dentro de uma gota de chuva, fazemos a conta desses 42 graus, sorteamos **um milhão de raios** para ver a luz se amontoar e explicamos o segundo arco, a faixa escura entre os dois e as cores invertidas.

![Um arco-íris duplo sobre montanhas verdes no Alasca; o arco de dentro é mais forte, o céu entre os dois arcos é mais escuro, e uma pessoa de casaco vermelho abre os braços no campo](img/artigos/arcoiris-duplo-alasca.jpg "Arco-íris duplo no Alasca. Repare que o céu entre os dois arcos é mais escuro e que as cores do arco de fora estão invertidas. Foto: Eric Rolph, licença CC BY-SA 2.5, via Wikimedia Commons.")

## Onde procurar

Para ver um arco-íris, o Sol precisa estar **atrás de você** e a chuva na sua frente. Olhe para a sombra da sua cabeça: ela marca o **ponto antissolar**, o ponto do céu exatamente oposto ao Sol. O arco-íris é um círculo em volta desse ponto, com raio de uns 42 graus. Um ângulo de 42 graus é mais ou menos a distância entre a ponta do polegar e a ponta do mindinho da mão bem aberta, esticada à frente, repetida duas vezes.

Duas consequências saem direto dessa geometria:

- **Cada pessoa vê o seu arco-íris.** O centro do círculo fica na linha que vai do Sol até o seu olho. Quem está a cem metros de você vê outro arco, formado por outras gotas.
- **Com o Sol alto, não há arco-íris.** O topo do arco fica a 42 graus menos a altura do Sol acima do horizonte. Se o Sol estiver a mais de 42 graus de altura, o arco inteiro fica abaixo do horizonte. Por isso os arco-íris aparecem de manhã cedo e no fim da tarde, e quase nunca ao meio-dia.

Visto de um avião ou do alto de um morro, com gotas também abaixo de você, o arco-íris pode aparecer como um **círculo completo**. No chão, a terra corta a parte de baixo do círculo, e sobra o arco.

## A viagem da luz dentro da gota

Uma gota de chuva pequena é quase uma esfera de água. Quando um raio de Sol bate nela, três coisas acontecem:

- **Ao entrar, a luz dobra.** Dentro da água a luz anda mais devagar: cerca de **225 mil quilômetros por segundo**, 75% da velocidade no ar. Essa troca de velocidade faz o raio mudar de direção, um fenômeno chamado **refração**.
- **No fundo da gota, parte da luz reflete**, como num espelho, e volta para o lado de onde veio.
- **Ao sair, a luz dobra de novo**, agora no sentido contrário.

![Diagrama de uma gota redonda com raios de sol paralelos chegando da esquerda; cada raio dobra ao entrar, bate no fundo e sai pela parte de baixo, voltando para o lado do Sol; um raio dourado sai a 42 graus](img/artigos/arcoiris-caminho-na-gota.svg "Os raios foram traçados pelo nosso programa, com as leis da refração e da reflexão. Desenho nosso.")

O quanto a luz dobra segue a **lei de Snell**. Se o raio chega com um ângulo *i* em relação à linha perpendicular à superfície, ele segue dentro da água com um ângulo *r* menor:

$$ sen <var>i</var> = <var>n</var> · sen <var>r</var>

*n* é o **índice de refração**, quantas vezes a luz fica mais lenta. Para a água, *n* = 1,333. Seguindo a geometria do círculo, o raio que entrou, refletiu uma vez e saiu faz com a direção de volta ao Sol um ângulo de:

$$ <var>θ</var> = 4<var>r</var> − 2<var>i</var>

## Por que exatamente 42 graus

Raios que batem na gota em alturas diferentes saem em ângulos diferentes. Um raio que bate bem no meio volta quase direto para o Sol (ângulo perto de zero). Conforme o raio bate mais para a borda, o ângulo de saída cresce, mas só até um máximo. Depois disso, ele volta a diminuir.

Calculamos esse máximo. Para a água, ele acontece quando o raio bate na gota com 59 graus de inclinação, e o ângulo de saída vale **42,1 graus**. Nenhum raio com uma reflexão sai com ângulo maior que esse.

E perto de um máximo, a curva fica quase plana: muitos raios diferentes saem quase no mesmo ângulo. Para ver isso, sorteamos **um milhão de raios** batendo em pontos ao acaso da gota e contamos em que ângulo cada um saiu.

![Histograma de um milhão de raios: as barras verdes crescem de 0 a 42 graus e formam um pico alto logo antes de 42; entre 42 e 51 graus não há nenhuma barra; a partir de 51 graus aparecem barras roxas com outro pico](img/artigos/arcoiris-um-milhao-de-raios.svg "Simulação nossa, com luz verde. Conta só os caminhos dos raios, não a fração de luz que reflete em cada superfície.")

O resultado: **20,4%** dos raios saem no último grau antes de 42. Se a luz se espalhasse por igual entre 0 e 42 graus, cada grau receberia só 2,4%. É essa concentração, oito vezes mais luz numa faixa estreita, que faz o arco brilhar. Olhando para qualquer direção a 42 graus do ponto antissolar, você recebe a luz concentrada de todas as gotas que estão nessa direção.

## De onde vêm as cores

A água não atrasa todas as cores do mesmo jeito. A luz vermelha fica um pouco menos lenta do que a azul, e por isso dobra um pouco menos. Isaac Newton mostrou que a luz branca do Sol é a mistura de todas essas cores, e que o vermelho refrata menos que o azul. Refazendo a conta para cada cor, com os índices da água citados pela Wikipedia:

| Cor | Índice de refração da água | Arco primário | Arco secundário |
|---|---|---|---|
| Vermelho | 1,330 | 42,5° | 50,1° |
| Verde | 1,333 | 42,1° | 50,9° |
| Azul | 1,343 | 40,7° | 53,5° |

No arco principal, o vermelho sai com o maior ângulo e fica **por fora**, e o azul fica por dentro. A faixa inteira de cores tem só uns **2 graus** de largura, cerca de quatro vezes o tamanho da Lua cheia no céu. Como o Sol não é um ponto (ele ocupa meio grau no céu), as cores vizinhas se misturam um pouco nas bordas.

## O segundo arco e a faixa escura

Parte da luz não sai depois da primeira reflexão: ela reflete **duas vezes** dentro da gota antes de sair. Esses raios formam o **arco secundário**, mais fraco, porque a cada reflexão uma parte da luz escapa. A conta é parecida, agora com um mínimo em vez de um máximo, e dá entre **50 e 53,5 graus**. Com uma volta a mais dentro da gota, a ordem das cores se inverte: no arco de fora, o vermelho fica **por dentro**.

O histograma mostra o que acontece entre os dois arcos. Os raios com uma reflexão nunca passam de 42 graus, e os com duas reflexões nunca ficam abaixo de 50. Entre 42 e 51 graus, nenhuma gota manda luz desses dois tipos para o seu olho. Por isso o céu entre os arcos fica mais escuro do que o resto. Essa faixa se chama **faixa escura de Alexandre**, em homenagem a Alexandre de Afrodísias, o filósofo grego que a descreveu primeiro.

## Descartes e a esfera de vidro

Quem explicou o arco-íris com essa geometria foi o filósofo e matemático francês **René Descartes**, num trabalho publicado em **1637** junto com o *Discurso do Método*. Segundo a Wikipedia, ele fez experiências passando luz por uma grande esfera de vidro cheia de água, uma gota gigante, e calculou corretamente os ângulos dos dois arcos. Ele fez à mão, raio por raio, a conta que o nosso programa repetiu um milhão de vezes.

![Desenho antigo em preto e branco: um observador de pé no chão, à esquerda, olhando para uma gota grande no alto; linhas retas mostram raios de sol entrando na gota e saindo até o olho; em volta, arcos pontilhados formam os dois arco-íris](img/artigos/arcoiris-descartes-1637.jpg "O desenho de Descartes, de 1637: os raios entram na gota, refletem e chegam ao olho do observador, formando os dois arcos. Domínio público, via Wikimedia Commons.")

O desenho dele tem tudo o que vimos aqui: o observador de costas para o Sol, a gota, o raio que entra, reflete e sai, e os dois arcos, um dentro do outro. O porquê das cores veio depois, com Newton.

## No Laboratório de Fótons

No [Laboratório de Fótons](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons) não há gotas de chuva nem cores: a luz do jogo é de uma cor só, como a de um laser. Mas duas peças usam exatamente os dois fenômenos deste artigo.

O **espelho** do jogo faz o que o fundo da gota faz: reflete a luz e muda a direção dela. E o **atrasador** é, nas palavras do próprio jogo, "uma placa de vidro que segura a onda de luz por meia volta". É a mesma lentidão da luz dentro da água que faz o raio dobrar ao entrar na gota. No jogo, esse atraso não dobra o caminho: ele muda a onda, e com isso muda para qual detector o fóton vai, como contamos em [Interferência: quando dois caminhos de luz se apagam](https://iluminarapps.com/artigos/interferencia-quando-dois-caminhos-de-luz-se-apagam/).

Se quiser entender por que a luz do céu é azul, e não só a do arco-íris, veja [Por que o céu é azul e o pôr do sol é vermelho](https://iluminarapps.com/artigos/por-que-o-ceu-e-azul-e-o-por-do-sol-e-vermelho/). E para a luz de uma cor só, que não forma arco-íris nenhum, veja [Por que a luz do laser é tão diferente da luz de uma lâmpada](https://iluminarapps.com/artigos/por-que-a-luz-do-laser-e-tao-diferente-da-luz-de-uma-lampada/).

## O que dá para aprender com isso

O arco-íris parece mágico, mas é uma consequência de duas leis simples, a da refração e a da reflexão, aplicadas a uma esfera. O número 42 não foi escolhido por ninguém: ele sai do índice de refração da água. Numa gota de outro líquido, o arco teria outro tamanho. E a luz se concentra num ângulo não porque algo a empurre para lá, mas porque ali, perto do máximo, muitos caminhos diferentes dão quase no mesmo lugar.

Se quiser brincar com espelhos e placas de vidro no caminho da luz, o Laboratório de Fótons é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons), ou no navegador, em [fotons.iluminarapps.com](https://fotons.iluminarapps.com).

## Fontes

- Wikipedia. "Rainbow": arco primário a cerca de 42 graus e secundário entre 50 e 53 graus, índices de refração da água para vermelho, verde e azul, cores invertidas no secundário, faixa escura de Alexandre (Alexandre de Afrodísias), Descartes e a esfera de vidro com água (1637), Newton e as cores da luz branca, cada observador vê o seu arco.
- Código do jogo: descrição do atrasador no Laboratório de Fótons ("uma placa de vidro que segura a onda de luz por meia volta").
- Contas próprias: ângulos dos dois arcos para cada cor, pela lei de Snell, e simulação de um milhão de raios numa gota, num script curto guardado com os arquivos do artigo.
- Fotos: arco-íris duplo no Alasca por Eric Rolph (CC BY-SA 2.5); desenho de Descartes (domínio público); ambos via Wikimedia Commons. Gráficos: nossos.
