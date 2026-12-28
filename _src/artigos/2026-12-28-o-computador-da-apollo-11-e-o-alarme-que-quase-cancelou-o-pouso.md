titulo: O computador da Apollo 11 e o alarme que quase cancelou o pouso na Lua
descricao: Tinha 4 KB de memória de trabalho, um programa tecido em fios e travou com alarmes 3 minutos antes do pouso. Por que a missão continuou, com as contas.
data: 2026-12-28
app: orbita
serie: História da computação
---
No dia 20 de julho de 1969, a uns três minutos de pousar na Lua, uma luz amarela acendeu no painel do módulo lunar **Eagle**, e o computador mostrou um código: **1202**. Neil Armstrong e Buzz Aldrin não sabiam o que ele queria dizer. No controle da missão, em Houston, havia poucos segundos para decidir se o pouso continuava ou era abortado.

O pouso continuou, e o motivo é uma das histórias mais bonitas da computação. O computador da Apollo tinha menos memória do que um arquivo de texto curto, mas o programa dele tinha sido escrito para continuar funcionando quando as coisas dessem errado. Este artigo conta como era essa máquina, o que significava o alarme e por que ele não derrubou a missão.

![O computador de bordo da Apollo aberto, visto de cima: uma caixa metálica com dezenas de módulos retangulares encaixados lado a lado, com etiquetas verdes e roxas](img/artigos/apollo-computador-agc.jpg "O computador de bordo da Apollo (Apollo Guidance Computer) aberto, com os módulos de lógica à mostra. Foto: Autopilot, licença CC BY-SA 3.0, via Wikimedia Commons.")

## Um computador do tamanho de uma mala

O **Apollo Guidance Computer**, ou AGC, foi projetado no Laboratório de Instrumentação do MIT, nos Estados Unidos, e fabricado pela empresa Raytheon. Cada missão levava dois: um na nave de comando e outro no módulo lunar. Ele calculava a navegação, controlava os motores e conversava com os astronautas.

| Característica | Computador da Apollo (Bloco II) |
|---|---|
| Memória de trabalho | 2.048 palavras, cerca de 4 KB |
| Memória do programa | 36.864 palavras, cerca de 72 KB |
| Tamanho da palavra | 16 bits (15 de dados e 1 de conferência) |
| Relógio | 2,048 MHz |
| Tempo de um acesso à memória | 11,72 microssegundos |
| Peças de lógica | cerca de 2.800 circuitos integrados, quase todos com portas NOR |
| Peso e tamanho | 32 kg, 61 × 32 × 17 cm |

A memória era contada em **palavras**, e não em bytes. Para comparar com os números de hoje, basta converter:

$$ <var>bytes</var> = <var>palavras</var> × <var>bits por palavra</var> / 8

Com 2.048 palavras de 16 bits, a memória de trabalho dava 2.048 × 16 / 8 = **4.096 bytes**, ou 4 KB. Um celular comum com 8 GB de RAM tem cerca de **2 milhões de vezes** isso.

Um detalhe curioso está na última linha da tabela: quase todo o computador foi montado com um único tipo de peça, a **porta NOR**, um circuito que responde "sim" só quando as duas entradas dizem "não". Combinando milhares delas, dá para construir qualquer operação de um computador: somar, comparar, guardar um número. O AGC foi um dos primeiros computadores a usar **circuitos integrados**, os chips, numa época em que eles eram novidade e caros.

![Gráfico de barras em escala logarítmica comparando memórias: 4 KB e 72 KB do computador da Apollo, 9 KB do PDP-1 do Spacewar!, 300 KB do código que escrevemos no Órbita, 27 MB do Órbita instalado e 8 GB de um celular](img/artigos/apollo-memoria-comparada.svg "Cada linha vertical do gráfico vale 10 vezes a anterior. O código do Órbita foi medido no nosso repositório; o APK é o arquivo do jogo para Android.")

Para ter uma ideia, colocamos no gráfico o nosso próprio jogo. Só o código que escrevemos para o Órbita, sem contar o motor Godot, tem **300 KB** de texto, mais de quatro vezes toda a memória de programa da Apollo. A comparação não é exata, porque texto de código e palavras de máquina são coisas diferentes, mas mostra a escala: hoje sobra memória, e em 1969 cada palavra era disputada.

## Um programa tecido em fios

A memória de trabalho do AGC usava pequenos anéis magnéticos, e podia ser apagada e regravada. Já o programa ficava numa **memória de corda** (*core rope memory*), que só podia ser lida. O nome é literal: o programa era **tecido**.

