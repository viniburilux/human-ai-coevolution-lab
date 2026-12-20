# Descobertas, rodada 1

Rodada em 20/12/2026 sobre as bases já baixadas, com agentes em papéis
distintos: proponente de relações novas, crítico refutador com testes,
compatibilidade entre bases e integração. Processo registrado em
[processo-agentes.md](processo-agentes.md). Matriz de cruzamentos em
[compatibilidade.md](compatibilidade.md). Scripts reproduzíveis:
[scripts/descobertas1_proponente.py](scripts/descobertas1_proponente.py) e
[scripts/descobertas1_critico.py](scripts/descobertas1_critico.py), com
resultados agregados em JSON ao lado deste arquivo. Para rodar, aponte
OBS_DADOS para a pasta local com as bases baixadas, fora do repo público.

Esta é a primeira vez que o observatório roda como ciclo ASIE, a máquina de
investigação que o Vini já tinha: estado legível por máquina, perguntas
abertas, hipóteses com tipo epistêmico, contradições, desconhecidos e
fronteira de próximas investigações pontuada. O estado está em
[estado-asie.json](estado-asie.json). Conexão fina de propósito: o modelo
conceitual de estado entra aqui, a máquina operacional continua onde estava.

Rótulos usados em tudo: [calculado] é número que saiu de script desta
rodada, [interpretação] é leitura nossa do número, [hipótese] é possibilidade
a testar, [especulação] é ideia sem teste ainda. Nenhuma base foi empilhada
com outra como população única.

## O que descobrimos com os dados que já existem

### 1. A manchete do Liu caiu na crítica, e isso é descoberta

[calculado] Dependência e julgamento independente no Liu: r = 0,116 na
conta simples. Controlando letramento em IA, r = 0,019. Controlando uso
acadêmico, r = 0,036. Controlando os dois, r = 0,006, n=801. Controle de
aquiescência por blocos alheios só reduz para 0,098.
[interpretação] Não é dizer sim para tudo. É o pacote uso mais letramento
declarando mais de tudo. Dependência e julgamento sobem juntos porque os
dois sobem com engajamento.
[calculado] No quadrante dependência alta, quem tem julgamento alto (n=141)
e quem tem julgamento baixo (n=92) dependem igual, 4,13 contra 4,14 de 6,
inclusive em conflito e abstinência. O que separa é letramento, 4,20 contra
3,80 de 5, e verificação declarada, 3,75 contra 3,42.
[hipótese] Letramento e verificação como moderadores: dependência com
verificação vira uso intenso auditável, sem verificação vira delegação cega.

Alerta de proveniência: [calculado] o discernimento de notícias da base Liu,
com chave presumida pelo conteúdo dos itens, correlaciona r = 0,682 com
letramento autorrelatado, força rara demais. [interpretação] Antes de usar
isso como validação comportamental, auditar a geração da base. Para o lab,
a lição é tarefa de discernimento com gabarito próprio e documentado.

### 2. No Shi, calibração separa destinos que o volume de uso não separa

[calculado] Offloading alto com acurácia alta (n=114): viés de calibração
de -3,6 pontos, GPA z = 0,49, dias de IA 4,10 por semana. Offloading alto
com acurácia baixa (n=145): viés de +21,6 pontos, GPA z = -0,60, dias 4,31.
Delegam e usam quase igual. O que muda é desempenho prévio e calibração.
[calculado] Entre pessoas, offloading e acurácia sem IA r = -0,144, caindo
para -0,105 controlando GPA e letramento, e para -0,088 numa onda só.
Dentro da pessoa, mudança de offloading não previu mudança de acurácia,
r = 0,020, e o defasado é simétrico nos dois sentidos, beta perto de -0,07
para cada lado. Atrito seletivo existe, quem ficou até a onda 6 tinha
acurácia inicial 57,7% contra 52,8% de quem saiu, mas entre completistas a
associação entre pessoas é até mais forte, r = -0,167.
[interpretação] A frase defensável é seleção mais associação residual, não
delegar derruba o desempenho. E confiança não avisa continua de pé: com o
mesmo acerto, quem delega mais confia mais, r parcial = 0,124.
[hipótese] Calibração como variável de triagem do lab, antes de volume.

