titulo: Por que toda reação do Laboratório Periódico tem fonte, e o que acontece quando não tem
descricao: No jogo, erro de química é bug mais grave que travamento. Quebramos a química do jogo de seis jeitos e o validador recusou todos.
data: 2026-12-14
app: laboratorio-periodico
serie: Bastidores dos jogos
---
O Laboratório Periódico é um jogo de batalha por turnos em que os heróis são elementos químicos. Você junta sódio e cloro, e eles reagem de verdade: a equação aparece na tela, o produto tem nome e fórmula, e o golpe só é forte contra o vilão quando existe uma reação real que explique isso.

Um jogo assim tem um risco que um jogo de fantasia não tem: ele pode ensinar errado. Uma fórmula inventada numa batalha divertida fica na cabeça de quem joga. Por isso a primeira regra do projeto, escrita antes de qualquer linha de código, é esta: **erro de química é bug grave, mais grave que o jogo travar.**

Este artigo mostra como essa regra virou código, o que medimos ao tentar quebrá-la e o que o jogo faz quando a química não tem resposta pronta.

![Tela do Caderno de reações do Laboratório Periódico, com equações como 2 Na(s) + Cl₂(g) → 2 NaCl(s)](img/periodico-caderno.jpg "O Caderno de reações guarda cada reação descoberta, sempre com a equação balanceada e uma explicação curta.")

## Uma fonte para cada frase

Toda a química do jogo mora num único arquivo de dados: os 32 elementos, as 51 reações, os 9 decaimentos radioativos, os vilões, as curiosidades e as frases que aparecem na tela. Nada de química fica escondido no código.

E cada item desse arquivo tem um campo chamado `fonte`. Não é um comentário opcional: é uma lista de códigos que apontam para uma tabela de 150 fontes. Hoje, 87 dessas entradas são páginas do PubChem (o banco de dados de química dos Institutos Nacionais de Saúde dos Estados Unidos) e 48 são seções do livro *Chemistry*, da OpenStax, um livro de química geral aberto e gratuito. As outras são da Royal Society of Chemistry, da IUPAC, do NIST e de outras referências.

A regra para uma fonte entrar também está escrita: valem bancos de dados e livros de química geral reconhecidos. "Parece certo" não é fonte. Quando faltar um fato verificado, o fato não entra no jogo.

Até o que não é química recebe uma marcação. O nome de um golpe, como "Chuva de Cristais", e a cor dele apontam para a fonte F00, que diz literalmente "decisão de design do projeto". Isso separa o que é escolha do jogo do que é afirmação sobre o mundo real.

## O validador: um professor que não cansa

Ter uma fonte não basta. Uma equação pode ter fonte e ainda assim ter sido copiada errada. Por isso o projeto tem um validador, um programa que lê o arquivo de dados inteiro e confere cinco coisas toda vez que alguém mexe na química:

1. toda equação conserva os átomos: o que entra é o que sai;
2. todo produto correto é eletricamente neutro;
3. toda alternativa errada do quiz é **não** neutra, para não existir uma "errada" que na verdade está certa;
4. toda reação com sódio, potássio, hidrogênio, cloro, flúor, bromo ou fósforo branco tem aviso de perigo;
5. todo fato, texto e reação tem o campo `fonte` preenchido, com uma fonte que existe.

Se qualquer uma falhar, o programa termina com erro e o trabalho não avança. Hoje, rodando nos dados atuais do jogo, a resposta é: "OK: 32 elementos, 51 reações, 9 decaimentos, 22 vilão(ões), 35 ambiente(s), 150 fontes, 118 cartas."

## A primeira conferência: contar átomos

A regra mais antiga da química moderna diz que numa reação nada some e nada aparece do nada. Os átomos só trocam de parceiro. Para a reação do sódio com o cloro:

$$ 2 Na(s) + Cl<sub>2</sub>(g) → 2 NaCl(s)

*Na* é o sódio, *Cl* é o cloro e *NaCl* é o cloreto de sódio, o sal de cozinha. O *2* na frente é o coeficiente: quantas unidades de cada coisa participam. O *2* pequeno em Cl₂ diz que o gás cloro anda em pares de átomos. As letras entre parênteses são o estado físico: *s* sólido, *l* líquido, *g* gás e *aq* dissolvido em água.

Contando: antes da seta há 2 átomos de sódio e 2 de cloro; depois, 2 unidades de NaCl, ou seja, 2 de sódio e 2 de cloro. Confere. O validador faz essa contagem em todas as equações do jogo, inclusive nas que têm parênteses, como Mg(OH)₂, em que o 2 multiplica tudo o que está dentro.

## A segunda conferência: a fórmula precisa ser neutra

