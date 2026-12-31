titulo: O lítio da bateria do seu celular: por que ele, e não outro metal
descricao: O lítio junta muita carga por grama com a maior força para empurrar elétrons entre os metais. As contas, a bateria por dentro e o que vem depois.
data: 2026-12-30
app: laboratorio-periodico
serie: Ciência dos jogos
---
Celular, fone sem fio, notebook, relógio inteligente, carro elétrico: quase tudo o que tem bateria recarregável hoje usa **íons de lítio**. Não é moda nem acaso. Entre todos os metais da tabela periódica, o lítio é o que tem a melhor combinação de duas qualidades que uma bateria precisa.

Este artigo mostra quais são essas qualidades, faz as contas para sete metais, abre uma bateria de celular por dentro (no desenho) e calcula quanto lítio anda de um lado para o outro cada vez que você carrega o telefone.

![Pedaços de lítio metálico, finos e alongados, dentro de um tubo de vidro; a superfície está escura e um pouco brilhante](img/artigos/periodico-litio-metal.jpg "Meio grama de lítio, com 4 cm de comprimento. A camada escura é nitreto de lítio, que se forma quando o metal reage com o nitrogênio do ar. Foto: Jurii, licença CC BY 3.0, via Wikimedia Commons.")

## O metal mais leve da tabela

O lítio é o elemento de número **3**: cada átomo tem três prótons e três elétrons. Ele fica no grupo 1, a família dos **metais alcalinos**, a mesma do sódio, do potássio e dos outros metais que reagem com a água. É também o metal menos denso que existe: **0,534 grama por centímetro cúbico**, cerca de metade da densidade da água. Um pedaço de lítio boia na água (enquanto reage com ela) e até no óleo em que costuma ser guardado.

Ser leve já é meio caminho para uma bateria, que precisa carregar muita energia com pouco peso. Mas leveza sozinha não basta. O que torna o lítio especial é juntar duas coisas.

## Duas qualidades numa só

**A primeira é quanta carga cada grama pode entregar.** Uma bateria funciona levando elétrons de um lado para o outro. Cada átomo de lítio cede **um** elétron. Como o átomo é muito leve, um grama de lítio tem muitos átomos e, portanto, muitos elétrons para ceder. A conta é:

$$ <var>q</var> = <var>n</var> · <var>F</var> / <var>M</var>

*q* é a carga por grama; *n* é quantos elétrons cada átomo cede; *F* é a constante de Faraday, 96.485 coulombs por mol de elétrons; e *M* é a massa de um mol do metal, em gramas. Para o lítio, *n* = 1 e *M* = 6,94 g. Dividindo por 3,6 para passar de coulombs para a unidade das baterias, o miliampère-hora (mAh), a conta dá **3.862 mAh por grama**.

**A segunda é a força com que o metal empurra os elétrons.** Ela se mede em volts pelo **potencial padrão de redução**: quanto mais negativo, mais o metal "quer" se livrar do elétron. O lítio tem o potencial mais negativo de todos: **−3,04 volts**. Numa bateria, a tensão vem da diferença entre os dois lados, e começar de −3,04 V dá muita folga.

Fizemos as duas contas para sete metais candidatos:

| Metal | Massa de 1 mol | Elétrons por átomo | Carga por grama | Potencial padrão |
|---|---|---|---|---|
| Lítio | 6,94 g | 1 | 3.862 mAh/g | −3,04 V |
| Alumínio | 26,98 g | 3 | 2.980 mAh/g | −1,66 V |
| Magnésio | 24,31 g | 2 | 2.205 mAh/g | −2,37 V |
| Cálcio | 40,08 g | 2 | 1.337 mAh/g | −2,87 V |
| Sódio | 22,99 g | 1 | 1.166 mAh/g | −2,71 V |
| Zinco | 65,38 g | 2 | 820 mAh/g | −0,76 V |
| Potássio | 39,10 g | 1 | 685 mAh/g | −2,93 V |

![Gráfico de pontos com a carga por grama no eixo horizontal e o potencial no vertical: o lítio fica sozinho no canto de cima à direita; o alumínio guarda muita carga mas com pouca tensão; potássio, cálcio e sódio têm tensão alta mas pouca carga; o zinco fica embaixo à esquerda](img/artigos/periodico-metais-da-bateria.svg "Contas nossas, com os valores da tabela. São números teóricos do metal puro, um jeito de comparar os candidatos, e não o desempenho de uma bateria pronta.")

O gráfico mostra o porquê. O alumínio guarda bastante carga, porque cede três elétrons por átomo, mas empurra com pouca força. O potássio empurra quase tão forte quanto o lítio, mas é pesado. Só o lítio fica sozinho no canto de cima à direita: **muita carga por grama e muita força**.

