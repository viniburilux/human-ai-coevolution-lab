# Releitura por itens, rodada 1: engenharia reversa dos dados

Rodada de 21/12/2026. Mudança de direção: começar pelas perguntas e
itens dos instrumentos, não pelas conclusões dos autores. Informação
não pertence à pergunta original. Primeiro gerar o espaço de perguntas
e mecanismos possíveis a partir dos itens e dados, depois executar as
perguntas geradas. Exploradora primeiro, verificadora depois. Três
leitores independentes, cada um com dois datasets, sem ver a leitura
um do outro antes da síntese. Divergência é dado.

Corpus: Shi 1.166, HAIID 35.670 interações, Liu 801, Song 519, Ada
Lovelace 4.012, Losada 404. Liu e Song só em agregado, licença não
confirmada na fonte. Dado bruto fora deste repositório. Contas com
script reproduzível guardado junto da leitura completa local. Separação
mantida em todo o processo: dado observado, nova classificação,
resultado calculado, interpretação.

> Correção de 21/12/2026, rodada verificadora
> (`releitura-itens-verificadora.md`): as contas reproduziram exatas,
> quatro frases de interpretação foram corrigidas abaixo, marcadas com
> [correção verificadora], sem apagar o registro original. Ada:
> benefício +14,4 entre quem opina, preocupação empatada, privacidade
> nomeada 59,8%. HAIID: persistência é traço, sem prova sobre feedback.
> Losada: zero contra positivo pequeno, não sinais opostos. Song:
> adição de rede é hipótese, não resultado.

## O que os leitores acharam de mais forte

### Shi e HAIID, leitor A

Shi: desempenho varia 8,9 a 10,5 pontos entre as 3 partes da prova,
mas a confiança por parte varia só 1,5 a 1,8. Dentro da pessoa, o
offloading da parte não acompanha o desempenho daquela parte
(r = -0,016), embora entre pessoas acompanhe. Calibração e delegação
parecem nível global da pessoa, cegos à dificuldade por tarefa, não
ajuste local. E 10,5% parecem calibrados no viés assinado mas têm
erro absoluto alto: cancelamento ruidoso.

HAIID: além de adotou ou não adotou, o rótulo IA desloca massa do
"não move" para o "cruza" e aumenta a distância percorrida. A
persistência da pessoa é forte como traço: quem adotou na
discordância anterior adota 61,4% na próxima, contra 27,5% de quem
não adotou, enquanto conselho anterior certo contra errado move só
43,3% contra 41,3%. [correção verificadora: sem evidência de gabarito
visível entre tentativas, isso não mede persistência contra feedback] Confiança declarada prevê adoção (r = 0,49),
acurácia percebida não acompanha a experimentada (r = 0,05).

### Liu e Song, leitor B

Liu: o autorrótulo "estou viciado, dependo" correlaciona 0,795 com
delegação de tarefa, mas só cerca de 0,31 com compulsão e
abstinência. Controlando delegação, autorrótulo contra compulsão cai
para parcial 0,027. "Dependência" ali mede frequência de uso
autorreconhecida, não sintoma. A correção anterior segue valendo:
dependência e julgamento r = 0,116 caem para 0,006 com controles.

Song: IA como fonte de conforto em crise, 35,6%, coexiste com suporte
humano maior, não menor, e mesmo número de fontes humanas citadas.
[correção verificadora: adição de rede é hipótese, não resultado, o
subgrupo só-conforto cita menos fontes humanas] Desabafo contra solidão
sem itens de IA, r = 0,037.

### Ada Lovelace e Losada, leitor C

Familiaridade converte "não sei" em opinião dos dois lados, com
inclinação pró-benefício. [correção verificadora: +25,8 e +4,7 mantêm
"não sei" no denominador; entre quem opina, benefício +14,4 e
preocupação -0,3] Julgamento e responsabilidade pesam, circunstâncias
individuais 58,1% e profissionais dependerem demais 51,5%, e
privacidade nomeada é 59,8% [correção verificadora: 33,0% era coleta
de dados média em 16 domínios]. Leis/proibição, 61,7%, acima do apelo
a humano, 58,6%, que supera explicação, 53,9%.

Losada: "dependência" se parte em facetas [correção verificadora:
zero contra positivo pequeno, não sinais opostos].
Automaticidade é nula com criatividade, autoeficácia e resolução de
problemas e só liga com uso. Intimidade liga positivo com identidade
criativa. Somar tudo numa escala só esconde a diferença entre facetas.

## Convergências entre leitores independentes

1. Escala original mistura mecanismos diferentes. Dependência no Liu
   é frequência autorreconhecida, no Losada são facetas distintas, no
   Song conforto pode ser adição de rede, hipótese em aberto. O nome da escala não é o mecanismo.
2. Declarado e medido se separam. Confiança declarada prevê adoção no
   HAIID sem acompanhar acurácia experimentada. Benefício declarado
   sobe com familiaridade no Ada sem preocupação cair. Autorrótulo de
   dependência não acompanha sintoma no Liu.
3. O nível é da pessoa e da posição, não da tarefa. Calibração plana
   entre partes no Shi, persistência individual no HAIID, suporte
   humano como contexto no Song, quem desenvolve a tecnologia pesando
   na preocupação no Ada.
4. Responsabilidade e julgamento são o centro escondido. Apelo a
   humano e quem responde pelo erro no Ada, delegação de decisão no
   Liu, adoção de conselho errado no HAIID.

## Divergência mais interessante

Os leitores divergem sobre onde mora a dependência. Para o leitor B,
o autorrótulo é quase só frequência de uso. Para o leitor C, há uma
faceta de intimidade com sinal positivo próprio, que não é frequência
nem sintoma. Para o leitor A, o comportamento de adoção persiste como
traço da pessoa mesmo sem sintoma declarado. Três leituras do mesmo
nome apontando três objetos diferentes: frequência, vínculo e traço
comportamental. A divergência é o achado.

## Perguntas geradas que ficam para a próxima rodada

- Capacidade e verificação declaradas predizem acerto real? No Liu
  falta o gabarito das notícias, único teste de desempenho contra
  toda a autoavaliação. Obter a chave oficial desbloqueia.
- Taxonomia de movimento no HAIID em vez de binário adotou ou não.
- Perfis latentes, rede de itens e funcionamento diferencial de item
  no Ada e no Losada.
- Transferência e autonomia sem a ferramenta seguem sem medida no
  corpus inteiro. Ausência documentada, não opinião.

## Limites

Nenhuma afirmação causal nova de base transversal. Nova classificação
é candidata até testar se se sustenta. Lacunas de redação registradas
sem inventar: Shi sem codebook local, HAIID sem fonte real do
conselho nem pós-teste, Liu sem gabarito, Song sem rótulos de
resposta. As quatro dimensões, performance assistida, aprendizagem,
transferência e autonomia, entram como uma leitura possível no fim,
não como grade inicial.
