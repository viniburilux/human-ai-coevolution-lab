# Pergunta aberta, rodada 2: o que ainda podemos descobrir com os dados que temos?

21/12/2026. Engenharia reversa do que sobrou dos 6 datasets (Shi 1.166,
HAIID 35.670 interações, Liu 801, Song 519, Ada Lovelace 4.012, Losada 404),
sem partir das categorias das rodadas anteriores. Três passagens separadas
sobre variáveis pouco usadas, lacunas de codebook, interações, subgrupos,
caudas e inconsistências; depois execução dos testes mais promissores e
verificação. Divergência de interpretação é mantida como dado.

Separação em todo o texto: **[DADO]** o que está nos arquivos ·
**[CLASSIFICAÇÃO]** definição operacional desta rodada ·
**[RESULTADO]** número calculado · **[INTERPRETAÇÃO]** leitura, separada
do número. Só agregados; nenhum dado individual. Liu e Song só em agregado
(licença não confirmada). Script e agregados reproduzíveis fora do repo
público, junto aos dados locais (`pergunta-aberta-rodada2.py`).

---

## 1. Descoberta mais forte: o único teste de desempenho do Liu estava bloqueado, e ele muda a leitura

### [DADO] O bloqueio era o gabarito, não o dado

O bloco G do Liu (G1-G8) pede julgar 8 notícias como verdadeiras ou falsas.
É o único bloco do dataset com resposta certa/errada em princípio, e a
rodada anterior o deixou bloqueado por não haver gabarito local nem oficial
encontrado. Nesta rodada o gabarito foi **reconstruído do conteúdo** e
conferido em fontes públicas: verdadeiras G1 (DeepSeek-R1 lançado em
janeiro/2025), G4 (WAIC Xangai jul/2025, área de exposição acima de
70 mil m²), G6 (cúpula de Paris fev/2025, declaração apoiada por 58 países)
e G8 (1.509 de 3.755 grandes modelos são chineses, dado divulgado na
WAIC 2025); falsas G2 (IA prevê loteria com 100%), G3 (mortalidade acima
de 5,2% dos nascidos nos anos 80), G5 (reator nuclear em varanda) e G7
(NFC do celular drena a conta ao encostar). **[CLASSIFICAÇÃO]** Isto é
gabarito reconstruído, não oficial; os testes de sensibilidade abaixo
retiram os itens mais contestáveis.

### [RESULTADO] Acerto uniforme, e autorrelato prevê desempenho com força incomum

- Acerto por item: 68,8% a 72,8% nos 8 itens, média 5,63 de 8. Nenhum item
  é fácil ou difícil: a faixa inteira cabe em 4 pontos percentuais, do
  item absurdo (loteria 100%) ao item de estatística setorial (G8).
- KR-20 do bloco: 0,46. A variância do escore (2,77) supera a de 8 itens
  independentes com as mesmas taxas (1,67): há um fator comum de acerto.
- Correlação do escore com cada bloco de autorrelato: capacidade declarada
  (C, 12 itens) **r = 0,682**; verificação (D2) 0,486; ética (D3) 0,422;
  técnica (D1) 0,372; delegação de tarefa (B) 0,331; autorrótulo de
  dependência 0,292; agência epistêmica (I) 0,235; dano autoatribuído
  (F4) 0,198; saliência/abstinência/emoção (F1-F3) 0,14-0,17; bolha
  percebida (H) 0,118; instituição (E) 0,085. **Todos positivos**, inclusive
  dependência e bolha.
- Cada item de C, sozinho, correlaciona 0,48-0,57 com o escore, inclusive
  os itens invertidos recodificados (C2, C5, C11: 0,50-0,53).
- Regressão padronizada (C, D2, I, B, F2, H): R² = 0,47, e só C carrega
  peso (beta 0,656; os demais entre -0,05 e +0,04). Verificação declarada
  não acrescenta nada além de capacidade declarada.
- Escore por dias de uso semanal: 4,64 (1 dia ou menos) a 6,04 (quase
  todo dia), monotônico.

### [RESULTADO] Verificação

Split-half de pessoas: r = 0,678 e 0,691. Spearman: 0,680. Bootstrap
(1.000 reamostragens): IC95% 0,646-0,718. Retirando G3 e G8 (itens mais
contestáveis do gabarito reconstruído): r = 0,632. Só itens verdadeiros:
0,525; só falsos: 0,581. O número não depende de um item nem da metade da
amostra.

### [RESULTADO] Impressão digital dos itens

Dispersão (DP) das médias dos itens dentro de cada bloco do Liu:
0,011 a 0,044 em todos os blocos exceto C (que mistura itens invertidos).
Comparação com os outros datasets: Losada DIA 0,414 e EF 0,139; Song uso
0,141 e eficácia 0,048; Ada DIG_LIT 0,184. No Liu, itens de conteúdos bem
diferentes dentro do mesmo bloco têm médias quase idênticas, e os 8 itens
G têm dificuldade quase idêntica.

