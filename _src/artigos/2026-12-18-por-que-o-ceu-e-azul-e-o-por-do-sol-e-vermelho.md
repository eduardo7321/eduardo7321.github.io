titulo: Por que o céu é azul e o pôr do sol é vermelho?
descricao: O ar espalha o azul quase seis vezes mais que o vermelho. Fizemos a conta de quanto de cada cor do Sol chega até você ao meio-dia e no pôr do sol.
data: 2026-12-18
app: laboratorio-de-fotons
serie: Ciência do dia a dia
---
A luz do Sol é branca: é a mistura de todas as cores do arco-íris. Então por que o céu, que é iluminado por essa luz, é azul? E por que, no fim da tarde, o próprio Sol fica laranja e depois vermelho?

As duas perguntas têm a mesma resposta, e ela cabe numa fórmula de uma linha. O ar não é perfeitamente transparente: as moléculas de nitrogênio e oxigênio desviam um pouco da luz que passa por elas. Esse desvio, o **espalhamento**, é muito mais forte para o azul do que para o vermelho.

![Céu visto de um avião logo depois do pôr do sol: azul forte no alto, clareando perto do horizonte, que tem uma faixa laranja e vermelha](img/artigos/ceu-por-do-sol-rayleigh.jpg "O céu logo depois do pôr do sol, fotografado a 500 metros de altitude sobre o oceano, em 2008: azul no alto e vermelho no horizonte. Foto: Rnbc, domínio público, via Wikimedia Commons.")

## A luz é uma onda, e cada cor tem um tamanho

Cada cor de luz é uma onda com um **comprimento de onda** diferente: a distância entre duas cristas. A luz que enxergamos vai de cerca de 400 nanômetros, no violeta, até cerca de 700 nanômetros, no vermelho. Um nanômetro é um milionésimo de milímetro.

As moléculas do ar são muito menores que isso: uma molécula de nitrogênio tem perto de um terço de nanômetro. Quando a onda de luz passa, o campo elétrico dela faz os elétrons da molécula oscilarem, e a molécula, oscilando, reemite luz em todas as direções. É como uma boia num lago: a onda passa, a boia sobe e desce e cria ondinhas próprias em volta.

O físico inglês **John William Strutt**, o **Lorde Rayleigh**, calculou em 1871 quanto essa reemissão depende da cor. A resposta ficou conhecida como **espalhamento de Rayleigh**:

$$ <var>I</var> ∝ 1 / <var>λ</var><sup>4</sup>

*I* é a intensidade da luz espalhada, *λ* (a letra grega "lambda") é o comprimento de onda e o símbolo ∝ quer dizer "é proporcional a". A potência 4 é o que faz toda a diferença: dividir o comprimento de onda pela metade multiplica o espalhamento por 2 × 2 × 2 × 2 = 16.

Comparando o azul (450 nm) com o vermelho (700 nm):

$$ (700 / 450)<sup>4</sup> ≈ 5,9

O azul é espalhado quase **seis vezes** mais que o vermelho. O violeta, de 400 nm, mais de nove vezes.

## Por que o céu é azul

Quando você olha para um pedaço do céu longe do Sol, a luz que chega até seus olhos não veio direto do Sol. Ela vinha em outra direção, bateu em moléculas de ar e foi desviada para você. Como o desvio favorece as cores de onda curta, essa luz é rica em azul.

Sem atmosfera, o céu seria preto, mesmo de dia, com o Sol brilhando nele. É o que os astronautas veem na Lua, e é o que mostram as fotos tiradas lá.

## E por que não violeta?

Se o violeta é espalhado mais ainda, o céu deveria ser violeta. Ele não é por três motivos que se somam:

- **O Sol manda menos violeta que azul.** A luz do Sol não tem a mesma quantidade de todas as cores, e a parte violeta é mais fraca.
- **Nossos olhos são pouco sensíveis ao violeta.** As células da retina que percebem cor respondem muito menos nos extremos do arco-íris.
- **A mistura parece azul-clara.** A luz do céu não é uma cor só: é todo o espectro, com mais peso nas ondas curtas. Para o olho humano, essa mistura dá o azul-claro que conhecemos.

