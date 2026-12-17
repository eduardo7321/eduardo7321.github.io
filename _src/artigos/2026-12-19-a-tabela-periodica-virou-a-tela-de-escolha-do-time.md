titulo: A tabela periódica virou a tela de escolha do time: bastidores do Laboratório Periódico
descricao: No Laboratório Periódico, você escolhe o time numa tabela periódica de verdade. Como ela foi montada e o erro de 3A que o revisor de química achou.
data: 2026-12-19
app: laboratorio-periodico
serie: Bastidores dos jogos
---
Antes de cada batalha do Laboratório Periódico, o jogador escolhe três elementos para formar o time. A primeira versão dessa tela era uma lista. Funcionava, mas não ensinava nada: "Cromo, Ferro, Sódio" em fila não diz quem é parecido com quem.

Em 13 de novembro de 2026, a lista virou uma **tabela periódica**, com os elementos no grupo e no período de verdade. Este artigo conta por que fizemos essa troca, como a tabela do jogo é montada e um erro sutil que só apareceu quando um revisor de química olhou as perguntas do quiz.

![Tela de escolha do time do Laboratório Periódico: uma tabela periódica com 18 colunas e 7 linhas, os elementos já ganhos acesos, Hidrogênio, Cobre e Oxigênio escolhidos e uma pista sobre o vilão da fase](img/artigos/periodico-escolha-do-time.jpg "A tela de escolha do time. Os elementos ganhos ficam acesos no seu grupo e período; embaixo, cada vaga mostra o número atômico, o grupo e o período.")

## Por que uma tabela, e não uma lista

O objetivo do jogo é fazer o jogador gostar de química enquanto aprende química de verdade. A tabela periódica é a ferramenta mais poderosa da química, justamente porque a **posição** de um elemento já diz muito sobre ele. Elementos da mesma coluna, o mesmo **grupo**, se comportam de forma parecida: sódio e potássio, no grupo 1, reagem com força com a água; flúor, cloro e bromo, no grupo 17, formam sais com esses metais.

No documento de design do jogo, a decisão ficou registrada assim: escolher o time numa tabela "é o que transforma a tabela periódica em decisão do jogador: pensar 'quem eu levo?' já é pensar química". Se o vilão da fase é a Ferrugem e você precisa de alguém que forme ácido clorídrico com o hidrogênio, vai procurar no grupo 17, e vai acabar aprendendo onde fica o grupo 17.

## Como a tabela do jogo é montada

O Laboratório Periódico tem 32 elementos nas batalhas. A tela de escolha desenha uma grade de **18 colunas**, os grupos, e tantas linhas quantos forem os **períodos** necessários. Cada elemento entra na casa certa, lida dos dados do jogo, e não de uma posição desenhada à mão.

Os elementos já ganhos ficam acesos e podem ser tocados. Os outros aparecem apagados. Embaixo, as três vagas do time mostram o retrato do herói, o nome, o **número atômico** (quantos prótons o átomo tem), o grupo e o período. Ao lado, uma pista conta se o time escolhido consegue formar um composto que é a fraqueza do vilão da fase, mas o jogo deixa jogar mesmo sem ela.

Três detalhes deram mais trabalho do que parece:

- **Nem toda casa existe.** A tabela real tem buracos: o 1º período tem só 2 elementos, o hidrogênio e o hélio, e o 2º e o 3º têm 8 cada. Uma grade de 18 × 7 cheia de quadradinhos ficaria errada. No código, uma função pequena, comentada com "a tabela real tem 2 casas no 1º período, 8 no 2º e no 3º e 18 a partir do 4º", decide quais casas desenhar.
- **O urânio não tem grupo.** Pela tabela da IUPAC, a união internacional que padroniza a química, os actinídios (do número atômico 89 ao 103) não recebem número de grupo. No arquivo de dados do jogo, o urânio está como "grupo: nenhum, período 7". A tela coloca esses elementos numa linha à parte, embaixo, como nas tabelas impressas.
- **A tela muda de tamanho.** Com poucos elementos ganhos, a tabela tem 5 linhas e casas grandes. Quando o jogador chega à ilha dos radioativos, aparecem o rádio, o radônio e o urânio, e a tabela ganha os períodos 6 e 7 e a linha dos actinídios. As casas encolhem para tudo continuar cabendo na tela do celular.

