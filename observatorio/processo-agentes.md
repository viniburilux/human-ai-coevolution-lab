# Processo dos agentes, rodada de descobertas 1

Registro de como a rodada de 20/12/2026 foi investigada, para a próxima
rodada continuar sem reconstruir o caminho. Papéis distintos, como no
desenho de agentes por função: proponente, crítico refutador,
compatibilidade e integração. Scripts e JSON agregados no repositório,
dados brutos fora dele.

## Quem fez o quê

Proponente de relações novas: quadrantes e subgrupos em Liu, Shi, HAIID por
participante, Song, Losada por item e Ada por módulo. Script
scripts/descobertas1_proponente.py, resultados em
resultados-descobertas1-proponente.json.

Crítico refutador: para cada achado já publicado, explicação alternativa
mais forte e teste que separa as explicações, correlações parciais, recortes,
por participante contra por interação, especificações dos derivados PISA.
Script scripts/descobertas1_critico.py, resultados em
resultados-descobertas1-critico.json.

Compatibilidade: matriz de cruzamentos entre bases com classificação direta,
parcial, contextual ou inviável, investigações sem dado novo, dimensões bem
cobertas, mal medidas e ausentes, e a pergunta da fragmentação. Texto em
compatibilidade.md.

Integrador: síntese em descobertas-rodada-1.md, estado ASIE em
estado-asie.json, mapa atualizado e publicação verificada.

## Achados exclusivos de cada papel

Só o proponente viu: quadrante dependência alta com julgamento alto sendo o
mais letrado no Liu; calibração separando destinos de offloading alto no
Shi; sessão do HAIID não ensinando a resistir; uso alto com suporte baixo
sendo o grupo mais solitário no Song; item de imersão andando com
criatividade no Losada; experiência aumentando preocupação para quem é alvo
no Ada; e o alerta de proveniência do discernimento de notícias do Liu.

Só o crítico viu: o r = 0,116 do Liu zerando com controles de uso e
letramento; o sinal do Shi sendo teto na média das ondas e simétrico no
defasado; HAIID sem art perdendo significância por participante; solidão do
Song invertendo sob controle de suporte; nulo do Losada sobrevivendo ao
piso de escala; e o contraste de finalidade do PISA desabando com
conhecimento prévio nos derivados.

Só a compatibilidade viu: a classificação de cada cruzamento e o trio
julgamento declarado, resistência a conselho e transferência como três
coisas diferentes com o mesmo nome de autonomia.

## Achados comuns, convergência independente

Calibração como moderador apareceu no proponente, Shi e HAIID, e na
compatibilidade, Shi com HAIID. Separar tipos de vínculo apareceu no
proponente, itens do Losada, e na compatibilidade, famílias de itens em
Liu, Losada e Shi. Suporte humano como moderador apareceu no proponente e
no crítico, por caminhos diferentes no Song. Método separando sinais,
autorrelato positivo contra desempenho negativo, apareceu no crítico e na
compatibilidade.

## Conclusões que mudaram após a crítica

Dependência e julgamento sobem juntos no Liu: de achado para artefato de
engajamento, uso mais letramento. Finalidade no PISA: de sinais opostos
para marcador de seleção e contraste condicional, causa não demonstrada.
HAIID: de efeito geral do rótulo IA para efeito forte em algumas tarefas,
ausente em sarcasm, indecidível em dermatology. Shi: de delegar anda com
acertar menos para seleção mais associação residual, causalidade dentro da
pessoa indecidível. Song e Losada sobreviveram nas associações, com direção
causal indecidível no Song e cauda extrema não testada no Losada.

## Fontes e variáveis ignoradas ou não executáveis

Finalidade fina no Liu, itens grossos demais. Plataforma companheira no
Song, rótulo não é vínculo. Volatilidade de offloading no Shi, sem sinal.
Itens de offloading do Shi sem rótulo no arquivo. Fonte real contra
percebida no HAIID, inexistente. Módulos do Ada sem pergunta de experiência.
Finalidade e tarefa no Losada, inexistentes. Microdados PISA, formulário
OECD não preenchido. Talking Surveys, não baixado. Bases mapeadas e ainda
não conferidas: Dhammapeera, Luo e Zhang, Pinho, Mendeley scaffolding, TIC
Educação Brasil, Pew.

## Continuidade

Estado completo em estado-asie.json: perguntas abertas, hipóteses com tipo
epistêmico, contradições, desconhecidos e fronteira pontuada de próximas
investigações. A próxima rodada começa pela investigação escolhida no
scoring, sem reler tudo de novo.