### 3. HAIID sobrevive por participante, mas não é lei geral

[calculado] Adoção em discordância por participante: IA 0,456 contra humano
0,381, diferença de 7,6 pontos, intervalo de 4,0 a 11,1. Conselho errado:
diferença de 8,6 pontos. Sem a tarefa art, a diferença cai para 3,3 pontos
e perde significância. Sarcasm exclui o efeito geral. Dermatology, com 37
participantes, é imprecisão, não prova de efeito de especialista.
[calculado] Quem nunca adota conselho errado (n=234 de 679 com pelo menos
3 discordâncias erradas) tem confiança inicial 0,684 e acurácia inicial
71,5%, contra 0,549 e 65,3% de quem segue na metade ou mais. Ao longo da
sessão, adoção errada quase não cai, de 36,6% para 33,1% na fonte IA.
[interpretação] Exposição sem feedback não cria anticorpo em uma sessão.
Resistência anda com calibração inicial e postura diante do conselho.
[hipótese] Feedback imediato de acerto como intervenção testável no lab.

### 4. Song: o sinal positivo mora em quem já tem rede humana

[calculado] Uso alto com suporte baixo (n=67): solidão sem itens de IA 2,52
de 4, bem-estar 3,65. Uso alto com suporte alto (n=126): solidão 2,10,
bem-estar 4,36. Uso baixo com suporte baixo (n=104): solidão 2,22,
bem-estar 3,57. Sem rede, uso alto não vem com bem-estar maior e vem com
solidão maior. Controlando suporte, uso e solidão sem itens de IA vira
r = +0,075.
[calculado] Uso e autoeficácia r = 0,337 sobrevivem a controles de suporte
e bem-estar, r parcial = 0,218. Direção causal continua indecidível.
[hipótese] Suporte humano como moderador obrigatório, e a pergunta do lab:
a IA entra como ponte para gente ou como substituto quando a rede falha?

### 5. Losada: o nulo sobrevive, e a escala mistura imersão com compulsão

[calculado] Dependência no piso, média 1,991 de 5, 62,4% até 2. Mesmo assim
Spearman, recortes e desatenuação mantêm criatividade e autoeficácia perto
de zero. O piso não esconde correlação linear visível. A cauda extrema,
quase vazia, continua não testada.
[calculado] Por item, imersão conversacional correlaciona com criatividade
r = 0,133, dificuldade de parar r = -0,026, desconforto sem ChatGPT
r = 0,008.
[interpretação] A escala mistura tipos de vínculo com sinais diferentes, e
a média cancela. Vale para Liu também.
[hipótese] Separar imersão, abstinência, conflito e uso instrumental em
todas as bases antes de falar de dependência como coisa única.

### 6. PISA: finalidade é marcador forte, causa fraca até prova em contrário

[calculado] Nos derivados, uma finalidade por vez encolhe os coeficientes de
transferência de 32% a 70%. Adicionando conhecimento prévio na especificação
estendida do próprio pacote, aprender cai de +1,258 para +0,207 pontos,
pesquisar de +0,421 para -0,191, resumir e redigir vão a quase zero, nenhum
significativo. Atenuação de 84% a 99%.
[interpretação] Boa parte do sinal oposto é contraste entre finalidades que
coexistem e seleção por conhecimento prévio. Conhecimento prévio pode ser
mau controle se uso passado já o moldou, e o pacote trata essa especificação
como robustez. A carga da prova muda de lado mesmo assim.
[hipótese] Perguntar finalidade continua valendo no instrumento, como
marcador de quem a pessoa já é e de como ela trabalha, não como alavanca
causal demonstrada.

### 7. Ada: experiência amacia para quem opera, preocupa para quem é alvo

[calculado] Com experiência pessoal contra sem: anúncio político
segmentado, preocupação 73,0% contra 59,1%. Reconhecimento facial em
policiamento, benefício 87,4% contra 93,5% e preocupação 44,0% contra
33,3%. Desbloquear aparelho com o rosto segue o padrão inverso, benefício
89,2% contra 66,0%.
[interpretação] Posição diante do sistema importa: operadora, beneficiária
ou alvo. A mesma pessoa pode coevoluir numa posição e resistir noutra.
[hipótese] Medir posição por tarefa no instrumento do lab.

