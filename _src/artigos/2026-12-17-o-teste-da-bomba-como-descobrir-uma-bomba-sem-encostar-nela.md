titulo: O teste da bomba: como descobrir uma bomba sem que a luz encoste nela
descricao: Em 1993, dois físicos propuseram achar uma bomba sem tocá-la com um único fóton. Medimos o teste no simulador do Laboratório de Fótons.
data: 2026-12-17
app: laboratorio-de-fotons
serie: Bastidores dos jogos
---
Imagine uma pilha de bombas. Algumas funcionam, outras estão estragadas, e a única forma de saber é olhar para elas. O problema é que as boas são tão sensíveis que explodem com a luz: basta **um único fóton** encostar nelas.

Parece um beco sem saída. Para ver, a luz precisa bater no objeto e voltar até o olho. Se a luz não pode encostar, não dá para ver. Mas em 1993 dois físicos de Israel mostraram que a física quântica abre uma porta: dá para descobrir, em parte das vezes, que a bomba está lá **sem que nenhuma luz encoste nela**.

No Laboratório de Fótons, esse experimento é o capítulo 5, "A bomba silenciosa". Este artigo conta de onde veio a ideia, mostra as contas que o jogo faz e o que medimos quando colocamos o simulador do jogo para disparar milhares de fótons.

![Lev Vaidman sorrindo diante de um quadro branco, onde desenha com caneta linhas que lembram espelhos e caminhos de luz](img/artigos/fotons-lev-vaidman.jpg "O físico Lev Vaidman, um dos autores do teste da bomba, na sua sala na Universidade de Tel Aviv, em 2009. Foto: Yairm, licença CC BY-SA 3.0, via Wikimedia Commons.")

## A ideia de Elitzur e Vaidman

Em 1993, os físicos israelenses **Avshalom Elitzur** e **Lev Vaidman** publicaram na revista *Foundations of Physics* um artigo chamado "Medições quânticas sem interação". A bomba era só um jeito dramático de contar a ideia. A pergunta de verdade era esta: dá para saber que um objeto está num lugar sem que nada interaja com ele?

A resposta deles usa o mesmo aparelho que aparece no jogo: o **interferômetro de Mach-Zehnder**. Ele tem um divisor de feixe, que manda a luz por dois caminhos, dois espelhos, que fazem os caminhos se reencontrarem, e um segundo divisor, onde eles se juntam de novo, antes de dois detectores.