Uma ressalva honesta: o lítio não é o campeão de carga por grama em todos os metais. O **berílio**, o elemento 4, cede dois elétrons por átomo e chega a **5.948 mAh/g**. Mas ele empurra os elétrons com bem menos força (−1,85 V), é raro e é tóxico: respirar o pó de berílio causa uma doença grave nos pulmões. Por isso ele nem entra na lista de candidatos.

## A bateria por dentro

As baterias de celular não usam lítio metálico puro, que é reativo demais para ser carregado e descarregado com segurança milhares de vezes. Em vez disso, o lítio fica guardado, como **íon**, entre camadas de outros materiais:

- do lado negativo, entre as folhas de carbono do **grafite**, até a fórmula LiC₆: um lítio para cada seis carbonos;
- do lado positivo, num óxido de metal, como o **óxido de lítio e cobalto** (LiCoO₂).

![Desenho de uma bateria: à esquerda, camadas de grafite com lítio guardado; à direita, camadas de óxido de cobalto; no meio, o líquido que os íons de lítio atravessam; por cima, um fio que leva os elétrons até o celular](img/artigos/periodico-bateria-de-litio.svg "O que acontece enquanto você usa o celular. Desenho nosso, simplificado.")

Quando você usa o celular, cada lítio guardado no grafite solta um elétron e atravessa o líquido do meio, o **eletrólito**, como íon positivo. O elétron não consegue atravessar o líquido: ele dá a volta por fora, pelo circuito do celular, e é essa corrente que acende a tela. Do outro lado, íon e elétron se reencontram no óxido de cobalto:

$$ LiC<sub>6</sub> → C<sub>6</sub> + Li<sup>+</sup> + e<sup>−</sup> &nbsp;&nbsp;&nbsp;&nbsp; CoO<sub>2</sub> + Li<sup>+</sup> + e<sup>−</sup> → LiCoO<sub>2</sub>

Ao carregar, o carregador força o caminho de volta, e o lítio retorna para o grafite. Nada é queimado nem gasto: o lítio só vai e volta. Uma célula dessas trabalha com uma tensão de cerca de **3,6 a 3,7 volts**.

## Quanto lítio anda numa carga

Fizemos a conta para um celular com bateria de **5.000 mAh**, um tamanho comum hoje, a 3,7 volts.

A energia é a carga vezes a tensão:

$$ <var>E</var> = <var>Q</var> · <var>V</var> = 5 Ah × 3,7 V = 18,5 Wh

São **66.600 joules**. Para ter uma ideia, é a energia necessária para levantar uma pessoa de 70 quilos a uns **97 metros** de altura, mais ou menos um prédio de 30 andares.

E quanto lítio faz esse trabalho? Os 5 ampères-hora são 18.000 coulombs. Dividindo pela constante de Faraday, dá 0,187 mol de elétrons, e portanto 0,187 mol de íons de lítio, que pesam:

$$ 0,187 mol × 6,94 g/mol ≈ 1,3 g

Só **1,3 grama de lítio** atravessa a bateria numa carga completa, menos que o peso de uma moeda pequena. Para guardar esse lítio no lado do grafite são precisos, no mínimo, uns 13 gramas de carbono. O resto da bateria é o óxido do outro lado, o eletrólito, o separador, as folhas de metal que coletam os elétrons e a embalagem. Por isso uma bateria inteira pesa dezenas de gramas, e não um.

## Quem inventou

| Ano | Passo |
|---|---|
| anos 1970 | M. Stanley Whittingham cria eletrodos que guardam íons entre camadas; em 1974, usa sulfeto de titânio |
| 1980 | John Goodenough troca o lado positivo pelo óxido de lítio e cobalto, que dá mais tensão |
| 1985 | Akira Yoshino monta a bateria com carbono no lado negativo, sem lítio metálico |
| 1991 | a Sony começa a vender as primeiras baterias recarregáveis de íons de lítio |
| 2019 | Whittingham, Goodenough e Yoshino recebem o Prêmio Nobel de Química |

## De onde vem o lítio

O lítio não é raro, mas está espalhado em pouca concentração. Ele é extraído de dois jeitos principais. Num, a partir de **salmouras**, água muito salgada que fica sob os desertos de sal: a água é bombeada para grandes piscinas rasas e evapora ao sol, e o lítio vai se concentrando. No outro, a partir de rochas, sobretudo de um mineral chamado **espodumênio**.

![Imagem de satélite de um deserto de sal na Argentina, com um conjunto de piscinas retangulares em tons de laranja, vermelho e amarelo ao lado da planície branca de sal](img/artigos/periodico-salar-de-olaroz.jpg "Piscinas de evaporação de lítio no Salar de Olaroz, em Jujuy, na Argentina, a 3.900 metros de altitude. As cores mudam conforme a salmoura vai ficando mais concentrada. Imagem: Coordenação-Geral de Observação da Terra/INPE, licença CC BY-SA 2.0, via Wikimedia Commons.")