No crepúsculo, um quarto ingrediente entra em cena: o **ozônio** da alta atmosfera absorve parte do amarelo e do laranja, e ajuda a manter o céu azul mesmo depois que o Sol se põe. Isso foi mostrado em 1953 pelo físico americano E. O. Hulburt.

## Por que o pôr do sol é vermelho

Agora pense na luz que vem **direto** do Sol até você. No caminho, ela perde justamente a parte que foi espalhada para os lados. Ao meio-dia, o caminho pelo ar é curto, e a perda é pequena. No fim da tarde, a luz atravessa a atmosfera quase deitada, e o caminho fica muito mais longo.

Os astrônomos medem esse caminho com a **massa de ar**: quantas atmosferas a luz atravessa, comparado com o Sol a pino. Ela vale 1 com o Sol a pino, 2 com o Sol a 30 graus de altura, 5,6 a 10 graus e cerca de **38** com o Sol encostado no horizonte.

A fração de cada cor que sobrevive a esse caminho segue a mesma regra que diminui a luz dentro da água:

$$ <var>T</var> = e<sup>−<var>τ</var> · <var>m</var></sup>

*T* é a fração da luz que atravessa, *e* é o número de Euler (cerca de 2,718), *τ* (a letra grega "tau") é a **profundidade óptica**, que mede o quanto uma atmosfera espalha cada cor, e *m* é a massa de ar. Como *τ* segue a regra do 1/*λ*⁴, ele vale perto de 0,22 para o azul e só 0,04 para o vermelho.

Fizemos essa conta para várias cores e várias alturas do Sol, usando a fórmula de profundidade óptica de Rayleigh publicada por Hansen e Travis em 1974 e a massa de ar de Kasten e Young, de 1989:

![Gráfico: a fração da luz direta do Sol que atravessa o ar para cada comprimento de onda, de 400 a 700 nanômetros, com o Sol a pino, a 10 graus e no horizonte](img/artigos/ceu-luz-que-atravessa.svg "Com o Sol a pino, quase todas as cores passam. Com o Sol no horizonte, o azul e o violeta praticamente somem, e só uma parte do vermelho chega.")

| Cor | Comprimento de onda | Espalhamento comparado ao vermelho | Chega com o Sol a pino | Chega com o Sol no horizonte |
|---|---|---|---|---|
| Violeta | 400 nm | 9,4 vezes | 70% | 0,00% |
| Azul | 450 nm | 5,9 vezes | 80% | 0,02% |
| Verde | 550 nm | 2,6 vezes | 91% | 2,5% |
| Amarelo | 580 nm | 2,1 vezes | 92% | 5,1% |
| Laranja | 600 nm | 1,9 vezes | 93% | 7,5% |
| Vermelho | 700 nm | 1 vez | 96% | 25% |

Ao meio-dia, todas as cores chegam em quantidades parecidas, e o Sol parece branco, puxando para o amarelado. No horizonte, quase nenhum azul chega, um pouco de laranja passa e um quarto do vermelho resiste. O que sobra é o disco vermelho do pôr do sol.

Essas contas valem para o ar limpo, só com moléculas. Na vida real, poeira, fumaça, gotas de água e poluição espalham ainda mais luz, e é por isso que o pôr do sol fica mais vermelho depois de queimadas ou de erupções vulcânicas.

## Em Marte é ao contrário

A atmosfera de Marte é mais de cem vezes mais rala que a da Terra, mas tem muita poeira fina. Essa poeira espalha a luz de outro jeito, e o resultado é o inverso do nosso: durante o dia, o céu marciano é cor de caramelo, e o **pôr do sol é azul**.

![Pôr do sol em Marte fotografado pelo robô Curiosity: o Sol pequeno e branco descendo atrás de morros escuros, cercado por uma auréola azulada num céu acinzentado](img/artigos/ceu-por-do-sol-em-marte.jpg "O primeiro pôr do sol que o robô Curiosity fotografou em cores, na cratera Gale, em Marte, em 15 de abril de 2015. Imagem: NASA/JPL-Caltech/MSSS/Texas A&M Univ.")

Segundo a NASA, as partículas finas da poeira marciana deixam a luz azul atravessar a atmosfera com mais facilidade que as outras cores, e essa luz fica concentrada perto do Sol. A região em volta dele fica azulada, enquanto o resto do céu continua amarelado. Marte também aparece no [Órbita](https://play.google.com/store/apps/details?id=com.eduardo.orbita), num estágio em que é preciso colocar a nave numa órbita baixa em volta do planeta, e numa viagem da Terra até lá.

## Um bônus: a luz do céu é polarizada

O espalhamento de Rayleigh deixa mais uma marca, que não dá para ver a olho nu. A luz espalhada a 90 graus do Sol vibra quase toda numa mesma direção: ela é **polarizada**. É por isso que um óculos de sol polarizado ou um filtro polarizador de câmera escurece partes do céu quando é girado. Algumas abelhas e formigas enxergam essa polarização e a usam como bússola.

Polarização é exatamente o que os **filtros** do [Laboratório de Fótons](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons) fazem no jogo: deixam passar só a luz que vibra numa direção. A relação entre a cor da luz e a energia de cada fóton está no artigo [O que é um fóton, afinal](https://iluminarapps.com/artigos/o-que-e-um-foton-afinal/).

## De onde vem essa explicação

| Ano | Quem | O que descobriu |
|---|---|---|
| c. 1500 | Leonardo da Vinci | anotou que o azul do céu vinha de partículas no ar iluminadas pelo Sol, contra o fundo escuro do espaço |
| 1869 | John Tyndall | iluminou no laboratório nuvens de partículas minúsculas e viu que elas espalhavam luz azulada; o fenômeno virou "efeito Tyndall" |
| 1871 | Lorde Rayleigh | calculou que a luz espalhada por partículas muito menores que a onda cresce com 1/*λ*⁴ e explicou a cor e a polarização do céu |
| 1899 | Lorde Rayleigh | mostrou que as próprias moléculas do ar bastam para deixar o céu azul, sem precisar de poeira |
| 1908–1910 | Marian Smoluchowski e Albert Einstein | ligaram o espalhamento às pequenas variações na densidade do ar, de lugar para lugar |
| 1953 | E. O. Hulburt | mostrou o papel do ozônio no azul do céu no crepúsculo |
| 2015 | robô Curiosity, da NASA | fotografou em cores o pôr do sol azul de Marte |

## O que dá para aprender com isso

O céu azul e o pôr do sol vermelho são o mesmo fenômeno visto de dois lados. Olhando para longe do Sol, você vê a luz que o ar espalhou, rica em azul. Olhando para o Sol, você vê a luz que sobrou depois do espalhamento, rica em vermelho. E tudo isso por causa de uma potência 4 numa fórmula de 1871.

Se quiser brincar com a luz por conta própria, montando espelhos, divisores e filtros polarizadores, o Laboratório de Fótons é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratoriodefotons).

## Fontes

- Strutt, J. W. (Lorde Rayleigh). "On the light from the sky, its polarization and colour", *Philosophical Magazine* 41, 107–120 e 274–279 (1871).
- Strutt, J. W. (Lorde Rayleigh). "On the transmission of light through an atmosphere containing small particles in suspension, and on the origin of the blue of the sky", *Philosophical Magazine* 47, 375–384 (1899).
- Hansen, J. E.; Travis, L. D. "Light scattering in planetary atmospheres", *Space Science Reviews* 16, 527–610 (1974): a fórmula da profundidade óptica de Rayleigh usada nas nossas contas.
- Kasten, F.; Young, A. T. "Revised optical air mass tables and approximation formula", *Applied Optics* 28, 4735–4738 (1989): a fórmula da massa de ar.
- Hulburt, E. O. "Explanation of the brightness and color of the sky, particularly the twilight sky", *Journal of the Optical Society of America* 43, 113–118 (1953).
- NASA Science, "Sunset in Mars' Gale Crater" (PIA19400, 2015): a foto e a explicação do pôr do sol azul de Marte.
- Contas próprias: a tabela e o gráfico saem de um script curto com as fórmulas acima, para ar limpo ao nível do mar.
- Foto do céu depois do pôr do sol: Rnbc, "Rayleigh scattering after sunset at 500m altitude-2008.jpg", domínio público, via Wikimedia Commons.