Contar átomos não pega tudo. A fórmula NaCl₂ pode aparecer numa equação balanceada e mesmo assim não existir nas condições do jogo. Para isso o validador usa os **estados de oxidação**, uma espécie de carga que cada elemento assume no composto. No sal de cozinha, o sódio fica com +1 e o cloro com −1. A soma tem de dar zero:

$$ Σ (<var>estado de oxidação</var> × <var>quantidade de átomos</var>) = 0

O Σ (a letra grega sigma) quer dizer "some tudo". Para NaCl: (+1) × 1 + (−1) × 1 = 0. Neutro, existe. Para NaCl₂: (+1) × 1 + (−1) × 2 = −1. Sobra carga, e o validador recusa.

O jogo usa a mesma conta ao contrário para montar o quiz. Quando ele pergunta o que se forma quando o sódio é aquecido em oxigênio puro, a resposta é o peróxido de sódio:

$$ 2 Na(s) + O<sub>2</sub>(g) → Na<sub>2</sub>O<sub>2</sub>(s)

No peróxido, cada oxigênio tem −1, e não o −2 de costume: (+1) × 2 + (−1) × 2 = 0. As alternativas erradas, Na₃O₂ e NaO₄, dão +1 e −3. O validador exige que toda alternativa errada dê diferente de zero. Se alguém, sem querer, colocasse como "errada" uma fórmula neutra, o jogador poderia marcar uma resposta quimicamente possível e ser punido por isso.

Esse caso do peróxido, aliás, é um erro que o projeto registrou para nunca repetir. Em uma versão antiga do protótipo, o jogo dizia que o sódio formava Na₂O. O livro da OpenStax diz que, aquecido em oxigênio puro, ele forma Na₂O₂. Hoje a pergunta cita a condição, porque sem ela a resposta muda.

## Quebramos o jogo de seis jeitos

Para este artigo, fizemos uma cópia dos dados do jogo, estragamos a química de propósito e rodamos o validador do próprio jogo. O jogo publicado não foi tocado. Este foi o resultado:

| O que estragamos | O que o validador respondeu |
|---|---|
| tiramos o 2 do NaCl: 2 Na + Cl₂ → NaCl | equação não conserva átomos |
| trocamos o produto por NaCl₂ | produto não aparece na equação e não é neutro |
| pusemos NaCl como alternativa errada do quiz | distrator é neutro (vira resposta certa) |
| apagamos a fonte da reação | campo 'fonte' vazio |
| tiramos o aviso de perigo do sódio | reação com reagente perigoso sem aviso |
| tiramos água da equação da ferrugem | equação não conserva átomos |

Seis erros, seis recusas. Em todos os casos o programa terminou com código de erro, que é o sinal para o trabalho parar ali até o erro ser corrigido.

![Comparação: a equação 2 Na + Cl₂ → 2 NaCl confere 2 átomos de cada lado; a versão quebrada 2 Na + Cl₂ → NaCl não confere](img/artigos/periodico-contagem-atomos.svg "Em cima, a equação como está no jogo. Embaixo, a versão que quebramos de propósito, com a mensagem real do validador.")

O caso da ferrugem é o mais interessante. A ferrugem não tem uma fórmula fixa: ela prende uma quantidade variável de água, e por isso se escreve com uma letra *n*:

$$ 4 Fe(s) + 3 O<sub>2</sub>(g) + 2<var>n</var> H<sub>2</sub>O(l) → 2 Fe<sub>2</sub>O<sub>3</sub>·<var>n</var>H<sub>2</sub>O(s)

*Fe* é o ferro, *O₂* o oxigênio do ar e *H₂O* a água. O ponto no meio da fórmula da ferrugem quer dizer "junto com": óxido de ferro com *n* moléculas de água presas. Como o *n* pode valer qualquer coisa, o validador testa a equação com *n* igual a 1, 2, 3 e 5. Ela tem de fechar em todos. Quando trocamos o 2*n* por *n*, ela não fechou em nenhum.

## E quando a química não tem resposta pronta?

Esta é a parte que mais diz sobre o jogo. Há três situações em que a resposta honesta é "não há reação aqui", e o jogo foi desenhado para dizer isso em vez de inventar.

**Quando os elementos não reagem.** Nem todo par de elementos se combina. Para esses casos, o jogo tem 27 explicações, também com fonte. Se você junta cloro e oxigênio, ele explica que os óxidos de cloro não se formam pela ação direta dos dois elementos. Se você usa o hélio, ele diz que não se conhecem compostos estáveis de hélio, porque a camada de valência dele está completa.

**Quando nenhuma fonte escreve a equação.** A fuligem é um dos vilões da ilha do Carbono. Todo livro diz que ela se forma quando algo com carbono queima sem oxigênio suficiente. Mas nenhuma das fontes aceitas escreve uma equação balanceada dessa formação, com todos os produtos. Então o jogo não escreve também: a fuligem aparece só com o texto, e o arquivo de dados registra o motivo, com a data da pesquisa. Seria fácil inventar uma equação plausível. O jogo prefere mostrar menos e mostrar certo.