Toda posição tem fonte: a tabela oficial da IUPAC. E um programa de verificação, rodado a cada mudança nos dados, confere que nada saiu do lugar. O jogo guarda toda a química num arquivo de dados único, e acrescentar um elemento não exige mexer no código (aprenda sobre formatos de dados como JSON em [software.iluminarapps.com](https://software.iluminarapps.com/)).

## O erro do "3A"

Quando a tabela entrou no jogo, o quiz ganhou perguntas novas. Depois da primeira vez que o jogador forma um composto, o jogo passou a perguntar também o número atômico ou o grupo de um elemento, com quatro alternativas.

O revisor de química do projeto, ao conferir essa rodada, encontrou um problema no alumínio. O alumínio está no **grupo 13** e no **período 3**. Uma das alternativas erradas sorteadas para "qual é o grupo do alumínio?" era o 3, tirado do número do período. Só que, numa numeração antiga dos grupos, ainda ensinada em muitas escolas no Brasil, o alumínio é do grupo **3A**.

Um aluno que aprendeu a numeração antiga poderia marcar "3" e ser corrigido pelo jogo, mesmo sabendo a resposta. A correção foi dupla: a pergunta passou a dizer "de 1 a 18", deixando claro qual numeração vale, e o sorteio passou a descartar qualquer alternativa errada igual ao número antigo do grupo. Ganhou um teste automático próprio, para o erro não voltar.

## As duas numerações

A numeração de 1 a 18 é a recomendada pela IUPAC desde 1988. Antes dela, conviviam dois sistemas de letras, um americano e um europeu, que davam nomes diferentes aos mesmos grupos. A tabela mostra a correspondência nos grupos principais:

| Numeração atual (IUPAC, 1 a 18) | Numeração antiga (letras) | Exemplos no jogo |
|---|---|---|
| 1 | 1A | H, Na, K |
| 2 | 2A | Mg, Ca, Ra |
| 13 | 3A | B, Al |
| 14 | 4A | C, Si, Sn, Pb |
| 15 | 5A | N, P |
| 16 | 6A | O, S, Po |
| 17 | 7A | F, Cl, Br |
| 18 | 8A ou 0 | He, Ne, Ar, Xe, Rn |

Nos grupos de 3 a 12, os metais de transição, como o cromo, o ferro e o cobre, as letras antigas eram ainda mais confusas, e é por isso que a numeração simples venceu.

## Por que os períodos têm 2, 8, 18 e 32 casas

O tamanho de cada linha da tabela não é arbitrário. Ele vem de como os elétrons se arrumam em volta do núcleo. Cada **camada** de elétrons comporta no máximo:

$$ <var>N</var><sub>máx</sub> = 2<var>n</var><sup>2</sup>

*n* é o número da camada (1, 2, 3, 4...) e *N*, com o índice "máx", é quantos elétrons cabem nela. Para *n* = 1, 2, 3 e 4, isso dá 2, 8, 18 e 32.

Os períodos da tabela têm exatamente esses tamanhos, mas cada um, menos o primeiro, aparece duas vezes: 2, 8, 8, 18, 18, 32, 32. A repetição vem da ordem em que os subníveis de energia são preenchidos, que não segue a ordem simples das camadas. É por isso que o 4º período ganha de repente os dez metais de transição no meio, e o jogo precisa desenhar a tabela "aberta" no centro.

## Mendeleev deixou casas vazias

A primeira tabela periódica que ficou famosa foi publicada pelo químico russo **Dmitri Mendeleev** em 1869. Ele ordenou os elementos conhecidos pelo peso atômico e os agrupou por semelhança química. A ousadia estava nos pontos de interrogação.

![A tabela periódica de Mendeleev, de 1869, em russo: os elementos escritos em colunas com seus pesos atômicos, e alguns lugares marcados com ponto de interrogação, como ?=68 e ?=70](img/artigos/periodico-tabela-mendeleev-1869.jpg "A primeira versão da tabela de Mendeleev, de 1869. Os pontos de interrogação, como ?=68 e ?=70, são elementos que ele previu antes de serem descobertos. Imagem em domínio público, via Wikimedia Commons.")

Onde o padrão pedia um elemento que ninguém conhecia, Mendeleev deixou o lugar vazio e, em 1871, descreveu como esse elemento deveria ser. Os químicos encontraram depois:

| Elemento previsto | Previsão de Mendeleev | Descoberto | Valor medido hoje |
|---|---|---|---|
| eka-alumínio | peso atômico perto de 68, densidade perto de 6,0 g/cm³ | gálio, em 1875 | 69,72; 5,91 g/cm³ |
| eka-boro | entre o cálcio e o titânio | escândio, em 1879 | 44,96 |
| eka-silício | peso atômico 72, densidade 5,5 g/cm³ | germânio, em 1886 | 72,63; 5,32 g/cm³ |

É a mesma sensação que o jogo tenta dar com as casas apagadas: há um lugar ali, e ele está esperando um elemento.

Hoje a tabela tem 118 elementos, e a última linha foi completada em 2016, quando a IUPAC aprovou os nomes do nihônio, do moscóvio, do tenesso e do oganessônio. A tabela completa, com nomes em português da Sociedade Brasileira de Química e dados do PubChem, também está no jogo: é o baralho do modo **Duelo de Cartas**, com uma carta para cada um dos 118 elementos.

## O que dá para aprender com isso

A tabela periódica não é uma lista para decorar: é um mapa. Saber onde um elemento está já diz com quem ele se parece, quantos elétrons tem na última camada e com quem tende a reagir. Colocar a tabela na tela de escolha do time foi o jeito que encontramos de fazer o jogador usar esse mapa sem perceber que está estudando.

Outros bastidores do jogo estão em [Por que toda reação do Laboratório Periódico tem fonte](https://iluminarapps.com/artigos/por-que-toda-reacao-do-laboratorio-periodico-tem-fonte/) e, do lado da química, em [Por que o alumínio não enferruja como o ferro](https://iluminarapps.com/artigos/por-que-o-aluminio-nao-enferruja-como-o-ferro/). O Laboratório Periódico é [grátis na Google Play](https://play.google.com/store/apps/details?id=com.eduardo.laboratorioperiodico).

## Fontes

- IUPAC. *Periodic Table of Elements* (versão de 4 de maio de 2022): grupos e períodos dos elementos do jogo.
- Fluck, E. "New notations in the periodic table", *Pure and Applied Chemistry* 60, 431–436 (1988): a numeração dos grupos de 1 a 18.
- Sociedade Brasileira de Química. *Tabela Periódica dos Elementos*, versão 5.0 (junho de 2025): nomes em português e pesos atômicos.
- PubChem. *Periodic Table*: números atômicos, símbolos e pesos atômicos dos 118 elementos.
- Lima, G. M.; Barbosa, L. C. A.; Filgueiras, C. A. L. "Origens e consequências da tabela periódica", *Química Nova* 42(10), 1125–1145 (2019).
- Mendeleev, D. I. "Опыт системы элементов" (1869): a tabela da imagem, em domínio público, via Wikimedia Commons.
- Wikipedia, "Mendeleev's predicted elements": as previsões de 1871 para o eka-alumínio, o eka-boro e o eka-silício.
- IUPAC (2016): nomes e símbolos dos elementos 113, 115, 117 e 118.
- Documentos do projeto Laboratório Periódico: documento de design (decisão de 13/11/2026), parecer do revisor químico da mesma data e código da tela de escolha do time.
