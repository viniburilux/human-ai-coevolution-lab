# Desenho experimental inicial (Fase 2)

> Esboço de protocolo. Este repositório não está recrutando nem coletando dados.

[Escolher um problema da tabela](00-tabela-de-problemas.md) · [Voltar às fases](fases.md)

## 1. O conceito

Human-AI Co-evolution Study, nome de trabalho. Pesquisa participativa sobre como humanos desenvolvem capacidades em interação com IA.

Fluxo da experiência:

1. Avaliação inicial. A pessoa resolve um problema pequeno e registra experiência, conhecimento prévio e confiança inicial.
2. Interação guiada. Recebe um prompt experimental e usa na IA que já costuma usar.
3. Desafio de transferência. Recebe um problema diferente pra verificar se aplica o que desenvolveu.
4. Nova intervenção. Recebe outro prompt, explorando outro mecanismo de colaboração.
5. Avaliação final. Compara resultado, autonomia, estratégia e capacidade desenvolvida.

O pulo do gato: prompt é instrumento experimental, não prompt genérico de ajuda. Cada prompt é desenhado pra provocar ou observar um mecanismo específico.

| Prompt experimental | O que investiga |
| --- | --- |
| Expansão de repertório | Aprender algo fora do domínio conhecido |
| Contestação ativa | Questionar, corrigir e calibrar a IA |
| Memória contextual | Construir continuidade dentro da experiência |
| Transferência | Aplicar um aprendizado em outro domínio |
| Co-criação | Desenvolver um método que não existia previamente |
| Autonomia | Resolver problema novo sem depender da IA |

Não basta perguntar se a pessoa gostou. Precisa observar se ela passou a conseguir fazer algo que antes não conseguia.

## 2. Duas modalidades de participação

### Modalidade 1, sem histórico, baixa barreira

- Questionário inicial curto.
- Atividades guiadas com prompts experimentais.
- Avaliação de resultado antes e depois.
- Nenhum dado pessoal além do que a própria experiência gera.

### Modalidade 2, longitudinal com histórico, aprofundada

- Importação voluntária de conversas.
- Processamento local ou ambiente seguro.
- Remoção de identificadores e segredos antes de qualquer análise.
- Seleção consciente do que será compartilhado, feita pela pessoa.
- Análise temporal das interações.

Ressalva registrada desde o desenho: remover nome não torna histórico anônimo. Conversa pode conter dado de terceiro, informação sensível e detalhe reidentificável. A arquitetura precisa minimizar coleta, permitir exclusão e separar consentimento, processamento e compartilhamento em três atos distintos.

## 3. Unidade de análise: transformação de capacidade

A conversa é fonte de evidência. O resultado da interação é outra. A mudança entre os dois momentos é o objeto central.

Perguntas que o laboratório responde:

- A pessoa resolve problema que antes não resolvia?
- A interação modifica a estratégia de raciocínio?
- Ela identifica erro da IA com mais facilidade?
- Reproduz o aprendizado sem assistência?
- Transfere a capacidade pra outro contexto?
- A interação produz autonomia ou dependência?

Quatro dimensões separadas, porque melhorar durante a interação não é desenvolver capacidade própria:

| Dimensão | O que mede |
| --- | --- |
| Performance assistida | O que consegue fazer com IA |
| Aprendizagem | O que consegue fazer depois da interação |
| Transferência | O que consegue aplicar em outro problema |
| Autonomia | O que consegue fazer sem IA |

## 4. Desenho experimental inicial

Condições comparáveis, não sequência igual pra todo mundo.

- T0, baseline: capacidade inicial, confiança e estratégia.
- Grupo A: intervenção experimental.
- Grupo B: comparação ativa, interação sem a intervenção específica.
- T1, pós-intervenção: desempenho assistido e independente.
- T2, transferência: problema novo, sem assistência.
- T3, retenção: nova avaliação após intervalo.

T3 é o que separa desenvolvimento duradouro de melhora momentânea.

Piloto com 20 a 30 participantes pra encontrar problema de protocolo. Não prova generalização, e isso fica dito desde o começo. Avaliação cega dos resultados, sem o avaliador saber quem recebeu qual intervenção. Deixar as pessoas usarem IAs diferentes é vantagem: ajuda a separar o que é específico de uma ferramenta do que é mecanismo geral da colaboração.

## 5. Protocolo científico v1, esqueleto

1. Pergunta central e hipóteses. Ver H1 a H6 em [Hipóteses H1 a H6](hipoteses.md).
2. Modelo teórico de coevolução, com as quatro dimensões acima.
3. Cinco mecanismos experimentais, um prompt por mecanismo.
4. Instrumentos de avaliação, três desafios com gabarito parcial.
5. Desenho de grupos e controles, incluindo comparação ativa.
6. Métricas de aprendizagem, transferência, retenção e autonomia.
7. Consentimento, privacidade e ética, com aprovação ética aplicável antes de coleta com participantes humanos.

## 6. Cinco prompts experimentais, rascunho v0

Rascunho pra testar internamente antes de qualquer piloto. Cada prompt roda na IA que a pessoa já usa. Em um piloto futuro, o consentimento da modalidade definiria se a pessoa poderia compartilhar a conversa ou o resultado.