Cada bit dependia de um fio passar **por dentro** ou **por fora** de um anel magnético. Passou por dentro, o bit vale 1; passou por fora, vale 0. Cada anel tinha 192 fios passando por ele ou ao lado dele, o bastante para guardar 12 palavras de 16 bits.

![Desenho de três anéis em fila e dois fios: o fio verde passa por dentro do primeiro e do terceiro anel e contorna o segundo, guardando 1 0 1; o fio azul passa por dentro só do segundo, guardando 0 1 0](img/artigos/apollo-memoria-de-corda.svg "O princípio da memória de corda. Desenho nosso e simplificado: no AGC, cada anel guardava 12 palavras.")

O trabalho de passar os fios era feito em fábricas, por operárias, e os programadores apelidaram o resultado de *LOL memory*, de *Little Old Lady*, "senhorinha" em inglês. A vantagem era que o programa ficava preso na própria trama dos fios, e nenhum erro de um astronauta ou do computador conseguia apagá-lo. A desvantagem vinha junto: depois de tecido, o programa não podia mais ser mudado. Para corrigir um erro, era preciso tecer de novo.

## Conversar com o computador por números

Os astronautas falavam com o AGC por um painel chamado **DSKY** (de *display and keyboard*, mostrador e teclado), com luzes de aviso, números verdes e um teclado de calculadora.

![Painel da nave de comando da Apollo com o DSKY: à esquerda, uma coluna de luzes de aviso com nomes como TEMP, PROG e RESTART; no meio, o mostrador; embaixo, um teclado com os números de 0 a 9 e as teclas VERB, NOUN, CLR, PRO, KEY REL, ENTR e RSET](img/artigos/apollo-dsky-painel.jpg "O DSKY no painel da nave de comando. A luz PROG, na coluna da esquerda, é a que acende num alarme de programa. Foto: domínio público, via Wikimedia Commons.")

Não havia palavras nem menus. Todo comando era formado por dois números de dois dígitos: um **verbo** (*verb*), que dizia a ação, e um **substantivo** (*noun*), que dizia sobre qual dado agir. Na descida da Apollo 11, Aldrin digitou o verbo 16 com o substantivo 68: o verbo 16 manda mostrar um dado e atualizá-lo cerca de duas vezes por segundo, e o substantivo 68 é a diferença entre a altitude medida pelo radar de pouso e a altitude que o computador calculava.

## Os alarmes 1201 e 1202

Foi pouco depois desse pedido que os alarmes começaram. Durante a descida, o computador disparou cinco alarmes de programa, com os códigos **1201** e **1202**. Os dois querem dizer a mesma coisa em linguagem de máquina: **sobrecarga do executivo**.

O "executivo" era a parte do programa que organizava os trabalhos. Cada trabalho em andamento precisava de um pequeno pedaço reservado da memória de trabalho para guardar suas contas. O 1202 queria dizer que esses pedaços tinham acabado (*no core sets*, "sem conjuntos de memória"); o 1201, que tinham acabado as áreas usadas para contas com vetores (*no VAC areas*). Em outras palavras, chegavam pedidos de trabalho mais depressa do que o computador conseguia terminar os anteriores.

A causa estava fora do programa. O **radar de encontro**, usado para achar a nave de comando na volta, mandava ao computador um fluxo constante de sinais falsos, por causa de um erro na especificação de como dois sinais elétricos de 800 Hz deviam ficar sincronizados. Cada sinal roubava um pedacinho do tempo do processador. Na descida, o computador já trabalhava a quase 85% da capacidade, e o radar acrescentou o equivalente a mais 13%:

$$ 85% + 13% = 98%

Sobravam uns 2% de folga. Qualquer trabalho a mais, como atualizar o mostrador duas vezes por segundo, fazia os pedidos se acumularem até a memória reservada acabar.

| Quando | O que aconteceu |
|---|---|
| Descida para a Lua, 20 de julho de 1969 | Aldrin pede o verbo 16 com o substantivo 68 |
| Uns 3 minutos antes do pouso | primeiro alarme de programa, 1202 |
| Nos minutos seguintes | mais alarmes 1202 e 1201, cinco ao todo |
| A cada alarme | o computador reinicia, mantém o essencial e continua guiando a descida |
| 20h17min40s (horário de Greenwich) | a Eagle pousa no Mar da Tranquilidade |

## Por que a missão não foi cancelada

A cada alarme, o AGC fazia um **reinício suave**: abandonava os trabalhos em andamento e recomeçava a partir de pontos de retomada que o programa guardava. Na volta, os trabalhos de menor prioridade ficavam de fora, e os que pilotavam a descida voltavam primeiro.

Isso não foi sorte. Foi projeto da equipe de software do MIT, dirigida por **Margaret Hamilton**. Numa carta citada na biografia dela, Hamilton explicou que o programa tinha sido feito para fazer mais do que reconhecer erros: ele devia **eliminar as tarefas de menor prioridade e restabelecer as mais importantes**.

