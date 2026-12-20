# Correção: prova da Parte 1 (20/12/2026)

**Nota: 66,5 / 100**: entendimento parcial. Revisar os pontos abaixo e fazer a prova de recuperação.

| Parte | Nota |
|-------|------|
| A. Conceitos | 21,5 / 30 |
| B. Aplicação | 28 / 40 |
| C. Leitura do agente | 17 / 30 |

## Parte A

| Questão | Nota | Comentário |
|---------|------|-----------|
| A1 | 4,5/5 | Alternativa certa. Na justificativa, quem tem ambiente e ferramentas é o **agente**, não o modelo. |
| A2 | 5/5 | Tudo certo, e a justificativa está boa: sensor lê, atuador mexe. |
| A3 | 2,5/5 | Reflexo simples, certo. O motivo está errado: o baseado em modelo **mantém um estado interno do mundo** (histórico) e o atualiza. O próprio enunciado dava a pista: "não guarda histórico". |
| A4 | 3,5/5 | Boa ideia de "critérios do que é bom". No exemplo, o de utilidade só confere o resultado depois. Ele deveria **escolher entre opções** pela nota: horário, lista ou texto com maior chance de entrega. |
| A5 | 5/5 | Falso, com a justificativa certa. |
| A6 | 1/5 | Os dois fatores são (1) o **ambiente** em que o agente roda e (2) o que o **desenvolvedor escolheu** dar a ele. |

## Parte B

| Questão | Nota | Comentário |
|---------|------|-----------|
| B1 | 5/10 | Item 1 certo e justificado. Itens 2 e 4 certos, sem justificativa. Item 3 errado: classificar sentimento é **uma única chamada** ao modelo, sem várias etapas nem ferramentas; não precisa de agente. |
| B2 | 8/10 | Itens 1, 2 e 3 certos. Item 4: vários agentes de empresas diferentes competindo formam um **sistema multiagente (competitivo)**. Cada um pode até usar utilidade, mas o sistema é multiagente. |
| B3 | 6/10 | Ambiente, atuadores, memória e a regra da assinatura estão bons, e as ferramentas são coerentes. Mas o agente pedido **agenda consultas**: faltaram sensor de horários livres e atuador de marcar ou remarcar consulta. Você desenhou um agente de internação e alta. |
| B4 | 9/10 | Resposta forte: começa pela dor, cita passos fixos, custo, lentidão e o erro de pôr agente em cima de processo quebrado. Faltou **previsibilidade**: o agente pode agir diferente com a mesma entrada. |

## Parte C

| Questão | Nota | Comentário |
|---------|------|-----------|
| C1.1 | 1/3,3 | A docstring **não** limita as respostas; quem limita é a lista que a função retorna. A docstring é a **descrição** que o modelo lê para saber o que a ferramenta faz e quando chamá-la. |
| C1.2 | 0/3,3 | `stream=True` não busca mais informação. Ele só **mostra a resposta aos poucos**, palavra por palavra, enquanto ela é gerada. A resposta é a mesma. |
| C1.3 | 1/3,4 | O raciocínio sobre alucinação está bom, mas a conclusão está errada: o modelo **não é obrigado**. As instruções aumentam a chance, mas é ele quem decide. É justamente por isso que existe o risco que você descreveu. |
| C2 | 15/20 | A sequência está certa: usuário, modelo decide, código executa a ferramenta, resultado volta, modelo responde. Faltou dizer **o que o modelo sabe da ferramenta**: só o nome, os parâmetros e a docstring. O raciocínio do `approval_mode` para pagamento está certo; os valores reais são `never_require` e `always_require`, não true/false. |

## Pontos fortes

- Julgamento prático: quando usar agente (B4) e quando exigir aprovação (C2, B3).
- Sensor e atuador estão bem fixados (A2).

## Pontos a revisar

1. O que a docstring faz (o modelo só vê a descrição da ferramenta).
2. O que `stream=True` muda (só a forma de entregar).
3. O modelo decide; as instruções não obrigam.
4. Baseado em modelo = estado interno do mundo.
5. Os dois fatores que definem as ferramentas (A6).
6. Tarefa de uma etapa só não precisa de agente (B1.3).
7. Multiagente competitivo (B2.4).

# Recuperação (20/12/2026)

**Nota: 77 / 100** (61 antes de refazer a R2)

| Questão | Nota | Comentário |
|---------|------|-----------|
| R1 | 16/20 | Baseado em modelo, certo, e "guarda histórico" é a diferença. Mas o reflexo simples não tem "janela pequena": ele **não guarda estado nenhum**, só aplica a regra. |
| R2 | 16/20 | Em branco na primeira vez; refeita depois da explicação: ambiente (o sistema de RH) e o que o desenvolvedor libera (ver salários sim, desligar colaborador não). Certa, com ajuda. |
| R3 | 12/20 | As conclusões estão certas. Na (a), o motivo está errado: tradução **não** é dicionário com if/else, porque o sentido depende do contexto. Ela não pede agente por ser **uma chamada só** ao modelo, sem ferramentas. O método das 3 perguntas não foi aplicado. |
| R4 | 15/20 | Nome e docstring genéricos, certo; sem garantia, confirmar nos logs, certo. Faltaram a proposta concreta de nome e docstring e o parâmetro `x`, que também é genérico. |
| R5 | 18/20 | Multiagente e hierárquico, certos, e a diferença está bem explicada. No caso (a), os robôs **competem**, não se retroalimentam. |