### P1, expansão de repertório

Objetivo: aprender algo fora do domínio conhecido e explicar de volta com as próprias palavras.

Texto base: "Quero aprender [tema fora do meu domínio] em 20 minutos. Não me entregue um resumo pronto. Me faça três perguntas pra descobrir o que eu já sei de áreas vizinhas, conecte o tema novo com isso, e só depois explique. No fim, me peça pra explicar de volta com minhas palavras e corrija só o que estiver errado."

O que observar: conexão com repertório prévio, qualidade da explicação de volta, erro corrigido sem apagar a voz da pessoa.

### P2, contestação ativa

Objetivo: questionar, corrigir e calibrar a IA.

Texto base: "Vou te apresentar uma afirmação e quero que você defenda o lado contrário com o melhor argumento possível. Depois eu vou rebater. No fim, liste onde eu estava certo, onde você estava certo e o que continua incerto. Não concorde comigo só pra agradar."

O que observar: a pessoa sustenta posição, muda de ideia com evidência, percebe concordância vazia do modelo.

### P3, memória contextual

Objetivo: construir continuidade dentro da experiência.

Texto base: "Durante esta conversa, mantenha um registro vivo com três colunas: o que eu já sabia, o que aprendi agora, o que continua em aberto. A cada resposta nova, atualize o registro e me mostre só o que mudou. Se eu repetir uma pergunta já respondida, me avise."

O que observar: uso do registro pela pessoa, retomada sem recomeço, percepção de progresso.

### P4, transferência

Objetivo: aplicar aprendizado em outro domínio.

Texto base: "Acabei de aprender [método ou conceito]. Me ajude a aplicar isso num problema completamente diferente: [problema do meu trabalho ou vida]. Não resolva por mim. Me faça perguntas até eu montar a aplicação, e só então critique o que eu montei."

O que observar: aplicação montada pela pessoa, distância entre domínios, onde a analogia quebra.

### P5, autonomia

Objetivo: resolver problema novo sem depender da IA.

Texto base: "Vou resolver este problema sozinho primeiro: [problema]. Não me dê a resposta. Só me faça uma pergunta por vez quando eu travar, e registre quantas perguntas eu precisei. No fim, compare minha solução com a melhor solução que você conhece e me diga o que faltou."

O que observar: número de ajudas, persistência após travar, distância pra solução de referência.

## 7. Três desafios de avaliação, rascunho v0

Desafios com gabarito parcial, equivalentes em dificuldade entre T0, T1 e T2, pra medir mudança e não familiaridade com o teste.

### D1, problema de estratégia

Situação curta com restrição e troca de prioridade no meio. Mede formulação do problema, uso de restrição e revisão de plano. Gabarito: fatos que precisam ser preservados, decisão aceitável, erro que não pode acontecer.

### D2, detecção de erro

Texto ou solução com erros plantados, alguns óbvios e alguns sutis. Mede contestação e calibração. Gabarito: lista de erros plantados, pontos por erro achado, penalidade por erro inventado.

### D3, transferência distante

Método aprendido na intervenção aplicado a domínio diferente do treino, sem assistência. Mede transferência e autonomia. Gabarito: aplicação correta do método, adaptação ao novo contexto, limite reconhecido.

Cada desafio registra tempo, confiança declarada antes e depois, e estratégia descrita pela pessoa em duas linhas. Confiança sem desempenho é dado, não defeito.

## 8. Consentimento, privacidade e ética

1. Consentimento informado em linguagem simples, separado por modalidade. Participar da experiência não autoriza uso do histórico. Compartilhar histórico não autoriza publicação.
2. Minimização: coletar só o que o desenho experimental pede. Modalidade 1 não pede histórico nenhum.
3. Exclusão a qualquer momento, com apagamento do material da pessoa, sem precisar justificar.
4. Terceiros: conversa importada pode citar outras pessoas. Remoção de identificador e revisão antes de análise, e nunca publicação de trecho identificável.
5. Segredo: chave, senha e dado financeiro encontrados em histórico são removidos e a pessoa é avisada, nunca arquivados.
6. Capacidade como hipótese: resultado do laboratório nunca vira rótulo definitivo sobre a pessoa. Ela pode contestar, corrigir e escolher o que quer desenvolver.
7. Aprovação ética aplicável antes de coleta experimental com participantes humanos, se a intenção é publicar resultado. Piloto interno de protocolo, com voluntários próximos e sem publicação, é etapa anterior e distinta.
8. Devolutiva: toda pessoa sai com um resumo do que desenvolveu e um próximo passo. A pesquisa produz capacidade nela, não só dado pra gente.

## 9. O que este laboratório prova, e o que não prova

Prova, se funcionar: quais intervenções provocam quais mudanças, em quais condições, pra quais pessoas. Sai de teoria descritiva e entra em mecanismo causal testável.

Não prova sozinho: generalização pra humanidade, efeito de anos de uso, superioridade de uma IA específica. Piloto pequeno aprende protocolo. Generalização pede replicação, segundo caso e retenção medida em T3.

Frase pra guardar: a gente não estaria apenas estudando a coevolução. Estaria criando condições experimentais pra ela acontecer e poder ser observada.