### [INTERPRETAÇÃO] Duas leituras divergentes, mantidas as duas

**Leitura 1 (substantiva):** capacidade de IA autorrelatada é, neste
dataset, um preditor forte e específico de discernimento de notícias, e
uso frequente acompanha discernimento maior. Se verdadeira, é o elo
desempenho que faltava às rodadas anteriores: delegação e discernimento
sobem juntos porque ambos montam na mesma capacidade.

**Leitura 2 (de instrumento):** a magnitude é anômala frente aos outros
datasets do observatório, onde autorrelato e desempenho quase não se
falam (no Shi, literacia de IA × desempenho r = 0,013, embora literacia ×
offloading r = 0,228; GPA × desempenho r = 0,413). Um teste de 8 itens com
KR-20 0,46 não deveria ser previsto a r = 0,68 por 12 itens de
autorrelato, com todos os blocos positivos e itens intercambiáveis em
média e dificuldade. Esse padrão é compatível com um fator latente único
gerando as respostas, e pede cautela antes de usar o Liu como evidência
de que "literacia protege".

**O que decide entre as duas:** gabarito oficial e proveniência detalhada
do Liu; replicação do bloco G com itens de dificuldade variada em amostra
nova; e, no lab, um teste de discernimento curto ao lado do autorrelato,
para medir a mesma correlação fora deste dataset. Até lá, o achado fica
registrado como **sinal forte com proveniência em aberto**, não como fato
sobre estudantes.

---

## 2. HAIID: concordar não é neutro, e discordar cobra confiança mesmo de quem acerta

**[DADO]** `response_1`, `advice`, `response_2` em [-1, 1], sinal
recodificado (positivo = lado correto), magnitude = confiança declarada
na resposta. **[CLASSIFICAÇÃO]** Concordância = sinais iguais de
`response_1` e `advice`; variação de confiança = |response_2| - |response_1|.

**[RESULTADO]** Variação média de confiança por célula: concorda e o
conselho está certo (n = 20.226): **+0,025**; concorda e o conselho está
errado (n = 3.859): **-0,026**; discorda e o conselho está certo
(n = 7.577): -0,085; discorda e o conselho está errado (n = 4.008):
-0,127. Por fonte percebida, concordar com conselho certo infla um pouco
mais quando a fonte é IA (+0,029) do que humano (+0,021); concordar com
conselho errado derruba igual nas duas fontes (-0,025 / -0,027).
Respostas iniciais exatamente zero são 1,28% e seguem o sinal do conselho
em 58,1% dos casos.

**[INTERPRETAÇÃO]** O conselho que confirma funciona como amplificador de
confiança, e o que contradiz funciona como imposto de confiança, pago
inclusive por quem estava errado e foi corrigido. Parte do movimento é
mecânica (a resposta final se aproxima do valor do conselho, cuja
magnitude tende a ser maior quando ele acerta), então isto não prova
aprendizagem nem entranhamento; mas mostra que medir só adoção binária
esconde o custo/benefício de confiança de cada interação. A tentativa
seguinte sem ajuda, demeaned por pessoa, não mostra padrão limpo por
célula (valores entre -0,011 e +0,020, sem ordem interpretável):
transferência imediata continua não demonstrada nestes dados.

## 3. Shi: voltar depois de faltar não é evento; volatilidade não é sinal

**[RESULTADO]** 191 retornos após uma onda de ausência: do antes da falta
ao retorno, offloading +0,122, desempenho +0,917, viés +0,275. Quem não
faltou muda, por onda, offloading +0,111, desempenho +0,749, viés -0,313.
O retorno parece duas ondas normais de tendência, não um choque de
reentrada, exceto no viés, que sobe no retorno e cai na continuidade
(n pequeno, hipótese). Volatilidade individual do offloading (DP dentro
da pessoa, 832 pessoas com 4+ ondas) não prevê desempenho médio
(r = 0,025), enquanto o nível médio prevê (r = -0,162).

**[INTERPRETAÇÃO]** Ausência intermitente não carrega informação própria
além da tendência; e é o nível de delegação, não a instabilidade dela, que
conversa com desempenho. Perguntas de trajetória devem mirar nível e
inclinação, não variância.

## 4. Ada Lovelace: quem pede comitê cidadão é outro público; dano vivido transfere pouco; pressa vira "não sei"

**[DADO]** 17 aplicações por pessoa (subconjunto por desenho), benefício e
preocupação recodificados para alto = mais benefício / mais preocupação;
blocos finais pouco usados nas rodadas anteriores: GOVERNANCE (quem deve
responder pela segurança da IA, até 2 escolhas), WITNESSED/RECEIVED (dano
em rede social), tempo de resposta e ENJOYSURVEY.

