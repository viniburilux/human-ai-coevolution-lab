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
Segunda leitura já rodada: [segunda-leitura.md](segunda-leitura.md).
Descobertas rodada 1: [descobertas-rodada-1.md](descobertas-rodada-1.md),
com [compatibilidade.md](compatibilidade.md),
[processo-agentes.md](processo-agentes.md) e estado ASIE em
[estado-asie.json](estado-asie.json).
Mapa integrado do conhecimento, versão 1: [mapa-integrado.md](mapa-integrado.md).
Organiza o que as fontes já reunidas mostram juntas, resolve contradições
com o material existente e decide o que incorporar ao lab, sem abrir nova
rodada de correlações.
Releitura por itens: [releitura-itens-rodada-1.md](releitura-itens-rodada-1.md),
[releitura-itens-verificadora.md](releitura-itens-verificadora.md) e
[releitura-itens-camada2-dependencia.md](releitura-itens-camada2-dependencia.md).
Método consolidado, em duas passagens, exploradora e verificadora:
[maquina-exploracao-reversa.md](maquina-exploracao-reversa.md).
Scripts reproduzíveis: [scripts/baixar_e_analisar.py](scripts/baixar_e_analisar.py)
e [scripts/segunda_leitura.py](scripts/segunda_leitura.py).
Resultados agregados: [resultados.json](resultados.json) e
[resultados-segunda-leitura.json](resultados-segunda-leitura.json).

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
- Licença: não declarada na API do figshare nas checagens de 20/12/2026,
  campo de licença nulo na API pública. Um espelho de terceiros afirma
  CC BY 4.0, mas isso conflita com a fonte primária e não basta para
  redistribuir. Por isso aqui só entra análise agregada com atribuição,
  sem redistribuir linhas, até confirmação do autor ou da página oficial.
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

### HAIID 2022, interações humano e IA. Parcialmente compatível. Lido na segunda leitura.

- Fonte: Vodrahalli, Daneshjou, Gerstenberg e Zou, AIES 2022,
  https://github.com/kailas-v/human-ai-interactions. Licença MIT.
- 35.670 interações de 1.125 participantes em 5 tarefas de classificação.
  Resposta antes e depois do conselho, fonte percebida (humano ou IA),
  acurácia declarada, confiança e utilidade. São interações, não pessoas.
- Arquivo baixado: haiid_dataset.csv, 8,8 MB, dentro de clone local de
  cerca de 35 MB com as tarefas. Fora do repo público.
- Leitura para o lab: em discordância inicial, conselho percebido como IA
  foi adotado em 47,27% contra 38,62% do humano, inclusive quando o
  conselho estava errado. Detalhe em [segunda-leitura.md](segunda-leitura.md).

### Song 2026, uso de chatbot e bem-estar. Parcialmente compatível. Lido na segunda leitura.

- Fonte: Song, Jianning, figshare, DOI 10.6084/m9.figshare.34829139.v1.
- Licença: não declarada na API do figshare na checagem de 20/12/2026,
  campo nulo, apesar de o mapa inicial dizer CC BY 4.0. Só agregado com
  atribuição aqui, sem redistribuir linhas.
- 519 estudantes universitários chineses, 54 itens numerados, 75 colunas
  com multiescolhas expandidas. Uso de chatbot, suporte social, solidão,
  autoeficácia e bem-estar.
- Arquivo baixado: planilha de 127 KB, fora do repo público.
- Leitura para o lab: uso anda com autoeficácia (r = 0,337) e suporte
  social (r = 0,311), e não anda com menos solidão quando saem os itens
  que contam a IA como companhia (r = -0,009).

### Losada et al. 2026, dependência, criatividade e autoeficácia. Parcialmente compatível. Lido na segunda leitura.

- Fonte: Losada Iglesias, Sainz De La Maza, Campo Carrasco e Delgado De
  Frutos, University of the Basque Country, Zenodo DOI 10.5281/zenodo.24830828.
  Licença CC BY 4.0 confirmada na API do Zenodo.
- 404 universitários de Ciências da Educação. Dependência de IA generativa,
  criatividade autopercibida, autoeficácia, resolução de problemas e
  frequência de uso, escala de 1 a 5.
- Arquivos baixados: CSV de 43 KB, SPSS, codebook e script R, total de
  cerca de 187 KB, fora do repo público.
- Leitura para o lab: dependência anda com frequência de uso (r = 0,548) e
  quase não anda com criatividade (r = 0,074), autoeficácia (r = 0,032) ou
  resolução de problemas (r = 0,016) na conta bivariada simples.

### PISA 2025, pacote de replicação. Parcialmente compatível. Derivados lidos, microdados bloqueados por formulário.

- Fonte: Lounkaew, Thammasat University, Zenodo DOI 10.5281/zenodo.23690572.
- Correção ao mapa inicial: o zip do Zenodo, 3,2 MB e 119 arquivos, não
  contém microdados de estudantes. Contém código MIT e resultados
  derivados CC BY 4.0. Os microdados são da OECD e exigem formulário com
  instituição, contato e projeto, sob termos que proíbem redistribuir.
  Formulário não preenchido.
- Nos derivados: amostra B de 156.321 estudantes de 15 anos, 21.037
  escolas, 76 sistemas. Finalidade de uso do chatbot ao menos mensal:
  aprender 69,50%, pesquisar 59,55%, redigir 56,20%, resumir 55,36%.
- Leitura para o lab: finalidade separa sinais opostos. Aprender e
  pesquisar andam com mais transferência e menos desengajamento nos
  modelos do pacote, resumir e redigir andam no sentido contrário.
  Detalhe em [segunda-leitura.md](segunda-leitura.md).

## Verificadas na fonte, ainda não baixadas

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

Reavaliados no mapa integrado, detalhe em estado-asie.json. A próxima ação
é escolhida por valor ao conhecimento e à execução, com regra de parada:
investigação para quando a distinção muda uma decisão prática.

1. Construir o instrumento do lab com as sete dimensões do mapa integrado:
   finalidade por tarefa, verificação mediada por IA, calibração, vínculo
   separado, suporte humano e posição, episódio de discordância e medida
   comportamental curta.
2. INV-1 mínima em paralelo: famílias de itens de dependência e offloading
   em Liu, Losada e Shi, só até decidir quais perguntas de vínculo entram
   separadas no questionário.
3. Auditoria de proveniência da base Liu.
4. Decidir o formulário OECD para microdados do PISA, confirmar licenças
   de Liu e Song com os autores e avisar o Ada Lovelace Institute do uso.
