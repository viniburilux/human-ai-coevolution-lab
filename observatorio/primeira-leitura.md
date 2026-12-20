# Primeira leitura do observatório

Rodada em 20/12/2026 com o script
[scripts/baixar_e_analisar.py](scripts/baixar_e_analisar.py).
Números completos em [resultados.json](resultados.json).
Método em uma linha: médias e correlações de Pearson simples, sem os controles
dos modelos originais. É leitura para gerar hipótese e mostrar o que dá para
ver, não é prova causal.

## Shi 2026: delegar mais, acertar menos sem IA, confiar igual

1.166 universitários, 6 ondas em um ano letivo. Em cada onda, prova de
resolução de problemas sem IA e autorrelato de quanto delegam para IA.

| Onda | n | Offloading (1 a 7) | Acurácia sem IA (%) | Confiança (%) | Viés (confiança menos acurácia) | Dias de IA na semana |
|---|---|---|---|---|---|---|
| 1 | 1.166 | 3,14 | 55,7 | 64,2 | 8,5 | 2,69 |
| 2 | 961 | 3,27 | 58,2 | 64,7 | 6,6 | 2,89 |
| 3 | 869 | 3,36 | 59,0 | 65,8 | 6,8 | 3,00 |
| 4 | 806 | 3,45 | 60,0 | 66,2 | 6,2 | 3,07 |
| 5 | 743 | 3,61 | 61,7 | 67,0 | 5,2 | 3,19 |
| 6 | 702 | 3,60 | 62,3 | 67,5 | 5,2 | 3,31 |

Entre pessoas, usando a média de cada aluno nas ondas (n=1.161):

- Offloading maior anda com acurácia sem IA menor: r = -0,144.
- Offloading maior anda com viés de calibração maior: r = 0,189. Ou seja,
  quem delega mais superestima mais o próprio acerto.
- Offloading e confiança quase não andam juntos: r = -0,023. A confiança não
  cai junto com a acurácia. É aí que mora o risco silencioso.
- Dias de uso e offloading andam quase colados: r = 0,835.
- Letramento em IA maior anda com offloading maior: r = 0,265, e não anda
  com acurácia: r = -0,006. Saber usar a ferramenta não apareceu como saber
  resolver sem ela.

Dentro da pessoa, da onda 1 para a onda 6 (n=702 com as duas pontas,
651 com mudança calculável nas duas variáveis):

- O offloading médio subiu 0,53 ponto e a acurácia média subiu 4,8 pontos.
  O grupo como um todo delegou mais e acertou mais ao longo do ano.
- Mas a mudança de um aluno específico não previu a mudança dele na
  acurácia: r = 0,020. Nem no viés: r = 0,014. Nem na confiança: r = 0,044.

Leitura honesta: o sinal forte é entre pessoas, não dentro da pessoa nesta
conta simples. Quem delega mais que os colegas acerta menos sem IA e se
superestima mais. Se delegar mais ao longo do tempo causa isso, esta leitura
não mostra. O modelo original do estudo, com controles, é o lugar dessa
pergunta. Atrito também importa: o n cai de 1.166 para 702, e quem fica até
o fim pode ser diferente de quem sai.

## Liu 2026: dependência e julgamento independente sobem juntos

801 mestrandos, transversal, autorrelato. Índices montados dos itens do
codebook: uso acadêmico sem os itens de vício, dependência conversacional
(20 itens, 1 a 6), julgamento independente (6 itens, 1 a 5), verificação
crítica, letramento em IA.

Médias: uso acadêmico 3,95 de 6, dependência 3,35 de 6, julgamento
independente 3,88 de 5, verificação crítica 3,50 de 5, letramento 3,85 de 5.

Correlações (n=801 em todas):

- Uso acadêmico e dependência: r = 0,436. Usar mais anda com depender mais.
- Uso acadêmico e julgamento independente: r = 0,194. Usar mais também anda
  com julgar mais por conta própria.
- Dependência e julgamento independente: r = 0,116. Positivo, não negativo.
  Nesta base, quem declara mais dependência também declara um pouco mais de
  julgamento independente.
- Dependência e verificação crítica: r = 0,194.
- Letramento em IA e julgamento independente: r = 0,355.
- Letramento em IA e dependência: r = 0,279.
- Dias de uso na semana e dependência: r = 0,378. Horas por dia e
  dependência: r = 0,326.

Leitura honesta: aqui dependência não apareceu como o oposto de autonomia.
As duas sobem juntas, provavelmente porque quem está mais dentro do uso
declara mais de tudo, inclusive mais crítica. Isso conversa com a hipótese do
lab de que aprendizagem e dependência podem coexistir na mesma pessoa, em
tarefas diferentes. Transversal e autorrelato de uma universidade só: direção
causal não sai daqui.

## Ada Lovelace 2023: experiência muda benefício percebido, não a preocupação

4.010 adultos da Grã-Bretanha, campo no fim de 2022, percentuais ponderados.
Cada módulo foi aplicado a uma subamostra de cerca de metade dos respondentes.

Assistentes virtuais em smart speakers (subamostra de 2.029):

- 81,6% já tinham ouvido falar, 66,4% tinham alguma experiência pessoal.
- 78,6% de quem opinou viam benefício. 40,2% estavam preocupados.
- Com experiência pessoal, 85,1% viam benefício. Sem experiência, 63,4%.
- Preocupação quase igual: 41,4% com experiência, 36,8% sem.

Assistentes virtuais em saúde (subamostra de 1.983):

- 44,6% já tinham ouvido falar, 30,2% tinham alguma experiência pessoal.
- 62,7% viam benefício e 58,4% estavam preocupados. Benefício e preocupação
  altos ao mesmo tempo.
- Com experiência, 66,8% viam benefício. Sem, 60,6%. Diferença menor que
  nos smart speakers.

Leitura honesta: em 2022, antes dos chatbots generativos virarem rotina,
usar a coisa aumentava o benefício percebido sem apagar a preocupação.
Atitude não é capacidade. Serve como linha de base do clima, não como teste
de aprendizagem.

## O que as três juntas mostram

1. Delegar mais anda com desempenhar pior sem a IA e se superestimar mais,
   na comparação entre pessoas do Shi. Confiança não avisa.
2. Dependência declarada não é o espelho invertido de autonomia declarada,
   no Liu. As duas podem subir juntas, e letramento anda com as duas.
3. Experiência pessoal anda com ver mais benefício sem deixar de se
   preocupar, no Ada.

Para o lab, a pergunta que fica afiada é a do nosso piloto: em que tarefa a
pessoa aprendeu e passou a fazer sem a IA, e em que tarefa ela só delegou?
Nenhuma destas bases separa isso por tarefa dentro da mesma pessoa. O Prompt
Espelho tenta. É esse o buraco que a gente ocupa.
