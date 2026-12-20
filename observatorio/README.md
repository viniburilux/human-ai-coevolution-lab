# Observatório de pesquisas e datasets

Frente do Human-AI Coevolution Lab para reaproveitar o que já existe.

A ideia é simples: mostrar, não só provar. Adiantar o lado usando perguntas,
respostas e experimentos que outras pesquisas já coletaram, lidos com a nossa
lente. O nosso piloto continua sendo a camada profunda, com o Prompt Espelho.
Estas bases são a camada larga, para contexto, comparação e hipótese nova.

Regras de leitura:

1. Base diferente não vira uma amostra só. Comparar lado a lado, com origem,
   população, licença e compatibilidade marcadas.
2. Compatível: testa direto uma variável ou relação que importa para o lab.
   Parcialmente compatível: ilumina uma parte da hipótese.
   Contextual: ajuda a formular hipótese, não testa direto.
3. Número só entra aqui depois de conferido na fonte ou calculado por script
   deste repositório. O que não foi conferido está marcado como não conferido.
4. Dado bruto de terceiro não é redistribuído aqui sem necessidade. O repo
   guarda mapa, script de download e análise, e resultado agregado. Os dados
   baixados ficam fora do pacote público, em pasta local ignorada pelo git.

Primeira leitura já rodada: [primeira-leitura.md](primeira-leitura.md).
Script reproduzível: [scripts/baixar_e_analisar.py](scripts/baixar_e_analisar.py).
Resultados agregados: [resultados.json](resultados.json).

## Baixadas e abertas em 20/12/2026

### Shi 2026, offloading longitudinal. Compatível.

- Fonte: Shi, Mo. Harvard Dataverse, DOI 10.7910/DVN/QKL3Q6. Licença CC0 1.0,
  conferida na API do Dataverse em 20/12/2026.
- População: 1.166 universitários, 6 ondas ao longo de um ano letivo.
- Variáveis: offloading cognitivo para IA generativa (escala 1 a 7), acurácia
  em prova de resolução de problemas sem IA (24 itens, em %), confiança por
  item, viés de calibração (confiança menos acurácia), dias de uso de IA por
  semana, letramento em IA, GPA.
- Arquivo baixado: analysis_wide.tab, 748 KB, 1.166 linhas e 146 colunas.
- Leitura para o lab: é o desenho mais próximo da nossa pergunta central.
  Dá para separar quem delega mais dos outros, e o que muda dentro da mesma
  pessoa ao longo do tempo. Aprendizagem versus dependência com desempenho
  medido sem IA, não só autorrelato.

### Liu 2026, dependência conversacional e julgamento independente. Compatível.

- Fonte: figshare, DOI 10.6084/m9.figshare.35303794, manuscrito sobre
  interação humano e IA generativa e resiliência cognitiva.
- Licença: não declarada na API do figshare na checagem de 20/12/2026.
  Por isso aqui só entra análise agregada com atribuição, sem redistribuir
  linhas. Confirmar a licença na página antes de qualquer reuso maior.
- População: 801 mestrandos de uma universidade chinesa, amostra estratificada
  de um universo de 2.654 alunos de primeiro ano de mestrado.
- Variáveis: 88 campos. Uso acadêmico de IA, letramento em IA e digital,
  dependência de IA conversacional (20 itens), verificação crítica, câmaras de
  eco, julgamento independente (6 itens) e discernimento de notícias.
- Arquivo baixado: P2_Deidentified_Survey_Data_801.xlsx, 292 KB, com abas de
  dados, codebook e README de proveniência.
- Leitura para o lab: dependência e autonomia declarada na mesma base.
  Parente direto dos nossos indicadores, com a vantagem de n grande e a
  limitação de ser transversal e de uma universidade só.

### Ada Lovelace Institute 2023, atitudes do público. Contextual.

- Fonte: Ada Lovelace Institute e Alan Turing Institute,
  https://github.com/AdaLovelaceInstitute/how-do-people-feel-about-ai
- Licença: sem arquivo de licença formal. O README do repositório diz que o
  dataset pode ser usado livremente com crédito aos dois institutos, pedindo
  aviso por e-mail e envio de cópia da pesquisa na publicação.
- População: 4.010 adultos da Grã-Bretanha, amostra nacionalmente
  representativa, campo em novembro e dezembro de 2022, coleta Kantar.
  O CSV baixado tem 4.012 linhas e 715 colunas. Cada módulo de uso foi
  aplicado a uma subamostra de cerca de metade dos respondentes.
- Variáveis: consciência, experiência pessoal, benefício percebido e
  preocupação sobre 17 usos de IA, mais governança e demografia.
- Arquivos baixados: CSV bruto de 7,2 MB e codebook de 108 KB.
- Leitura para o lab: linha de base de atitude antes da popularização dos
  chatbots generativos. Quem já tinha experiência pessoal via mais benefício.
  Não mede aprendizagem nem dependência, então é contexto, não teste.

## Verificadas na fonte em 20/12/2026, ainda não baixadas

