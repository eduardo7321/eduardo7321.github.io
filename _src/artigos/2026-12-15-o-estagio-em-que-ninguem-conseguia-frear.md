titulo: O estágio em que ninguém conseguia frear
descricao: No estágio 3.1 do Órbita, frear até o alvo virou sorte. Medimos o porquê: cada toque no motor pulava mais que a largura do alvo. Veja como corrigimos.
data: 2026-12-15
app: orbita
serie: Bastidores
---
O estágio 3.1 do Órbita se chama "Reentrada controlada". Até ali, o jogador passou duas fases inteiras aprendendo a acelerar. Agora, pela primeira vez, ele precisa fazer o contrário: entrar em órbita e **frear**, para trazer o foguete de volta.

Quem travou nesse estágio fui eu mesmo, testando o jogo no meu celular. A frase que anotei foi: "não consigo frear". Este artigo conta como transformamos essa reclamação em números, o que os números mostraram e o que mudou no jogo.

## O que o estágio pede

Uma órbita tem um ponto mais alto, o **apogeu**, e um ponto mais baixo, o **perigeu**. Quando o foguete freia no apogeu, apontando o motor contra o movimento, a órbita encolhe do outro lado e o perigeu desce. O estágio pede que o perigeu termine dentro do **corredor de reentrada**: baixo o bastante para o foguete entrar na atmosfera, mas não tão baixo que a entrada fique íngreme demais.

Na primeira versão, esse corredor ia de **40 a 160 km** de altitude, ou seja, tinha 120 km de largura. Parece bastante. Não era.

## Quanto vale um toque no motor

Para entender o problema, precisávamos saber quanto o perigeu desce a cada toque no botão de acelerar. Duas coisas definem isso no jogo:

- **O motor empurra a 25 m/s².** A cada segundo de queima, a velocidade muda 25 m/s.
- **O tempo passa 120 vezes mais rápido.** Uma volta em órbita baixa leva 92 minutos, e ninguém espera isso num celular. A física do jogo roda 60 vezes por segundo, então cada um desses passos corresponde a 2 segundos de voo.

Juntando as duas coisas, o menor toque possível, um único quadro com o motor ligado, muda a velocidade em:

$$ Δ<var>v</var> = 25 m/s<sup>2</sup> × 2 s = 50 m/s

Δ*v* (lê-se "delta v") é a mudança de velocidade que o motor produz. E quanto o perigeu desce com 50 m/s a menos? Isso sai da **equação vis-viva**, que liga a velocidade do foguete ao tamanho da órbita:

$$ <var>v</var><sup>2</sup> = <var>GM</var> (2/<var>r</var> − 1/<var>a</var>)

*v* é a velocidade do foguete, *GM* é o produto da constante da gravitação pela massa da Terra (3,986 × 10¹⁴ m³/s²), *r* é a distância do foguete ao centro da Terra e *a* é o semieixo maior, a metade do comprimento da órbita. Freando no apogeu, *r* não muda, *v* diminui e, por isso, *a* diminui: a órbita encolhe do lado oposto.

Fizemos a conta para uma órbita circular a 540 km de altura, uma órbita típica de quem chega a esse estágio. Um toque mínimo leva o perigeu de 540 km para **361 km**. O segundo, para **188 km**. O terceiro, para **20 km**. São cerca de **170 km por toque**.

Aí está o problema: **cada toque andava mais que a largura do alvo.** Com 170 km por toque e um corredor de 120 km, o perigeu pulava de 188 km, acima do corredor, para 20 km, abaixo dele, sem nunca parar dentro.

![Gráfico: o perigeu desce a cada toque de freada; os toques normais vão de 361 para 188 e para 20 km, pulando o corredor antigo de 40 a 160 km; os toques do botão FINO descem de 35 em 35 km e caem várias vezes dentro do corredor](img/artigos/orbita-31-toques.svg "Os pontos vermelhos são toques normais, e os azuis, toques FINO. Partindo de 540 km, os toques normais saltam por cima do corredor antigo (tracejado amarelo). O corredor novo (verde) é mais largo que um toque, e com o FINO o perigeu cai dentro dele seis toques seguidos.")

## Quantas vezes isso acontecia

Um caso só não prova nada. Então repetimos a conta para todas as órbitas circulares de 300 a 800 km de altura, de 1 em 1 km: são 501 órbitas de partida. Em cada uma, freamos com toques mínimos, um de cada vez, até o perigeu passar do chão.

