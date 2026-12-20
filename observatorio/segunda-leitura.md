# Segunda leitura do observatório

Rodada em 20/12/2026 com o script
[scripts/segunda_leitura.py](scripts/segunda_leitura.py).
Números completos em
[resultados-segunda-leitura.json](resultados-segunda-leitura.json).
Método em uma linha: descritivas e correlações simples calculadas por script,
sem empilhar bases diferentes. No PISA, os números vêm dos resultados
derivados do pacote de replicação, porque o zip não contém microdados.
É leitura para mostrar e gerar hipótese, não é prova causal.

## HAIID 2022: conselho percebido como IA é seguido mais, certo ou errado

35.670 interações de 1.125 participantes em 5 tarefas de classificação.
Cada pessoa responde, recebe um conselho atribuído a humano ou a IA, e
responde de novo. São interações, não 35 mil pessoas.

Em discordância inicial com o conselho, a adoção final foi:

- Fonte percebida IA: 47,27% adotaram o conselho (n=5.775 interações).
- Fonte percebida humana: 38,62% (n=5.810). Diferença de 8,65 pontos.

E segue mais nos dois sentidos:

- Conselho correto em discordância: adoção de 53,52% para IA (n=3.830)
  contra 45,37% para humano (n=3.747).
- Conselho errado em discordância: adoção de 34,96% para IA (n=1.945)
  contra 26,37% para humano (n=2.063).

A acurácia final melhorou nas duas condições, porque o conselho acertava
cerca de 78% das vezes: IA de 67,49% para 74,68%, humano de 67,77% para
73,87%. Mas a confiança média caiu um pouco nas duas, de 0,606 para 0,584
na condição IA e de 0,615 para 0,595 na humana. O conselho move a decisão,
o conflito cobra confiança mesmo quando a troca é boa.

O efeito depende da tarefa. Adoção em discordância, IA contra humano:
art 51,57% contra 39,66%, cities 52,79% contra 39,79%, census 53,61%
contra 44,55%, sarcasm 36,65% contra 36,74% e dermatology 16,27% contra
17,53%. Dermatology é a tarefa dos especialistas, com só 37 participantes,
e é onde o rótulo IA não moveu nada nesta leitura.

Na tarefa art, onde a acurácia declarada do conselho variou, declarar 65%
derrubou a adoção nas duas fontes, para cerca de 29%. Com 80% declarados,
IA 56,23% contra humano 41,77%. No questionário final, confiança no
conselho foi 0,603 na condição IA contra 0,536 na humana, com 567 e 558
participantes.

Leitura honesta: não há coluna de fonte real separada da percebida, cada
participante viu uma fonte e uma tarefa só, e as interações são agrupadas
por pessoa. O que dá para mostrar é o padrão: o rótulo IA aumenta a
disposição de seguir, inclusive quando seguir piora a resposta, e esse
efeito some na tarefa de especialista e no sarcasmo.

## Song 2026: uso de chatbot anda com autoeficácia e suporte, não com menos solidão

519 estudantes universitários chineses, transversal, autorrelato. Índices
reconstruídos dos itens do questionário, documentados no script.

Correlações com o índice de uso de chatbot (n=519 em todas):

- Autoeficácia: r = 0,337. Quem usa mais se declara mais capaz.
- Bem-estar: r = 0,315 no índice de 9 itens, r = 0,240 no de 7 itens.
- Suporte social percebido: r = 0,311. O chatbot aparece somado a uma rede
  humana que já existe, não no lugar dela, nesta foto.
- Solidão: r = -0,079, e r = -0,009 quando saem os dois itens que contam a
  própria IA como companhia. O instrumento já trata a IA como interlocutor,
  e mesmo assim a solidão de fundo não cai.

A IA já é fonte de apoio declarada: 35,6% citam o chatbot como fonte de
conforto e cuidado em emergência e 26,6% como fonte de ajuda prática.