**Quando o golpe não tem química por trás.** "Super eficaz" só aparece quando existe uma reação documentada entre o composto e o vilão, e a equação vai para o registro da batalha. O ácido clorídrico é super eficaz contra a Ferrugem porque dissolve o óxido de ferro, e é por isso que ele é usado para limpar metal enferrujado. Sem reação documentada, o dano é neutro e o jogo não comenta nada de química.

![Batalha do Laboratório Periódico contra a Ferrugem das Galerias, com a fórmula Fe₂O₃·nH₂O no alto da tela](img/periodico-golpe_anunciado.jpg "Até o nome do vilão vem com a fórmula real. Vida, energia e turnos são regras do jogo, e o jogo nunca diz que um composto “dá vida”.")

## A segunda leitura

O validador confere contas, mas não sabe ler. Ele não percebe se uma frase está imprecisa. Para isso, cada ilha nova passa por uma revisão separada, registrada em parecer: já são 12 pareceres no projeto. Um revisor abre as fontes citadas e confere cada equação, cada texto e até o nome de cada golpe.

Três exemplos reais do que essa revisão pegou:

- a curiosidade "dois terços do corpo humano é oxigênio" estava sem a expressão "em massa". Contando átomos, e não massa, o oxigênio não chega a dois terços. A frase virou "cerca de dois terços da massa do corpo humano é oxigênio";
- um golpe do cloreto de níquel se chamava "Tornado Esmeralda" e era verde. O cloreto de níquel anidro, sem água, que é o da reação, é amarelo. O golpe virou "Tornado Dourado";
- duas alternativas erradas do quiz do cromo davam uma carga média do cromo dentro da faixa comum dos compostos dele. Foram trocadas por fórmulas impossíveis de verdade.

Sendo transparentes: esse revisor não é um professor de química. É um revisor automático, instruído a abrir cada fonte e a recusar o que ela não sustenta por inteiro. É exatamente por isso que a regra é tão rígida: o que nenhuma fonte aceita confirma não entra no jogo. Se você é professor ou estudante de química e encontrar um erro, [escreva para nós](https://iluminarapps.com/#contato). Erro de química continua sendo o bug mais grave.

## De onde vem essa química

As duas conferências do validador têm mais de duzentos anos.

A ideia de que nada se perde numa reação ficou famosa com **Antoine Lavoisier**, que pesava com cuidado tudo o que entrava e saía das reações em recipientes fechados. Ele a apresentou no *Tratado elementar de química*, de 1789. A frase popular "na natureza nada se cria, nada se perde, tudo se transforma" é um resumo dessa ideia.

Em 1808, **John Dalton** propôs que a matéria é feita de átomos que se combinam em proporções de números inteiros. É por isso que existe NaCl e não "Na₁,₃Cl": é essa ideia que torna possível contar átomos dos dois lados da seta.

E em 1869 **Dmitri Mendeleev** organizou os elementos conhecidos numa tabela pelas propriedades que se repetiam. Ele deixou lacunas para elementos que ainda não tinham sido descobertos e previu como eles seriam. A tabela que dá nome ao jogo, com os 118 elementos de hoje, é herdeira direta dela.

## O que dá para aprender com isso

Um jogo educativo não precisa ser chato para ser correto, mas precisa ser correto para ser educativo. A diversão do Laboratório Periódico está nas batalhas, nos personagens e nas combinações. A química por baixo é tratada como um livro didático seria: com fonte, conferência e revisão.

E há uma lição que vale para fora do jogo. Quando não se sabe, o certo é dizer que não se sabe, como faz a fuligem sem equação. Inventar uma resposta plausível é fácil. Admitir o limite do que se pode afirmar é o que torna o resto confiável.

O Laboratório Periódico é grátis na Google Play e também pode ser jogado no navegador.

## Fontes

- Lavoisier, A. *Traité élémentaire de chimie* (1789).
- Dalton, J. *A New System of Chemical Philosophy* (1808).
- Mendeleev, D. "Über die Beziehungen der Eigenschaften zu den Atomgewichten der Elemente", *Zeitschrift für Chemie* 12 (1869).
- OpenStax. *Chemistry 2e*, seções 4.1 (escrever e balancear equações químicas) e 18.9 (oxigênio e seus compostos). Também *Chemistry* (1ª ed.), seção 17.6 (corrosão).
- PubChem (Institutos Nacionais de Saúde dos EUA): fichas do ácido clorídrico e do carbono, entre outras citadas pelo jogo.
- As medições foram feitas por nós: rodamos o validador do próprio Laboratório Periódico numa cópia dos dados, estragada de propósito de seis jeitos diferentes.
