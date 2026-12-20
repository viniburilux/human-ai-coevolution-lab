# Mapa integrado do conhecimento humano e IA, versão 1

Rodada de integração em 20/12/2026, sobre as fontes já reunidas pelo
observatório: Shi, Liu, Ada Lovelace, HAIID, Song, Losada e derivados do
PISA. Nenhuma rodada nova de correlações foi aberta. O trabalho aqui é
organizar o que já existe disperso, conectar peças com nomes diferentes,
tentar resolver contradições com o material em mãos e decidir o que já dá
para construir no lab.

Regra de parada desta rodada: a integração para quando o mapa muda uma
decisão prática do lab ou revela uma conexão acionável. Não caçamos
causalidade eternamente. Mostrar, não só provar. Adiantar o lado.

Categorias usadas em cada afirmação relevante:

- [evidência direta] observado ou calculado numa fonte, com script ou
  derivado identificado nas leituras anteriores.
- [síntese] padrão que aparece em mais de uma fonte independente.
- [interpretação] organização nossa das evidências, defensável e revisável.
- [hipótese] possibilidade ainda não testada.
- [desconhecido] o material reunido não responde.

## 1. O que cada estudo realmente observou

| Fonte | O que observou | Mecanismo em jogo | Condição que importa | O que acrescenta ao mapa |
|---|---|---|---|---|
| Shi 2026, 1.166 universitários, 6 ondas | [evidência direta] Quem delega mais que os colegas acerta menos sem IA e se superestima mais, r = -0,144 e viés r = 0,189 entre pessoas. Dentro da pessoa, mudar o offloading não previu mudar a acurácia, r = 0,020. | Delegação e calibração ao longo do tempo, com desempenho medido sem IA. | Comparação entre pessoas separa, mudança dentro da pessoa não, nesta conta simples. Atrito de 1.166 para 702. | É a única fonte com tempo e prova sem IA. Mostra que volume de delegação não separa destinos, calibração separa: viés de -3,6 contra +21,6 pontos entre quem delega muito e acerta muito ou pouco. |
| Liu 2026, 801 mestrandos | [evidência direta] Uso e dependência r = 0,436. Dependência e julgamento independente r = 0,116 na conta simples, caindo para 0,006 controlando uso e letramento. | Engajamento, letramento e verificação declarada. | Transversal, autorrelato, uma universidade. Licença não declarada na fonte, só agregado. Proveniência do discernimento de notícias sob suspeita, r = 0,682 com letramento autorrelatado. | Mostra o pacote engajamento: quem está dentro do uso declara mais de tudo, inclusive mais crítica. E mostra que, no mesmo nível de dependência, quem julga mais é quem tem mais letramento e verificação declarada. |
| Losada 2026, 404 universitários | [evidência direta] Dependência e frequência r = 0,548. Dependência quase não anda com criatividade, autoeficácia ou resolução de problemas, r entre 0,016 e 0,074. Por item, imersão conversacional anda com criatividade, r = 0,133, e dificuldade de parar não, r = -0,026. | Tipos de vínculo misturados numa escala só. | Dependência no piso, média 1,991 de 5. Cauda extrema quase vazia. | O nulo sobrevive ao piso. E o item a item sugere que a média da escala cancela sinais diferentes. |
| Song 2026, 519 universitários | [evidência direta] Uso anda com autoeficácia r = 0,337 e suporte social r = 0,311. Solidão não cai quando saem os itens que contam a IA como companhia, r = -0,009. Uso alto com suporte baixo é o grupo mais solitário. | Vínculo, suporte humano prévio e autoeficácia percebida. | Transversal, autorrelato, licença não declarada na fonte. | A IA aparece somada a uma rede humana que já existe, não no lugar dela, nesta foto. Sem rede, uso alto não vem com bem-estar maior. |
| HAIID 2022, 35.670 interações, 1.125 participantes | [evidência direta] Em discordância, conselho percebido como IA é adotado mais que conselho humano, diferença de 7,6 pontos por participante, inclusive quando o conselho está errado. Sem a tarefa art, a diferença cai para 3,3 pontos e perde significância. | Deferência ao rótulo, confiança e resistência em comportamento, não em declaração. | Efeito depende da tarefa. Sarcasm exclui, dermatology com 37 participantes é imprecisão. Exposição sem feedback quase não ensina a resistir na sessão. | É a fonte comportamental do mapa. Resistência anda com calibração inicial. Seguir conselho errado é o primo experimental da confiança que não avisa no Shi. |
| PISA 2025, derivados, 156.321 estudantes de 15 anos | [evidência direta] Finalidade separa sinais: aprender e pesquisar andam com mais transferência e menos desengajamento nos modelos primários, resumir e redigir andam no sentido contrário. Com conhecimento prévio na especificação estendida, os coeficientes atenuam de 84% a 99% e perdem significância. | Finalidade de uso como marcador de quem a pessoa já é e de como trabalha. | Só derivados acessíveis, microdados atrás de formulário OECD não preenchido. Associação com controles, não causalidade. | Perguntar para que a pessoa usa separa o que o usa ou não usa esconde. Finalidade é marcador forte e causa fraca até prova em contrário. |
| Ada Lovelace 2023, 4.010 adultos, campo em 2022 | [evidência direta] Experiência pessoal anda com ver mais benefício sem apagar a preocupação. Para quem é alvo do sistema, experiência anda com mais preocupação: anúncio político segmentado 73,0% contra 59,1%, reconhecimento facial em policiamento 44,0% contra 33,3%. | Posição diante do sistema: operadora, beneficiária ou alvo. | Atitude antes da rotina generativa. Não mede capacidade nem aprendizagem. | A mesma pessoa pode coevoluir numa posição e resistir noutra. Posição por tarefa entra no mapa como dimensão, não como detalhe. |