Resultado: em **158 das 501 órbitas (32%)**, nenhum toque caía dentro do corredor antigo. Ou seja, em quase um terço dos casos, nem um piloto perfeito, que acerta sempre o toque mais curto possível, conseguiria vencer o estágio. Só restava reiniciar e tentar de uma órbita diferente, sem saber por quê.

E um dedo de verdade não liga o motor por um único quadro de 1/60 de segundo. Na prática, a situação era ainda pior que nessa conta.

## O que mudou no jogo

A correção saiu na versão 1.0.1, publicada em 26 de novembro, e tem duas partes.

**1. O corredor ficou mais largo: 20 a 200 km.** Com 180 km de largura, ele passou a caber um toque inteiro. Repetimos a mesma conta com as 501 órbitas: agora **nenhuma** pula o corredor. Pela física real, um perigeu a 200 km também acaba levando o foguete de volta, mas devagar, ao longo de semanas, e não numa passagem só. Essa parte é uma simplificação de jogo, e o código diz isso com todas as letras.

**2. Nasceu o botão FINO.** Ligado, ele faz o motor trabalhar a **1/5 da força**, e também gastar 1/5 do combustível. Cada toque passa a mudar a velocidade em 10 m/s, e o perigeu desce uns **35 km** por toque, em vez de 170. O combustível total rende a mesma coisa: o FINO não dá vantagem, só dá precisão. Na nave de verdade, esse papel é dos **propulsores de controle de atitude e de correção** (RCS, na sigla em inglês): motores pequenos, feitos para ajustes finos, ao lado do motor principal.

![Tela da dica do estágio 3.1: o foguete em órbita depois de frear, com o perigeu marcado em 116 km e a mensagem "Perigeu: 116 km (corredor: 20-200 km)"](img/artigos/orbita-31-dica-fino.jpg "A dica do estágio, voada pelo próprio jogo: freia normal até perto do corredor e termina no FINO. O perigeu para em 116 km, no meio do alvo.")

Lado a lado, antes e depois:

| | Versão 1.0.0 | Versão 1.0.1 |
|---|---|---|
| Corredor de reentrada | 40 a 160 km | 20 a 200 km |
| Largura do corredor | 120 km | 180 km |
| Perigeu por toque normal | cerca de 170 km | cerca de 170 km |
| Perigeu por toque FINO | não existia | cerca de 35 km |
| Órbitas que pulam o corredor | 158 de 501 (32%) | nenhuma |

A dica do estágio também mudou. Agora ela ensina a estratégia que os números mostraram: "freie normal até perto do corredor e termine no FINO". É o mesmo jeito de estacionar um carro: primeiro andando, depois devagarinho.

## Um teste para isso nunca voltar

Corrigir uma vez não basta. O jogo tem uma bateria de testes automáticos que rodam sem abrir a tela, e ganhou um teste novo por causa desse estágio. Para cada estágio que pede uma faixa de precisão, o teste calcula, com a mesma equação vis-viva, quanto um toque move a órbita. Se algum alvo ficar mais estreito que um toque, o teste falha e acusa o estágio pelo nome.

Assim, se um dia alguém apertar um alvo sem fazer a conta, o próprio jogo avisa antes de a versão chegar à loja.

Pelo mesmo caminho apareceu um segundo defeito, também nesse estágio. O jogo fechava o resultado cedo demais, antes de o foguete chegar ao apogeu, que é o ponto onde a freada funciona. Agora, enquanto o foguete está em órbita e ainda tem combustível, o jogo espera.

## O que dá para aprender com isso

"Está difícil" é uma reclamação. "Cada toque anda 170 km e o alvo tem 120" é um problema que dá para resolver. A diferença entre as duas frases é uma conta.

E nem toda dificuldade é igual. Um estágio difícil porque exige planejamento ensina alguma coisa. Um estágio difícil porque o controle não tem precisão suficiente só frustra. O 3.1 continua pedindo para frear no lugar certo, na hora certa. Ele só deixou de depender da sorte.

O Órbita é grátis na Google Play. O estágio 3.1 está na fase 3, Espaço Profundo.

## Fontes

- As medições foram feitas por nós, com a física do Órbita: *GM* e raio reais da Terra, empuxo de 25 m/s², tempo 120 vezes acelerado e física a 60 passos por segundo.
- A equação vis-viva: Curtis, H. D. *Orbital Mechanics for Engineering Students*, capítulo 2 (Elsevier).
- *GM* da Terra: 3,986004418 × 10¹⁴ m³/s² (IERS Conventions, 2010).
- Os números do jogo (corredor, empuxo, botão FINO) estão no código do Órbita, versão 1.0.1, de 25 de novembro de 2026.