### Human-AI Interactions, HAIID 2022. Parcialmente compatível.

- Fonte: Vodrahalli, Daneshjou, Gerstenberg e Zou, AIES 2022,
  https://github.com/kailas-v/human-ai-interactions. Licença MIT.
- Mais de 30.000 interações de crowdworkers e dermatologistas em 5 tarefas de
  classificação. Resposta antes e depois do conselho, fonte percebida do
  conselho (humano ou IA), acurácia declarada, confiança e utilidade.
- Leitura para o lab: mede o que acontece com o julgamento da pessoa quando
  recebe conselho atribuído a IA. É reliance em tarefa, primo do nosso
  indicador de perceber quando a IA erra.

### Song 2026, uso de chatbot e bem-estar. Parcialmente compatível.

- Fonte: Song, Jianning, figshare, DOI 10.6084/m9.figshare.34829139.v1.
  Licença CC BY 4.0. Verificado via espelho do Item Response Warehouse,
  porque a página direta do figshare retornou erro na checagem.
- 519 estudantes universitários chineses. Uso de chatbot, bem-estar,
  autoeficácia, suporte social e solidão, 48 itens identificados no espelho.
- Leitura para o lab: autoeficácia e uso habitual conversam com dependência
  e confiança para resolver problema novo. Bem-estar é contexto.

### Talking Surveys 2026, agente conversacional em questionário. Contextual.

- Fonte: Krajcovic, Demcak e Kuric, Behavior Research Methods 2026,
  https://github.com/moderated-survey-research/embodied-virtual-moderator.
  Licença CC BY-NC 4.0, uso não comercial.
- 80 participantes do Reino Unido, avatar incorporado contra chatbot de texto,
  2.265 respostas de conversa, com mensagens, tempos e rótulos de qualidade.
- Leitura para o lab: não mede capacidade, mas mede como o formato da conversa
  muda a qualidade da resposta. Útil para desenhar a jornada do participante.

## Mapeadas em 19/12/2026, aguardando conferência na fonte

Estes itens vieram do primeiro mapa do observatório e ainda não foram
reconferidos um a um nesta rodada. Tratar número e licença como provisórios
até a conferência.

- PISA 2025, pacote de replicação. Parcialmente compatível. Cerca de 156 mil
  estudantes de 15 anos, uso de chatbot ligado a comportamento ao aprender e
  transferência para problemas novos. Termos OECD para os dados. Escala máxima,
  população adolescente escolar.
- Losada et al. 2026. Parcialmente compatível. 404 universitários na Espanha,
  dependência de IA, criatividade, autoeficácia e resolução de problemas.
  Zenodo 24830828, CC BY 4.0 segundo o mapa.
- Dhammapeera 2026. Parcialmente compatível. 668 usuários na Tailândia, escala
  de dependência de IA generativa em 11 itens. figshare 32668896.
- Luo e Zhang 2026. Parcialmente compatível. 476 funcionários na China,
  reliance em suporte de decisão por IA, offloading e comportamento inovador
  no trabalho. figshare 35084605.
- Pinho 2026. Parcialmente compatível. 204 estudantes em Portugal, em
  português, uso, letramento, autoeficácia e reliance. figshare 33296244.
- Mendeley 2026, scaffolding que desvanece. Compatível no desenho, pequeno no
  n. Estudantes de Direito no Sri Lanka, 3 fases em 5 meses, painel pareado
  n=51, conforme o suporte da IA é retirado. DOI 10.17632/gggvjcpnrz.1.
- Brasil, TIC Educação 2024 do Cetic.br. Contextual. Primeira pergunta sobre
  IA generativa, alunos de ensino médio. Microdados costumam pedir cadastro.
- Pew Research. Contextual. Microdados de uso de chatbot em adultos nos EUA,
  liberados caso a caso com cadastro e termos.

## Não verificado, não citar

- Human-AI Collaboration, 161 respostas, Zenodo 2026. O link que circulou
  retorna dataset não encontrado no catálogo do NLM e a busca não achou
  depósito correspondente. Sem DOI conferido, este item fica fora do mapa
  até alguém trazer a fonte.

## O que nenhuma dessas bases tem

Nenhuma tem o Prompt Espelho. Nenhuma pede para a IA reconstruir a trajetória
da pessoa. Nenhuma cruza o modelo declarado pela pessoa com o modelo declarado
pela própria IA. Nenhuma mede o antes e depois retrospectivo dos nossos
indicadores. A camada larga já existe pronta. A camada profunda continua
sendo só nossa, e é aí que o piloto mora.

## Próximos movimentos

1. Baixar HAIID e Song, que têm licença clara, e rodar a segunda leitura.
2. Conferir na fonte os itens mapeados em 19/12, começando por PISA e Losada.
3. Confirmar a licença do Liu e avisar o Ada Lovelace Institute do uso,
   como o README deles pede.
4. Cruzar, lado a lado e sem empilhar, o que cada base diz sobre a mesma
   pergunta: delegar mais anda com fazer pior sem a IA, ou com fazer melhor?