## 2. Conexões entre estudos, além dos nomes dos construtos

### Conexão 1: calibração é o moderador que atravessa método e tarefa

[síntese] No Shi, entre quem delega muito, calibração e desempenho prévio
separam quem mantém acurácia de quem se superestima em 21,6 pontos, com
dias de uso quase iguais. No HAIID, quem nunca adota conselho errado tem
confiança inicial e acurácia inicial maiores que quem segue na metade ou
mais. No Liu, no mesmo nível de dependência, julgamento alto vem com mais
letramento e verificação declarada.

[interpretação] Três instrumentos, três populações e três métodos apontam
para a mesma peça: não é o volume de uso que separa destino, é a relação
entre confiança, acerto e verificação. Delegar sem saber avaliar é um
perfil. Delegar sabendo avaliar, ou organizando quem avalia, é outro.

[hipótese] Calibração medida antes, por tarefa, prevê quem ganha e quem
perde ao delegar melhor que frequência de uso.

### Conexão 2: engajamento infla declaração, não infla desempenho

[síntese] Autorrelato de capacidade acha positivo ou nulo em Liu, Song e
Losada. Prova sem IA acha negativo entre pessoas no Shi. Comportamento acha
adoção inclusive do conselho errado no HAIID. Uso anda com dependência
declarada nas bases independentes, r = 0,436 no Liu e r = 0,548 no Losada,
mas dependência declarada não anda contra julgamento, autoeficácia nem
criatividade declarados.

[interpretação] Boa parte do que as escalas chamam de dependência pode ser
engajamento com a ferramenta somado a tipos de vínculo diferentes. Quem usa
mais declara mais dependência, mais autoeficácia, mais julgamento e mais
verificação. A declaração sobe em bloco. O desempenho medido e o
comportamento em discordância contam outra história, mais seletiva.

[hipótese] Sem uma medida que não seja só declaração, qualquer instrumento
de coevolução corre o risco de medir a história que a pessoa conta sobre
si, não a capacidade que mudou.

### Conexão 3: finalidade, posição e rede humana são condições, não ruído

[síntese] No PISA, aprender e pesquisar separam sinal de resumir e redigir.
No Ada, operar o sistema e ser alvo dele invertem o efeito da experiência.
No Song, suporte humano prévio separa uso alto com bem-estar de uso alto
com solidão. No HAIID, a tarefa decide se o rótulo IA move a decisão.

[interpretação] O fenômeno não tem um sinal único esperando ser descoberto.
Ele muda de sinal conforme finalidade, posição, rede e tarefa. Isso explica
por que estudos bem feitos divergem sem nenhum estar simplesmente errado:
cada um fotografou uma configuração diferente e chamou a foto pelo nome do
todo.

[hipótese] A pergunta produtiva não é se IA desenvolve ou atrofia
capacidade. É qual configuração evoluiu, em qual tarefa, com qual
finalidade, em qual posição e com qual custo quando a IA sai de cena.