![Foto em preto e branco de Margaret Hamilton, sorrindo, ao lado de uma pilha de listagens de programa impressas tão alta quanto ela](img/artigos/apollo-margaret-hamilton.jpg "Margaret Hamilton em 1969, ao lado das listagens do software da Apollo feito por ela e pela equipe do MIT. Foto: Draper Laboratory (restauração de Adam Cuerden), domínio público, via Wikimedia Commons.")

No controle da missão, a equipe do oficial de navegação **Steve Bales**, que incluía o engenheiro **Jack Garman**, sabia que esses alarmes eram avisos, e não falhas: enquanto o computador continuasse se recuperando, o pouso estava seguro. A resposta para a Eagle foi "*Go*", siga em frente, e ela se repetiu a cada novo alarme.

Hamilton também é lembrada por ter criado o termo **engenharia de software**. Ela dizia que começou a usá-lo para separar o trabalho de quem escreve programas das outras engenharias, numa época em que programar ainda não era levado a sério como disciplina. O alarme de 1969 é um bom argumento a favor dela: um programa que só funciona quando tudo dá certo não serve para levar pessoas à Lua. Organizar tarefas por prioridade, prever falhas e testar o que acontece quando elas vêm é parte do que se ensina hoje como engenharia de software (aprenda sobre isso em [software.iluminarapps.com](https://software.iluminarapps.com/)).

## E o que isso tem a ver com o Órbita

O computador da Apollo resolvia, com 72 KB de programa, um problema parecido com o do nosso jogo: saber onde a nave está e para onde ela vai, um pequeno passo de tempo de cada vez. O Órbita faz a mesma coisa com a gravidade real da Terra, num passo fixo de 1 segundo simulado. A diferença é que nós temos milhões de vezes mais memória, e um erro custa só uma partida. Para ver como o jogo calcula cada passo, leia [Como o Órbita calcula a trajetória do foguete](https://iluminarapps.com/artigos/como-o-orbita-calcula-a-trajetoria-do-foguete/).

A Apollo também fecha uma história que começou num computador bem maior. Em 1962, o Spacewar! já calculava a gravidade de Newton numa máquina de 730 quilos, como contamos em [Spacewar!, de 1962: o primeiro grande jogo de computador já tinha gravidade de verdade](https://iluminarapps.com/artigos/spacewar-1962-o-primeiro-grande-jogo-de-computador-ja-tinha-gravidade/). Sete anos depois, a mesma física cabia numa caixa de 32 kg, e guiava uma nave de verdade.

## O que dá para aprender com isso

Um computador fraco com um programa bem pensado levou pessoas à Lua. O mais importante não foi a velocidade do processador, mas a decisão de prever o que fazer quando ele não desse conta: escolher o que pode esperar e proteger o que não pode. É uma lição que vale para qualquer programa, de um foguete a um jogo de celular.

Se quiser pilotar órbitas com a física de verdade, o Órbita é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.orbita).

## Fontes

- Wikipedia. "Apollo Guidance Computer": memória de 2.048 e 36.864 palavras de 16 bits, relógio de 2,048 MHz, ciclo de 11,72 µs, circuitos integrados com portas NOR, peso e tamanho, verbo e substantivo, significado dos alarmes 1201 e 1202, carga de 85% e 13% do radar, reinício suave.
- Wikipedia. "Core rope memory": bit 1 ou 0 conforme o fio passa por dentro ou por fora do anel, 192 fios e 12 palavras por anel, operárias e o apelido *LOL memory*.
- Wikipedia. "Margaret Hamilton (software engineer)": direção da divisão de engenharia de software do MIT, a carta sobre eliminar tarefas de menor prioridade, o "Go" de Jack Garman e o termo engenharia de software.
- Wikipedia. "Apollo 11": cinco alarmes de programa e horário do pouso.
- Eyles, D. "Tales from the Lunar Module Guidance Computer", 27ª Conferência Anual de Orientação e Controle da AAS (2004): o relato de um dos programadores do módulo lunar sobre os alarmes, usado como referência pelas páginas acima.
- Medições e contas próprias: conversão das memórias, comparação com o celular e tamanho do código do Órbita (pasta scripts do repositório do jogo, 307.577 bytes em 28/12/2026), num script curto guardado com os arquivos do artigo.
- Fotos: computador por Autopilot (CC BY-SA 3.0); DSKY (domínio público); Margaret Hamilton, Draper Laboratory, restauração de Adam Cuerden (domínio público); todas via Wikimedia Commons. Gráficos: nossos.
