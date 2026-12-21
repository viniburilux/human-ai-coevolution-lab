# Os três objetos da dependência: frequência, intimidade, persistência

Observatório, 21/12/2026. Continuação da camada 2 da releitura por itens
(commits 5d451d2, 81bec6b, 825ec76), agora com as definições do Vini
aplicadas de forma estrita:

- **Frequência** = quanto e com que regularidade a pessoa usa/delega à IA.
- **Intimidade** = a natureza do vínculo.
- **Persistência** = quanto a delegação permanece entre tarefas/situações.

A mudança que importa: persistência aqui **não** é "não consigo parar".
Dificuldade de parar e desconforto sem a ferramenta são tratados como
subforma distinta (persistência sob tentativa de parar), não como sinônimo
de permanência entre situações. Boa parte da literatura de "dependência"
mede a subforma e chama de objeto inteiro.

Separação usada em todo o texto: **[Dado]** o que está nos arquivos ·
**[Classificação]** operacionalização proposta aqui · **[Resultado]**
número calculado · **[Interpretação]** leitura, contestável sem invalidar
os números. Liu e Song têm licença não confirmada: só agregados, nenhum
dado bruto neste documento.

## Veredito curto

**[Interpretação]** Nem um objeto só, nem três objetos limpos. São dois
eixos que se separam bem (frequência e persistência entre situações) e um
terceiro que não é unitário (intimidade), com acoplamentos que mudam
conforme o instrumento. E o ponto de desenho: **nenhum dataset mede os
três na mesma pessoa ao longo do tempo**. Quem mede persistência de
verdade (Shi, HAIID) não mede vínculo; quem mede vínculo (Liu, Song,
Losada) é transversal. O lab não herda esse teste de ninguém: ou mede os
três juntos, ou continua inferindo a ponte.

## 1. [Classificação] O que cada objeto vira em cada dataset

| Dataset | Frequência | Intimidade | Persistência entre situações | Subforma: sob parar |
|---|---|---|---|---|
| Liu (801, transversal) | dose (tempo, dias/semana, horas/dia) + delegação média em 5 tarefas | consolo, alívio, companhia (F3.1–F3.3) | amplitude: nº de tarefas com delegação frequente (≥5 de 6) | pensar/escalar/exceder/não parar (F1.1, F1.3, F1.4, F2.5) |
| Song (519, transversal) | iniciativa, ≥3×/semana, duração, multiturno | dois itens separados: prefere desabafar (7) × partilha o cotidiano (10) | ritual fixo: mesmo chatbot, prefere o familiar, horário fixo (11–13) | não medido |
| Losada (404, transversal, CC BY 4.0) | uso C3, fora da escala | DIA5 "amigo íntimo" (puro); DIA3 volume de conversa (ambíguo) | não medido | DIA4 difícil parar, DIA6 desconforto sem |
| Shi (1.166, 6 ondas, 3 partes) | dias de uso por onda | não medido | estabilidade e transferência da delegação entre ondas e partes | não medido |
| HAIID (1.125 pessoas, 1 tarefa cada) | q5 uso de IA na vida (pós-tarefa) | não medido (q3 confiança não é vínculo) | adoção cedo → tarde dentro da tarefa | não medido |

**[Dado]** No HAIID cada pessoa faz uma única tarefa: persistência entre
tarefas é estruturalmente intestável ali, só permanência dentro da sessão.

## 2. [Resultado] Frequência separa, mas por dentro ela colapsa

- Liu: dose × delegação média r = 0,87; regularidade (dias/semana) ×
  intensidade (horas/dia) r = 0,75. Dentro da frequência, quase tudo é um
  eixo só de volume.
- Shi: dias de uso médio × delegação média da pessoa r = 0,88. Frequência
  contemporânea e nível declarado de delegação são quase o mesmo número.
- Contra os outros objetos, frequência é modesta: Liu frequência ×
  intimidade r = 0,33 e × subforma compulsiva r = 0,37; Song frequência ×
  ritual r = 0,33; Losada uso × intimidade pura r = 0,22 (mas uso ×
  difícil parar r = 0,47); HAIID uso na vida × adoção na tarefa r = 0,15–0,17.
- Perfis discordantes (tercil alto num objeto, baixo no outro; referência
  sob independência = 22,2%, sob objeto único ≈ 0): Liu 13,1%
  frequência/intimidade e 13,1% frequência/compulsão; Song 14,3%
  frequência/ritual. Cerca de 1 em cada 7 pessoas está num objeto sem o
  outro, em qualquer par com frequência.