### Conexão 4: verificação tem uma forma que nenhum instrumento mediu

[evidência direta] O Liu mede verificação crítica declarada. O HAIID mede
resistência a conselho em comportamento. O Shi mede calibração em prova sem
IA. Nenhuma base reunida mede verificação mediada por outra IA.

[interpretação] Existe uma estratégia real de coordenação em que a pessoa
não domina tecnicamente o assunto, delega a execução e usa múltiplas IAs
analisando umas às outras para avaliar o resultado. A unidade de análise
deixa de ser a pessoa usando uma IA e passa a ser a pessoa coordenando uma
estrutura de inteligências, ferramentas e fontes. É capacidade de
coordenação: reconhecer a necessidade, distribuir, comparar resultados
independentes, identificar inconsistência, integrar e decidir.

[hipótese] Verificação mediada por outra IA é uma dimensão própria, distinta
de verificação pessoal e de deferência cega, e pode produzir resultado
confiável sem domínio técnico individual de cada componente. Também pode
falhar de um jeito próprio, quando os modelos compartilham erro, fonte ou
pressuposto. Nenhum instrumento do mapa distingue esses dois casos.

[desconhecido] Com que frequência pessoas usam outra IA para checar a
primeira, em que tarefas, e com que efeito sobre acerto e calibração.

## 3. Contradições: resolvidas, parcialmente resolvidas e abertas

### Resolvida com o material existente: Liu positivo contra Losada nulo

[interpretação] Não é preciso escolher um estudo como certo. No Liu, a
relação entre dependência e julgamento desaparece controlando uso e
letramento, r de 0,116 para 0,006. No Losada, letramento e verificação não
estão na base, a escala tem 6 itens no piso contra 20 itens no meio da
escala no Liu, e o desfecho é criatividade como identidade contra julgamento
carregado de letramento. População, instrumento e terceira variável
disponível explicam a divergência sem hipótese nova.

### Resolvida com o material existente: finalidade com sinais opostos no PISA

[interpretação] Nos derivados, uma finalidade por vez encolhe os
coeficientes e conhecimento prévio atenua de 84% a 99%. O contraste é em
grande parte entre finalidades que coexistem na mesma pessoa e seleção por
quem já sabia mais. Finalidade continua valendo como marcador. Como alavanca
causal, a carga da prova mudou de lado. Não falta outra correlação aqui,
falta desenho que separe marcador de causa, e isso é decisão de construção
do lab, não de reanálise.

### Parcialmente resolvida: autorrelato positivo contra desempenho negativo

[interpretação] O método separa os sinais de forma consistente nas bases
reunidas, e a explicação de engajamento inflando declaração é compatível
com Liu, Song, Losada, Shi e HAIID ao mesmo tempo. O que não resolve: se, na
mesma pessoa e na mesma tarefa, autoeficácia sobe enquanto calibração cai.
Nenhuma base mede os dois juntos ao longo do tempo. Falta distribuição
conjunta, não falta interpretação.

### Parcialmente resolvida: efeito do rótulo IA no HAIID

[evidência direta] O efeito sobrevive por participante e cai sem a tarefa
art. [interpretação] Deferência ao rótulo existe em algumas configurações
de tarefa e não é lei geral. [desconhecido] Se especialistas resistem mais,
porque dermatology tem só 37 participantes. Isso é imprecisão registrada,
não contradição.

### Aberta: delegar derruba desempenho ou quem já ia pior delega mais

[evidência direta] No Shi, a associação entre pessoas sobrevive a controles
de GPA e letramento, r parcial de -0,105, e a mudança dentro da pessoa é
nula, r = 0,020, com defasado simétrico. [interpretação] A frase defensável
hoje é seleção mais associação residual. [desconhecido] O que acontece com
desempenho e confiança quando o suporte é retirado depois de uso prolongado.
Nenhuma base reunida mede retirada. Caçar essa causalidade com mais uma
rodada de controles nas mesmas bases não muda decisão prática nenhuma do
lab. O que muda é desenhar a medida de retirada no nosso instrumento.

### Aberta: proveniência e licenças

