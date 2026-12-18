# Mecanismos de coordenação cognitiva

Resumo honesto de mecanismos investigados em um acervo longitudinal de interação humano-IA. Nem todos pertencem à mesma categoria, e nenhum deve ser tratado como validado sem teste controlado.

| Mecanismo | Natureza | Função candidata | Status |
|---|---|---|---|
| Checkpoint | Estrutura de estado | Preservar estado recuperável de um processo | Implementação parcial, documento versionado |
| Handoff | Protocolo de transferência | Transferir contexto e permitir retomada por outro executor | O mais formalizado, com schema e template |
| PFI | Protocolo de entrada | Estruturar entradas densas e coerentes para modelos | Conceitual, sem código executável |
| ISRL | Protocolo experimental | Iteração e refinamento semântico entre modelos | Especificado, pouco usado |
| CMAF | Falha, não mecanismo positivo | Perda de atribuição entre modelos em sistemas compostos | Taxonomia de vulnerabilidade |
| CMOTP | Protocolo experimental | Triangulação de convergências e divergências entre modelos | Protocolo em texto, execução manual |

## O que parece generalizar

Briefing autossuficiente, pacote de estado com proveniência, schema de handoff, triangulação com logs, registro de rejeições e correções.

## O que não generaliza ainda

Arquitetura unificada de seis peças como fato, convergência entre modelos como prova de verdade, qualquer alegação sem controle, logs primários e replicação externa.

## Famílias funcionais

1. Continuidade: checkpoint e handoff preservam e transferem estado.
2. Coordenação semântica: PFI, ISRL e CMOTP condicionam, refinam e comparam interpretações.
3. Observabilidade: CMAF identifica quando a colaboração perde rastreabilidade.

Continuidade de execução não é continuidade de aprendizagem. Essa diferença está no centro deste laboratório.