- Losada, limiares explícitos: 19,8% usam muito (C3 ≥ 4) sem nenhuma
  intimidade (DIA5 = 1); 10,4% usam muito e param fácil (DIA4 ≤ 2).

**[Interpretação]** Frequência é objeto à parte e é o mais fácil de medir
mal: somá-la num escore de dependência contamina o escore com uso comum.
No Liu, o autorrótulo "sou dependente/viciado" é carregado quase só por
frequência (β = 0,75, com intimidade e compulsão ≈ 0 no mesmo modelo):
o rótulo que a pessoa se dá mede volume autorreconhecido, não dano nem
vínculo.

## 3. [Resultado] Intimidade é faceta acoplada e não unitária

- Song: os dois itens de intimidade correlacionam só r = 0,32 entre si
  (Spearman 0,31). Preferir desabafar com o chatbot anda com frequência
  (r = 0,58); partilhar o cotidiano anda com o ritual fixo (r = 0,68,
  Spearman 0,68). São duas coisas morando em eixos diferentes, costuradas
  num escore só.
- Liu: intimidade (consolo/companhia) × subforma compulsiva r = 0,59, e
  perfis discordantes entre elas caem para 6,2%. Distinguíveis, fortemente
  acopladas.
- Losada: intimidade pura (DIA5) × volume de conversa (DIA3) r = 0,59, mas
  fora da escala se separam: DIA3 × criatividade autorrelatada r = 0,13,
  DIA5 × criatividade r = 0,07. Na camada 2, o componente comum dos 6
  itens explica 49,6% da variância e os resíduos específicos de
  intimidade/volume e de persistência dissociam em sinais contrários.
- Song, critério externo: quem carrega "IA como fonte de conforto em
  crise" é a partilha do cotidiano (β = 0,21), não a preferência de
  desabafo (β = 0,03) nem a frequência (β = 0,08).

**[Interpretação]** "Vínculo" como escore único é o erro simétrico ao de
"dependência" como escore único. No mínimo três subfacetas precisam de
itens próprios: preferência de interlocutor (desabafar com a IA em vez de
gente), partilha do cotidiano, e eficácia de consolo. Elas têm
consequências externas diferentes e acoplam com objetos diferentes.

## 4. [Resultado] Persistência entre situações é forte, global e não é frequência

- Shi, transferência entre situações: delegação numa parte na onda
  seguinte correlaciona r = 0,42 com a mesma parte na onda anterior e
  r = 0,40 com as **outras** partes. A delegação atravessa a situação
  quase tão bem quanto permanece nela. Em regressão conjunta (11.646
  transições parte-onda): β mesma parte = 0,25, β outras partes = 0,14,
  β dias de uso = 0,11.
- Shi, dentro da pessoa (removido o nível estável de cada um): β mesma
  parte = 0,09 e β outras partes = −0,14. **[Interpretação]** O
  atravessamento é traço da pessoa, não transbordamento de estado: quem
  delega muito numa situação delega muito nas outras porque é essa
  pessoa, não porque delegar aqui empurra delegar ali na onda seguinte.
  Coerente com a decomposição da camada 2: pessoa 40,1% da variância,
  pessoa × onda 36,5%, pessoa × parte só 6,0%.
- HAIID: adoção cedo → tarde r = 0,68; adicionar a adoção cedo ao modelo
  de adoção tarde (frequência + confiança) sobe o R² de 0,22 para 0,49, e
  o β da frequência cai de 0,06 para 0,01. Frequência não prevê
  instabilidade (|cedo − tarde| r = 0,05, IC inclui zero): quem usa mais
  IA na vida adota um pouco mais, mas não é mais nem menos estável.
- Shi: frequência média × variabilidade da delegação entre ondas
  r = −0,21, mas a parcial controlando o nível médio de delegação cai
  para −0,05. O que acopla de verdade é volatilidade com volatilidade:
  DP dos dias de uso × DP da delegação r = 0,49 (parcial 0,54). Regularidade
  da frequência e estabilidade da delegação andam juntas; volume, não.