[desconhecido] Licenças de Liu e Song continuam não declaradas na API do
figshare, e o discernimento de notícias do Liu correlaciona limpo demais
com letramento autorrelatado. [interpretação] Isso limita reuso e pede
auditoria antes de usar o Liu como validação comportamental. Não bloqueia o
mapa, porque aqui só entra agregado com atribuição e a contradição central
do Liu já foi resolvida sem depender do discernimento.

## 4. Mecanismos integradores candidatos

Sem forçar teoria unificada. Quatro peças organizam quase tudo que as fontes
mostram, e cada peça tem evidência, limite e ponto de construção.

### Peça 1: delegação com ou sem avaliação organizada

[interpretação] Delegação instrumental, passar a tarefa porque a IA executa
melhor ou mais rápido, aparece no offloading do Shi e no uso acadêmico do
Liu. O destino muda conforme a avaliação que acompanha a delegação:
calibração pessoal no Shi, verificação declarada no Liu, resistência
comportamental no HAIID e, fora dos instrumentos, verificação mediada por
outra IA. [hipótese] Delegação produtiva e dependência prejudicial se
separam menos pelo volume e mais pela arquitetura de avaliação em volta.

### Peça 2: vínculo não é uma coisa só

[síntese] Imersão conversacional, compulsão, abstinência, conflito e uso
instrumental aparecem misturados nas escalas de Liu e Losada, com sinais
diferentes por item. No Song, vínculo com chatbot anda com suporte humano
existente e não reduz solidão de fundo. [interpretação] Tratar vínculo como
escore único cancela sinal e fabrica nulo ou positivo conforme a mistura de
itens. Separar família de item é pré-condição para falar de dependência sem
se enganar.

### Peça 3: letramento tem duas faces

[evidência direta] No Shi, letramento anda com offloading, r = 0,265, e não
anda com acurácia, r = -0,006. No Liu, letramento autorrelatado anda com
julgamento, r = 0,355, e com dependência, r = 0,279. [interpretação] O
mesmo nome cobre fluência de operação e crítica epistêmica. Fluência sem
crítica aumenta delegação. Crítica com verificação muda o destino da
delegação. [hipótese] Separar operar, avaliar limite e verificar fonte, ou
mandar outra IA verificar, separa as faces.

### Peça 4: contexto decide o sinal

[síntese] Finalidade no PISA, posição no Ada, rede humana no Song e tarefa
no HAIID mudam direção ou tamanho do efeito. [interpretação] Confiança e
deferência não são traços estáveis da pessoa diante de IA em geral. São
respostas a uma configuração: para que, em que posição, com quem por perto,
em qual tarefa e com qual custo de errar.

## 5. Mapa navegável em texto

Conceitos e onde moram:

- Delegação instrumental: Shi offloading, Liu uso acadêmico. [evidência direta]
- Calibração: Shi viés confiança menos acurácia, HAIID confiança inicial e
  resistência. [evidência direta]
- Deferência ao rótulo: HAIID adoção em discordância. [evidência direta]
- Verificação pessoal declarada: Liu verificação crítica. [evidência direta]
- Verificação mediada por outra IA: nenhuma base. [desconhecido] no dado,
  [hipótese] como dimensão do lab.
- Letramento operacional e crítico: Shi e Liu com mesmo nome e conteúdos
  diferentes. [síntese]
- Finalidade de uso: PISA aprender, pesquisar, resumir, redigir. [evidência direta]
- Vínculo afetivo, compulsão, abstinência, conflito, imersão: itens de Liu,
  Losada e Song misturados em escalas. [síntese]
- Suporte humano e solidão: Song. [evidência direta]
- Posição operadora, beneficiária ou alvo: Ada. [evidência direta]
- Autoeficácia percebida: Song e Losada, sobe com uso, não com dependência.
  [síntese]
- Desempenho sem IA e transferência: Shi prova sem IA, PISA transferência
  nos derivados. [evidência direta]

Relações que o mapa sustenta hoje:

1. [síntese] Volume de uso anda com dependência declarada em bases
   independentes. Volume sozinho não separa aprendizagem de dependência.
2. [síntese] Calibração, verificação e letramento crítico separam destinos
   dentro do mesmo volume de delegação.
3. [síntese] Declaração de capacidade sobe com engajamento. Desempenho e
   comportamento não sobem junto necessariamente.
4. [síntese] Finalidade, posição, rede e tarefa mudam o sinal. Configuração
   importa mais que média geral.
5. [interpretação] A unidade que evolui pode ser a pessoa coordenando uma
   estrutura de inteligências, não só a pessoa usando uma ferramenta.