Leitura honesta: transversal e autorrelato, sem codebook de rótulos no
arquivo, direção das escalas reconstruída e conferida pelos sinais.
Compatível tanto com quem está melhor usa mais quanto com efeito do uso.
A licença não está declarada na API do figshare, então aqui só entra
agregado com atribuição.

## Losada 2026: dependência quase não anda com criatividade nem autoeficácia

404 universitários de Ciências da Educação, Zenodo CC BY 4.0, escala de 1 a 5.
Dependência de IA generativa média 1,991, criatividade autopercibida 3,570,
autoeficácia 3,599, resolução de problemas 3,845.

Correlações da dependência (n=404 em todas):

- Frequência de uso: r = 0,548. Usar mais anda com depender mais, de novo.
- Criatividade: r = 0,074. Autoeficácia: r = 0,032. Resolução de
  problemas: r = 0,016. Rendimento autoinformado: r = -0,081.

Leitura honesta: na conta bivariada simples, dependência não apareceu como
freio nem como motor de criatividade e autoeficácia. Isso não testa o
modelo de mediação e moderação do estudo original. Junta com o Liu da
primeira leitura: dependência declarada não é o espelho invertido de
capacidade declarada.

## PISA 2025: a finalidade de uso separa os sinais

Correção importante ao mapa: o pacote de replicação no Zenodo
(10.5281/zenodo.23690572) não contém microdados de estudantes. Contém
código, documentação e resultados derivados. Os microdados são da OECD e
exigem formulário com instituição, contato e projeto, sob termos que
proíbem redistribuir. Não preenchemos o formulário. O que segue é leitura
dos derivados CC BY 4.0 do pacote, amostra B de 156.321 estudantes de
15 anos em 76 sistemas.

Uso de chatbot ao menos uma vez por mês, ponderado: ajudar a aprender
69,50%, pesquisa preliminar 59,55%, redigir textos 56,20%, resumir textos
55,36%. Duas ou mais finalidades: 68,96%.

Coeficientes primários do pacote, quatro finalidades no mesmo modelo, com
efeitos fixos de escola e controles. Transferência para problema novo
(crédito Show, em pontos percentuais, 305.159 observações estudante por
unidade): aprender +1,258, pesquisar +0,421, resumir -0,644, redigir
-1,070. Desengajamento em pontos percentuais: aprender -0,926, pesquisar
-0,346, resumir +0,391, redigir +0,690. Tempo de aprendizagem em desvios
padrão: aprender +0,101, pesquisar +0,030, resumir -0,034, redigir -0,066.

No Brasil, nos derivados por sistema: 6.160 estudantes em 953 escolas,
aprender 69,11%, redigir 47,78%, desengajamento 10,55%, crédito Show
39,07%.

Leitura honesta: associação com controles, não causalidade demonstrada, e
números lidos dos derivados, não recalculados de microdados. Mesmo assim é
o achado mais afiado da noite para o nosso instrumento: perguntar para que
a pessoa usa separa sinais opostos que o usa ou não usa esconde. Aprender
e pesquisar andam num sentido, resumir e redigir andam no outro.

## O que a segunda leitura junta com a primeira

1. Seguir conselho de IA é mais fácil que seguir conselho humano, certo ou
   errado, menos onde a pessoa é especialista. Perceber quando a IA erra
   continua sendo a capacidade que separa.
2. Uso e dependência andam juntos em Liu, Song e Losada. Mas dependência
   não anda contra julgamento independente, autoeficácia nem criatividade
   nestas bases. O par aprendizagem e dependência coexiste.
3. A finalidade de uso importa mais que o volume de uso. É a distinção que
   o PISA mede em 156 mil estudantes e que o nosso piloto pode medir por
   tarefa, dentro da mesma pessoa, com o Prompt Espelho.

Próximo passo natural: trazer a distinção de finalidade para o instrumento
do lab e decidir se vale preencher o formulário OECD para abrir os
microdados do PISA com as nossas perguntas.