- Liu, amplitude entre tarefas: nº de tarefas com delegação frequente
  correlaciona r = 0,74 com dose, mas controlando a delegação média, a
  parcial da amplitude com intimidade, compulsão, dano e abstinência é
  ≈ 0 em todos (bootstrap da parcial com intimidade: IC95 [−0,13; 0,01]).
  **[Interpretação]** Amplitude transversal é frequência disfarçada: quem
  delega mais em média cruza o limiar em mais tarefas. Persistência entre
  situações só aparece como objeto próprio quando há tempo ou desenho de
  transferência, não como contagem de tarefas num corte único.
- Song: frequência × ritual r = 0,33 cai para parcial 0,10 controlando a
  partilha do cotidiano. Frequência e permanência ritualizada só se falam
  através da ponte afetiva da partilha.

## 5. [Resultado] A subforma sob parar é quem carrega o dano

- Liu, dano cognitivo autoatribuído no modelo com os quatro candidatos:
  β compulsão = 0,51, β intimidade = 0,19, β frequência = 0,06,
  β amplitude = 0,04 (R² = 0,47).
- Losada: 9,4% têm difícil parar alto (DIA4 ≥ 4) sem nenhuma intimidade
  (DIA5 = 1); o inverso (intimidade ≥ 3 e parar fácil) é 3,0%.
  Persistência sob parar sem vínculo existe; vínculo sem ela, quase não,
  neste instrumento com piso forte em DIA5 (78,5% no mínimo).

**[Interpretação]** Juntar permanência entre situações com dificuldade de
parar num objeto só mistura um traço global majoritariamente neutro
(delegar em tudo, sempre) com o sintoma que concentra o dano declarado.
São perguntas diferentes para o instrumento: "a delegação atravessa
tarefas e semanas?" e "o que acontece quando você tenta parar?".

## 6. [Interpretação] O que isso pede do instrumento do lab

1. Medir os três na mesma pessoa, mais de uma vez, com mais de uma
   tarefa/situação por pessoa. É o desenho que nenhum dos cinco datasets
   tem, e é onde a hipótese dos três objetos vira testável em vez de
   inferida entre estudos.
2. Frequência comportamental separada de preferência e de autorrótulo
   (o autorrótulo é frequência autorreconhecida; fora de qualquer escore).
3. Intimidade subdividida: preferência de interlocutor, partilha do
   cotidiano, eficácia de consolo. Um item por subfaceta não basta;
   2 itens ambíguos por objeto foi o que fez a camada 2 não poder fechar
   veredito fatorial limpo em nenhum instrumento.
4. Persistência em duas perguntas separadas: transferência entre
   tarefas/situações ao longo do tempo, e tentativa de parar/falha e
   abstinência na ausência. Amplitude num corte transversal não substitui
   nenhuma das duas.
5. Mesmo referente e mesmo formato entre blocos: no Liu, frequência é
   genAI no estudo em escala de frequência e intimidade/compulsão são IA
   conversacional em concordância; parte da separação pode ser método.

## Limites

Transversal e autorrelato em Liu, Song e Losada; nada aqui é causal, e
parcial ≈ 0 pode ser sobrecontrole se um objeto causa outro. Shi sem
codebook local (partes e facetas sem redação, não nomeadas) e com atrito
entre ondas. HAIID com confiança e frequência pós-tarefa, uma tarefa por
pessoa, persistência só intra-sessão. Itens ordinais tratados como
contínuos nas correlações principais; Spearman confere o padrão onde foi
calculado. Tercis por rank; em itens com piso (Losada DIA5) usamos
limiares explícitos em vez de tercis. Classificações são candidatas:
amplitude no Liu e ritual no Song são as operacionalizações mais
contestáveis de persistência, e os números por item permitem remontar
outra classificação.

## Reprodutibilidade e verificação

Scripts e agregados fora do repositório, na pasta de dados do lab
(`releitura-itens/tres-objetos/`): `analise-tres-objetos.py` gera
`resultados-tres-objetos.json` (só agregados). Verificação independente
por caminho distinto (`verificacao-tres-objetos.py`: Liu/Song via leitura
célula a célula, Losada/HAIID via CSV, Shi via matriz wide, parcial por
fórmula fechada, Spearman e bootstrap): 12 de 12 números-chave
recalculados batem com a análise. A verificação pegou dois erros do
próprio verificador no caminho (escala de 6 pontos mapeada como 5;
resposta exatamente 0 contada como adoção), corrigidos antes de fechar.