Como explicamos em [Como o Laboratório de Fótons simula um fóton que passa por dois caminhos](https://iluminarapps.com/artigos/como-o-laboratorio-de-fotons-simula-um-foton-em-dois-caminhos/), um único fóton segue os dois caminhos ao mesmo tempo, e no segundo divisor os dois se somam. Ajustado do jeito certo, um dos detectores recebe tudo e o outro, nada. Esse detector que nunca dispara é o segredo do teste.

Agora coloque a bomba num dos caminhos. Ela funciona como um detector: se o fóton passar por ali, ela explode. Com isso, o fóton não pode mais seguir os dois caminhos ao mesmo tempo, e o cancelamento que deixava o detector em silêncio desaparece. De vez em quando, o detector que nunca disparava **dispara**. E quando isso acontece, o fóton certamente veio pelo caminho livre, porque, se tivesse ido pelo outro, teria explodido a bomba.

## O que o jogo calcula

A fase 5-1, "Detectar sem tocar", monta exatamente esse experimento, já pronto, com a bomba no caminho de cima. Rodamos o simulador do próprio jogo nesse tabuleiro, primeiro sem a bomba e depois com ela:

![Diagrama de dois interferômetros lado a lado. Sem bomba: 100% no detector da direita e 0% no de baixo. Com a bomba no caminho de cima: 50% na bomba, 25% no detector da direita e 25% no de baixo](img/artigos/fotons-bomba-sem-e-com.svg "O interferômetro da fase 5-1, sem e com a bomba. Os números são os do simulador do jogo.")

| | Bomba | Detector da direita | Detector de baixo |
|---|---|---|---|
| Sem bomba (chance calculada) | não tem | 100% | 0% |
| Com bomba (chance calculada) | 50% | 25% | 25% |
| Sem bomba, 1.000 fótons disparados | não tem | 1.000 | 0 |
| Com bomba, 1.000 fótons disparados | 517 explosões | 236 | 247 |

As duas últimas linhas são sorteios, fóton a fóton, com as chances que o jogo calcula. Por isso dão perto de 50%, 25% e 25%, mas não exatamente, do mesmo jeito que mil lançamentos de moeda quase nunca dão 500 caras.

O que importa está na última coluna. Sem a bomba, o detector de baixo **nunca** dispara, nem uma vez em mil. Com a bomba, ele dispara em cerca de um quarto das vezes. Cada um desses 247 cliques é uma bomba descoberta sem ter sido tocada.

## Por que o detector de baixo fica em silêncio

No jogo, o fóton não é uma bolinha, e sim uma **amplitude**: um número que dá para imaginar como uma seta, com tamanho e direção. A chance de o fóton ser detectado num lugar é o tamanho dessa seta ao quadrado:

$$ <var>P</var> = |<var>A</var>|<sup>2</sup>

*P* é a probabilidade, *A* é a amplitude que chega ao detector e as barras indicam o tamanho da seta. É a **regra de Born**, de 1926.

Cada divisor encolhe a seta para 1/√2 do tamanho. Depois de dois divisores, cada caminho chega ao detector de baixo com uma seta de tamanho 1/√2 × 1/√2 = 1/2. Só que as duas setas chegam apontando para lados opostos, por causa dos giros que cada espelho e cada reflexão provocam. O jogo **soma** as setas antes de elevar ao quadrado:

$$ <var>P</var><sub>baixo</sub> = |½ − ½|<sup>2</sup> = 0

O índice "baixo" diz de qual detector estamos falando. Com a bomba no caminho de cima, a seta que vinha por ali é absorvida pela bomba e nunca chega. Sobra só a seta do caminho de baixo:

$$ <var>P</var><sub>baixo</sub> = |½|<sup>2</sup> = ¼

É daí que sai o 25%. Não foi preciso nenhuma regra especial para a bomba: no código, ela é uma peça que absorve tudo o que chega, igual a um detector. O efeito "mágico" aparece sozinho, só porque o jogo soma as setas antes de calcular a chance. O mesmo princípio é o tema do artigo [O que é um fóton, afinal](https://iluminarapps.com/artigos/o-que-e-um-foton-afinal/).

## O preço: uma em cada três

O teste não é de graça. Em metade das vezes a bomba explode, e em um quarto das vezes o fóton vai para o detector da direita, que não diz nada: ele dispararia com ou sem bomba. Nesse caso, dá para disparar outro fóton e tentar de novo.

Repetindo até ter uma resposta, a chance de descobrir a bomba sem explodi-la é:

$$ <var>η</var> = <var>P</var><sub>baixo</sub> / (<var>P</var><sub>baixo</sub> + <var>P</var><sub>bomba</sub>) = ¼ / (¼ + ½) = ⅓

*η* (a letra grega "eta") é a **eficiência** do teste: de todas as bombas boas testadas até o fim, a fração que é descoberta sem explodir. O índice "bomba" indica a chance de explosão em cada fóton. Simulamos 100 mil bombas, disparando fótons até o resultado sair, e deu 33,6% de bombas descobertas intactas e 66,4% de explosões.

Com divisores que não dividem meio a meio, a conta melhora, mas tem um teto: nesta montagem simples, a eficiência nunca passa de 50%. Para ir além, os físicos precisaram de outra ideia.

## Do papel ao laboratório

Em 1995, dois anos depois da proposta, **Paul Kwiat**, **Harald Weinfurter**, **Thomas Herzog**, **Anton Zeilinger** e **Mark Kasevich** fizeram o experimento com fótons de verdade, no grupo de Zeilinger na Universidade de Innsbruck, na Áustria, e publicaram o resultado na *Physical Review Letters*. No lugar da bomba havia um objeto que absorvia a luz, fazendo o mesmo papel: se o fóton fosse por aquele caminho, era capturado.

O mesmo grupo propôs, ainda em 1995, um jeito de passar do limite de 50%, usando o **efeito Zenão quântico**. A ideia é dividir a mudança em muitos passos pequenos. Em vez de girar a polarização da luz de uma vez, a montagem gira um pouquinho a cada volta, e a bomba fica num caminho que só a parte girada percorre. Se não há bomba, os pequenos giros se acumulam. Se a bomba está lá, a cada volta ela "corta" o pouco que tinha girado, e o fóton volta ao estado inicial. A chance de chegar ao fim sem explodir é:

$$ <var>P</var> = [cos<sup>2</sup>(90°/<var>N</var>)]<sup><var>N</var></sup>

*N* é o número de voltas, e cos é o cosseno. Cada volta gira 90°/*N*, e cos²(90°/*N*) é a chance de o fóton sobreviver àquela volta. Com mais voltas, cada giro fica menor, e a chance total sobe:

| Voltas (*N*) | Chance de descobrir sem explodir |
|---|---|
| 2 | 25% |
| 6 | 66% |
| 20 | 88% |
| 100 | 97,6% |

O grupo de Kwiat mostrou o caso de 6 voltas numa demonstração com polarizadores, e o detector disparou em cerca de 2/3 das vezes, como a conta prevê. Em 1999, uma versão com o efeito Zenão publicada na *Physical Review Letters* passou do teto de 50% da montagem original. Na teoria, com voltas suficientes, a chance de explosão pode ficar tão pequena quanto se queira. Anton Zeilinger, que participou dos dois trabalhos, ganhou o Nobel de Física de 2022 por experimentos com fótons emaranhados.

## Como o capítulo 5 foi construído

No jogo, o capítulo da bomba ensina em quatro passos, do olhar ao construir:

- **5-1, Detectar sem tocar:** o experimento já vem montado. O jogador só dispara pelo menos 20 fótons e vê o detector de baixo, que antes nunca disparava, começar a clicar.
- **5-2, Monte o detector de bombas:** a bomba e os detectores estão no lugar, e o jogador recebe dois espelhos e um divisor para montar o interferômetro.
- **5-3, Duas bombas:** uma bomba em cada caminho. Nenhum fóton chega aos detectores, e a lição é que um dos caminhos precisa estar livre.
- **5-4, Troque o alarme:** a bomba muda de caminho, e o jogador usa um atrasador, uma placa que gira a seta, para escolher qual detector fica em silêncio.

No último capítulo, a bomba volta em dois desafios: **Dois alarmes**, com dois detectores de bombas em sequência, e **Bomba marcada**, que junta o teste da bomba com a borracha quântica.

![Tela do Laboratório de Fótons na fase 5-2: o interferômetro montado pelo jogador, com a bomba no caminho de cima marcando 51% e os dois detectores com 20% e 28% depois de 99 fótons disparados](img/artigos/fotons-bomba-tela-do-jogo.jpg "A fase 5-2 depois de 99 fótons disparados: 51% explodiram a bomba, e os 28% do detector marcado foram descobertas sem toque.")

O desafio de programação estava no objetivo dessas fases. "O detector deve disparar com a bomba" é fácil de conferir, mas "e **nunca** disparar sem ela" é sobre um tabuleiro que o jogador não está vendo. A solução foi deixar o objetivo levar uma lista de peças a retirar antes da conta. Na fase 5-2, o jogo calcula dois tabuleiros: o que o jogador montou, em que o detector marcado precisa receber pelo menos 20%, e uma cópia sem a bomba, em que ele precisa receber exatamente 0%. Só passa quem acerta os dois.

Esse tipo de regra é conferido por testes automáticos, que montam a solução de cada fase e verificam se ela realmente vale as três estrelas (aprenda sobre testes automatizados em [software.iluminarapps.com](https://software.iluminarapps.com/)).

## O que já é simplificação de jogo

Algumas coisas no jogo são mais limpas que no laboratório, e vale dizer quais:

- **Peças ideais.** No jogo, espelhos refletem 100% e divisores dividem exatamente meio a meio. Nos experimentos reais há perdas, e o detector não pega todos os fótons.
- **Um fóton por vez, sempre.** O jogo dispara fótons perfeitamente isolados. No laboratório, produzir um fóton de cada vez é difícil; em 1995 o grupo de Kwiat usou pares de fótons criados num cristal, em que a chegada de um avisa que o outro está a caminho.
- **A bomba é uma ideia.** Ninguém testa bombas assim. O objeto sensível de verdade pode ser uma amostra biológica que se estraga com luz forte. Por isso o próprio jogo, ao fim do capítulo, conta que cientistas já fizeram imagens de objetos com fótons que quase nunca encostam neles.

## O que dá para aprender com isso

O teste da bomba mostra que, na física quântica, até o que **não aconteceu** dá informação. O fóton que chegou ao detector de baixo não passou pela bomba, e mesmo assim ficamos sabendo que ela estava lá, só porque o outro caminho estava bloqueado.

No Laboratório de Fótons, isso vira um quebra-cabeça que dá para montar com as próprias mãos: espelhos, divisores e uma bomba que, se você fizer tudo certo, vai ser descoberta sem explodir em parte das vezes. O jogo é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons).

## Fontes

- Elitzur, A. C.; Vaidman, L. "Quantum mechanical interaction-free measurements", *Foundations of Physics* 23, 987–997 (1993). A proposta original do teste da bomba.
- Kwiat, P.; Weinfurter, H.; Herzog, T.; Zeilinger, A.; Kasevich, M. A. "Interaction-Free Measurement", *Physical Review Letters* 74, 4763–4766 (1995). A primeira realização em laboratório e a proposta com o efeito Zenão.
- Kwiat, P. G. e colaboradores. "High-Efficiency Quantum Interrogation Measurements via the Quantum Zeno Effect", *Physical Review Letters* 83, 4725–4728 (1999).
- Kwiat Quantum Information Group, Universidade de Illinois. "Interaction-Free Measurements" (página do grupo): a demonstração com 6 voltas e cerca de 2/3 de detecções.
- Vaidman, L. "Interaction-Free Measurements" (1996), arXiv quant-ph/9610033: uma revisão curta do tema.
- Nobel Prize Outreach. Prêmio Nobel de Física de 2022: Alain Aspect, John Clauser e Anton Zeilinger.
- Medições próprias: simulador do Laboratório de Fótons rodando a fase 5-1 (1.000 fótons sorteados com semente fixa) e a simulação de 100 mil bombas testadas até o resultado; scripts guardados com os arquivos do artigo.
- Foto de Lev Vaidman: Yairm, "Lev vaidman.jpg" (2009), licença Creative Commons Atribuição-CompartilhaIgual 3.0 (CC BY-SA 3.0), via Wikimedia Commons.