Chile, Bolívia e Argentina formam o chamado **Triângulo do Lítio**, cheio desses desertos de sal. A Austrália é grande produtora a partir de rochas, e a China também. O Brasil aparece na lista de produtores.

## E se fosse sódio?

O sódio é o vizinho de baixo do lítio na tabela, e é muito mais abundante: está no sal de cozinha e na água do mar. Por isso já existem **baterias de íons de sódio**, que usam materiais mais baratos e não dependem das poucas regiões onde o lítio é extraído.

A nossa tabela mostra o preço dessa troca. O átomo de sódio pesa mais de três vezes o de lítio, então cada grama guarda menos carga (1.166 contra 3.862 mAh), e ele empurra os elétrons com um pouco menos de força (−2,71 contra −3,04 V). O íon de sódio também é maior e entra e sai das camadas mais devagar. O resultado é uma bateria que guarda menos energia no mesmo peso: algo como 75 a 200 watts-hora por quilo, contra 160 a 300 nas de lítio. Para um celular, que precisa ser leve, o lítio continua vencendo. Para guardar energia parada, onde peso importa menos, o sódio pode ser uma boa saída. Contamos como o sódio se comporta sozinho, e por que ele vira o sal da comida junto com o cloro, em [Sódio e cloro: dois perigos que viram sal de cozinha](https://iluminarapps.com/artigos/sodio-e-cloro-dois-perigos-que-viram-sal-de-cozinha/).

## Cuidado com a bateria

O eletrólito dessas baterias é inflamável. Uma bateria furada, amassada, estufada ou muito quente pode pegar fogo. Por isso: não use uma bateria estufada, não deixe o celular carregando debaixo do travesseiro e não jogue baterias no lixo comum. Leve a um ponto de coleta.

## No Laboratório Periódico

No [Laboratório Periódico](https://play.google.com/store/apps/details?id=com.eduardo.laboratorioperiodico), o lítio aparece na tabela periódica do jogo, no grupo 1, com massa 7,0 e o rótulo de **metal alcalino**. O sódio, da mesma família, é um dos heróis com que você começa a aventura. As duas cartas vêm da mesma tabela de dados com fontes que o jogo usa para tudo, como contamos em [A tabela periódica virou a tela de escolha do time](https://iluminarapps.com/artigos/a-tabela-periodica-virou-a-tela-de-escolha-do-time/). Quando você olhar para o lítio no jogo, já sabe por que ele está, neste momento, no bolso de quase todo mundo.

## O que dá para aprender com isso

A escolha de um material quase nunca depende de uma qualidade só. O lítio venceu porque é ao mesmo tempo o metal mais leve e o que empurra os elétrons com mais força, e as duas coisas aparecem direto na tabela periódica: o número de prótons decide a massa do átomo, e a família decide como ele lida com os elétrons. Uma bateria de celular é a tabela periódica trabalhando a seu favor o dia inteiro.

Se quiser conhecer os elementos jogando, o Laboratório Periódico é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratorioperiodico).

## Fontes

- Wikipedia. "Lithium": densidade, massa atômica, Triângulo do Lítio, salmouras e espodumênio, países produtores.
- Wikipedia. "Lithium-ion battery": história (Whittingham, Goodenough, Yoshino, Sony em 1991, Nobel de 2019), tensão de 3,6 a 3,7 V, grafite e LiC₆ com 372 mAh/g, energia de 160 a 300 Wh/kg, eletrólito inflamável.
- Wikipedia. "Sodium-ion battery": motivos para usar sódio, íon maior e mais lento, energia de 75 a 200 Wh/kg.
- Potenciais padrão de redução: tabela do *CRC Handbook of Chemistry and Physics*, via Wikipedia, "Standard electrode potential (data page)".
- Wikipedia. "Beryllium" e "Berylliosis": massa atômica 9,01, dois elétrons por átomo, toxicidade do pó.
- The Nobel Prize. "The Nobel Prize in Chemistry 2019".
- Dados do jogo: tabela periódica do Laboratório Periódico (lítio no grupo 1, massa 7,0, metal alcalino) e lista de heróis iniciais.
- Contas próprias: carga por grama dos sete metais, energia da bateria de 5.000 mAh, lítio e grafite numa carga completa, num script curto guardado com os arquivos do artigo.
- Fotos: lítio por Jurii (CC BY 3.0); Salar de Olaroz, Coordenação-Geral de Observação da Terra/INPE (CC BY-SA 2.0); ambas via Wikimedia Commons. Gráficos: nossos.