Convergências: uso com dependência declarada, calibração como moderador,
método separando sinais, vínculo misturado nas escalas.

Contradições explicadas: Liu contra Losada, finalidade do PISA como
marcador, parte do autorrelato contra desempenho.

Contradições abertas: causalidade da delegação sobre desempenho, retirada
de suporte, distribuição conjunta de autoeficácia e calibração na mesma
pessoa, proveniência do Liu.

Lacunas de instrumento, o dado existe mas a régua não deixa ver: finalidade
fina fora do PISA, itens de offloading do Shi sem rótulo, fonte real contra
percebida ausente no HAIID, escalas de dependência misturando vínculos,
licenças não declaradas, microdados do PISA atrás de formulário.

Lacunas reais, ninguém mediu: a mesma pessoa na mesma tarefa ao longo do
tempo com finalidade, delegação, verificação observada, desempenho com e
sem IA, transferência, confiança e calibração juntos. Verificação mediada
por outra IA. Retirada do suporte depois de uso prolongado. Modelo usado e
qualidade da resposta recebida. Episódio concreto com desfecho. A IA
reconstruindo a trajetória e a pessoa reagindo. Brasil adulto com
instrumento comparável.

## 6. Quanto já compreendemos e o que incorporar ao lab

[interpretação] Com o conhecimento existente e disperso, já compreendemos a
arquitetura do fenômeno melhor do que qualquer estudo sozinho mostra:
delegação, avaliação, vínculo, letramento, finalidade, posição e rede se
combinam em configurações, e é a configuração que evolui. O que não
compreendemos é a trajetória conjunta dentro da mesma pessoa, porque
nenhuma fonte mediu as peças juntas ao longo do tempo. A verdade parcial já
existe espalhada. O trabalho é organizar e construir a medida que falta, não
produzir mais uma correlação isolada.

Incorporar ao lab e ao Prompt Espelho, decisão prática desta rodada:

1. Finalidade por tarefa: aprender, pesquisar, resumir, redigir, executar,
   desabafar, decidir. Como marcador de configuração, não como causa.
2. Verificação mediada por IA: você já mandou outra IA conferir o que uma
   IA produziu? Em que tarefa? O que mudou depois da conferência? Quando as
   IAs discordaram, quem desempatou e como?
3. Calibração por tarefa: em que tarefa tua confiança subiu sem teu acerto
   subir, e em que tarefa você acerta sem a IA depois de ter aprendido com
   ela.
4. Tipo de vínculo separado: imersão, abstinência, conflito, instrumental,
   companhia. Sem escore único de dependência.
5. Suporte humano disponível e posição diante do sistema por tarefa:
   operadora, beneficiária ou alvo.
6. Episódio de discordância com desfecho: quando você discordou da IA e
   estava certo, quando discordou e estava errado, e o que acontece quando
   a IA some por uma semana.
7. Uma medida comportamental curta no lab, tarefa de discordância com
   gabarito próprio e feedback, para não depender só de declaração.

[hipótese] Com essas dimensões, o piloto mede a configuração que nenhuma
base mediu junta, e a camada larga vira contexto de comparação em vez de
concorrente da coleta própria.

## 7. Função do ASIE reavaliada e próxima ação

[interpretação] O ASIE não deve escolher só a próxima correlação. A função
dele neste observatório passa a ser escolher a próxima ação pelo valor que
ela acrescenta ao conhecimento e à capacidade de execução: onde já dá para
construir, onde falta integração, onde contradição resolve com material
existente e onde investigação adicional realmente acrescenta informação.
Regra de parada registrada: investigação para quando a distinção muda uma
decisão prática. Adversário sem orçamento vira máquina de ressalva.

Próxima ação recomendada: construir a versão do instrumento do lab com as
sete dimensões acima e rodar, em paralelo e só no mínimo necessário para
decidir, a taxonomia de famílias de itens da INV-1 em Liu, Losada e Shi,
para fechar quais perguntas de vínculo entram separadas no questionário.
Para quando a taxonomia decidir as perguntas. Não expandir para nova rodada
de correlações sem uma decisão prática esperando por ela.

Estado atualizado de forma aditiva em [estado-asie.json](estado-asie.json),
preservando a rodada anterior, com fronteira reavaliada por valor ao
conhecimento e à execução.