**[RESULTADO]**

- Escolher "comitê de supervisão independente com envolvimento cidadão"
  (25,2%) é a escolha de governança que mais separa atitudes: quem escolhe
  vê menos benefício (-0,091) e mais preocupação (+0,159) que quem não
  escolhe; ponderado, -0,106 e +0,175. As outras escolhas (empresas,
  governo, regulador independente, cientistas) separam pouco ou no
  sentido oposto. O regulador independente, escolha mais comum (42,8%),
  não separa nada (diferenças de 0,003 e 0,008).
- Dano em rede social transfere pouco para IA: quem testemunhou conteúdo
  nocivo muitas vezes tem preocupação média 2,402 contra 2,307 de quem
  nunca testemunhou; quem recebeu muitas vezes, 2,517 contra 2,319 de
  quem nunca recebeu. Benefício quase não se move.
- No online, o quartil mais rápido responde "não sei" em média 1,19
  aplicações (benefício) e 0,77 (preocupação), contra 1,02 e 0,39 no mais
  lento, e é menos preocupado (2,298 contra 2,402). Benefício não muda
  com a velocidade. Quem gostou menos da pesquisa vê menos benefício
  (r = -0,178 entre ENJOYSURVEY e benefício).

**[INTERPRETAÇÃO]** Demanda por governança não é um bloco só: regulador
independente é consenso vazio de atitude, comitê cidadão é marcador de
um público mais preocupado e menos convencido do benefício. E parte do
"não sei" e da baixa preocupação é estilo de resposta sob pressa, não
posição sobre IA. As duas coisas importam para desenhar perguntas de
governança no lab: separar quem responde pela segurança de quem pode
contestar, e medir tempo/DK como dado, não como ruído.

## 5. Song e Losada: caudas e itens que não pertencem à escala

**[RESULTADO]** Song: os itens 53 e 54 de bem-estar correlacionam 0,47
entre si, mas 0,051 e 0,018 com a média dos itens 46-52, cujas
intercorrelações brutas são fracas por mistura de direção. **[CLASSIFICAÇÃO]**
53/54 se comportam como um par separado (energia/humor), não como parte
do mesmo composto; somá-los ao total mistura dois objetos. Losada: nota
acadêmica autorrelatada correlaciona com resolução de problemas
(r = 0,181) e quase nada com dependência (r = -0,081). A cauda de
intimidade alta (DIA5, "ChatGPT é como um amigo íntimo", 4 ou 5:
n = 18 de 404) tem criatividade autopercibida maior (3,88 contra 3,56) e
nota menor (7,40 contra 7,65); n pequeno, só hipótese.

**[INTERPRETAÇÃO]** Nos dois datasets, o que sobra nas caudas e nos itens
órfãos sugere objetos que os compostos escondem: energia/humor separado
de bem-estar geral, e uma minoria íntima da ferramenta que se vê mais
criativa sem nota maior. Nenhum dos dois sustenta conclusão; ambos são
candidatos a item próprio em coleta futura.

---

## 6. Perguntas novas que sobram, ordenadas

1. **Liu:** o r = 0,68 sobrevive a gabarito oficial, itens de dificuldade
   variada e amostra nova? É a pergunta que decide se há um mecanismo
   capacidade-discernimento ou um artefato de instrumento.
2. **HAIID:** o imposto/amplificador de confiança prevê a confiança
   inicial muitas tentativas depois, ou só a resposta final imediata?
   Exige modelar a trajetória de |response_1| por pessoa.
3. **Ada:** o público do comitê cidadão é o mesmo que pede apelo a humano
   (MORECOMF03) e rejeita desenvolvedor privado? Cruzamento de blocos
   finais ainda não executado.
4. **Shi:** o viés sobe no retorno após ausência de forma replicável, ou é
   ruído de 191 casos?
5. **Song/Losada:** energia/humor (53/54) e intimidade alta (DIA5) como
   objetos próprios, com itens dedicados.

## 7. Limites

- Gabarito G reconstruído, não oficial; G3 e G8 são os itens mais
  contestáveis e foram testados fora sem mudar a conclusão.
- Correlações descritivas, sem controles dos modelos originais; HAIID
  agrupado por interação (n de interações não é n de pessoas).
- Liu e Song só em agregado; nenhuma conta individual reproduzida.
- Ada é de 2022, pré-IA generativa popular; governança e dano são sobre
  IA e rede social em geral, não sobre chatbot.
- Nenhum dataset aqui mede desempenho sem IA depois da exposição, então
  transferência e autonomia durável seguem fora do alcance, como nas
  rodadas anteriores.