## Divergências como descoberta

[interpretação] A divergência maior é de método. Autorrelato de capacidade
acha positivo ou zero em Liu, Song e Losada. Prova sem IA acha negativo
entre pessoas no Shi. Comportamento acha adoção inclusive do conselho
errado no HAIID. Engajamento infla autopercepção e não infla desempenho.
[hipótese] Sem uma medida que não seja só declaração, o Prompt Espelho
corre o risco de medir a história que a pessoa conta, não a capacidade.

[interpretação] Liu positivo contra Losada nulo se explica sem escolher um
certo: terceira variável disponível num, ausente no outro, instrumento de
20 itens no meio da escala contra 6 itens no piso, julgamento carregado de
letramento contra criatividade como identidade, populações diferentes.

## Lacunas reais contra lacunas de instrumento

Lacunas de instrumento, o dado existe mas a régua não deixa ver: finalidade
fina fora do PISA, itens de offloading do Shi sem rótulo no arquivo, fonte
real contra percebida ausente no HAIID, escalas de dependência misturando
vínculos, licença não declarada em Liu e Song limitando reuso, microdados
PISA atrás de formulário OECD, discernimento do Liu sem gabarito no codebook.

Lacunas reais, ninguém mediu: a mesma pessoa na mesma tarefa ao longo do
tempo com finalidade, delegação, verificação observada, desempenho com e
sem IA, transferência, confiança e calibração juntos. Retirada do suporte
depois de uso prolongado. Modelo usado e qualidade da resposta recebida.
Episódio concreto com desfecho. A IA reconstruindo a trajetória e a pessoa
reagindo. Brasil adulto com instrumento comparável.

## O que incorporar ao lab

1. Calibração sem IA como medida de entrada, por tarefa. Quem sabe quando
   acerta é outro perfil de quem só delega muito.
2. Finalidade por tarefa no questionário e na jornada: aprender, pesquisar,
   resumir, redigir, executar, desabafar. Como marcador, não como causa.
3. Tipo de vínculo separado: imersão, abstinência, conflito, instrumental.
4. Suporte humano disponível e posição diante do sistema: operadora,
   beneficiária ou alvo.
5. Uma tarefa curta de discernimento ou discordância com gabarito próprio,
   para o lab ter comportamento além de declaração. Experimento de feedback
   imediato depois de seguir ou resistir a conselho.
6. Perguntas novas para o Prompt Espelho: em que tarefa a IA te fez acertar
   sem ela depois, em que tarefa tua confiança subiu sem teu acerto subir,
   quando você discordou da IA e estava certo, quando discordou e estava
   errado, o que acontece quando a IA some por uma semana.

## Pergunta ampla

[interpretação] Em parte sim, instrumentos fragmentados, cada um chamando a
fatia pelo nome do todo: uso, dependência e autonomia significam coisas
diferentes em cada base, e população muda junto com construto. Sem
distribuição conjunta, não sabemos se quem ganha autoeficácia é quem perde
calibração. Evolução pede mudança dentro da pessoa, e só o Shi acompanha a
mesma pessoa, com sinal forte entre pessoas e fraco dentro.
[interpretação] Em parte não, a fragmentação está no fenômeno. Padrões
convergem em bases independentes e a configuração pode melhorar numa
dimensão e piorar noutra ao mesmo tempo. Não é uma capacidade única subindo
ou descendo.
[hipótese] A pergunta melhor é qual configuração evoluiu, em qual tarefa,
com qual finalidade e com qual custo quando a IA sai de cena.
[especulação] Com o painel completo na mesma pessoa, o achado talvez não
fosse aprendizagem contra dependência, e sim um mapa de tarefas onde a
pessoa internaliza, terceiriza com ganho de produto e perda de calibração,
ou ganha apoio sem perder rede humana.

## Próxima investigação

Escolhida pelo scoring do estado ASIE em [estado-asie.json](estado-asie.json):
separar famílias de itens de dependência e offloading em Liu, Losada e Shi,
delegação instrumental, compulsão e vínculo afetivo, e comparar as relações
de cada família dentro de cada base. É a investigação que mais destrava as
outras, porque decide se delegar muito e depender são o mesmo fenômeno ou
dois fenômenos com sinais diferentes que as escalas atuais misturam.
