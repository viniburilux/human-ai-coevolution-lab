# Protocolo v1: Laboratório Público de Coevolução Humano-IA

Status: rascunho público para crítica. Piloto ainda não iniciado.

Este protocolo é a Fase 2 do laboratório, a intervenção guiada. A porta de entrada é a Fase 0, o [prompt espelho](../prompts/00-prompt-espelho.md), e a Fase 1 compara IAs. Ver [fases](fases.md) para a evolução completa e a narrativa de ambição.

## Objetivo

Investigar se interações estruturadas entre humanos e sistemas de IA produzem mudanças mensuráveis em capacidades, e quais mecanismos de interação produzem quais padrões de desenvolvimento, transferência e autonomia.

## Duas modalidades

### Modalidade 1: participação sem histórico

Baixa barreira de entrada. Questionário inicial curto, desafios guiados, prompts experimentais rodados na IA que a pessoa já usa, avaliação de resultados. Nenhum histórico pessoal é solicitado. Para não depender de a pessoa inventar um problema do zero, o piloto oferece uma [tabela de problemas prontos](../desafios/00-tabela-de-problemas.md): ela escolhe, preenche os colchetes com o caso dela e começa. Problema próprio continua valendo.

### Modalidade 2: pesquisa longitudinal com histórico

Participação aprofundada e voluntária. Importação consciente de conversas selecionadas pela própria pessoa, processamento em ambiente seguro, remoção de identificadores e segredos, direito de exclusão a qualquer momento. Remover nomes não torna um histórico anônimo, por isso a coleta é mínima e separada por consentimento específico.

## Desenho temporal

- **T0 Baseline.** Capacidade inicial, confiança e estratégia, sem IA.
- **Intervenção.** Prompt experimental ou condição de comparação ativa.
- **T1 Pós-intervenção.** Desempenho assistido e independente.
- **T2 Transferência.** Problema novo, outro domínio, sem assistência.
- **T3 Retenção.** Nova avaliação após intervalo de dias.

## Grupos

Grupo A recebe intervenção experimental. Grupo B recebe comparação ativa sem o mecanismo específico. Avaliadores analisam resultados sem saber o grupo, sempre que possível. Diferentes IAs são bem-vindas: isso ajuda a separar o que é específico de uma ferramenta do que é mecanismo geral de colaboração.

## Dimensões medidas

| Dimensão | O que medimos |
|---|---|
| Performance assistida | O que a pessoa faz com IA |
| Aprendizagem | O que faz depois da interação |
| Transferência | O que aplica em outro problema |
| Autonomia | O que faz sem IA |

Melhorar durante a interação não significa desenvolver capacidade própria. Por isso as quatro dimensões são separadas.

## Métricas candidatas

Tempo de resolução, qualidade avaliada por rubrica cega, estratégia declarada, confiança calibrada, detecção de erros da IA, rejeições e correções feitas pela pessoa, retenção em T3, transferência em T2.

## Consentimento, privacidade e ética

- Participação voluntária, com explicação clara antes de qualquer atividade.
- Nenhuma coleta automática. A pessoa decide o que compartilhar.
- Dados de terceiros nunca devem ser enviados.
- Capacidades são hipóteses revisáveis, nunca identidades definitivas. A pessoa pode contestar qualquer interpretação.
- Antes de coleta experimental formal com publicação de resultados sobre participantes, estruturar a aprovação ética aplicável.

## Piloto

Primeira versão: 5 a 6 prompts experimentais, 3 desafios de avaliação, registro simples de respostas, suporte a diferentes IAs, relatório comparando desempenho inicial e final. Piloto com 20 a 30 participantes serve para aprender sobre o desenho, não para provar generalização.
