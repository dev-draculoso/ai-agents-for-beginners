# Prova — Módulo 01: Introdução a agentes de IA

Lição: [01-intro-to-ai-agents/README.md](../../01-intro-to-ai-agents/README.md)
Notebook: [01-python-agent-framework.ipynb](../../01-intro-to-ai-agents/code_samples/01-python-agent-framework.ipynb)

---

## Parte A — Conceitos (30 pts, 5 pts cada)

Justifique cada resposta em 1–2 frases. Sem justificativa, vale metade.

**A1.** Qual frase descreve melhor a diferença entre um LLM "puro" e um agente de IA?
- a) O agente usa um modelo maior
- b) O agente tem acesso a ferramentas e conhecimento para agir no ambiente, não apenas gerar texto
- c) O agente nunca erra porque segue regras
- d) O agente não precisa de prompt

**A2.** No agente de viagens, classifique cada item como **ambiente**, **sensor** ou **atuador**:
1. Consultar o preço atual de um voo
2. A plataforma de reservas
3. Cancelar uma reserva de hotel
4. Verificar se há quartos disponíveis

**A3.** Um sistema encaminha todo e-mail que contém a palavra "reclamação" para o SAC. Não guarda histórico nem planeja. Que tipo de agente é esse? E por que **não** é um agente baseado em modelo (*model-based reflex*)?

**A4.** Qual é a diferença entre um agente **baseado em objetivo** e um **baseado em utilidade**? Use um exemplo seu (não o da lição).

**A5.** Verdadeiro ou falso: um sistema hierárquico e um sistema multiagente são a mesma coisa. Justifique.

**A6.** O que define quais ferramentas um agente pode usar, segundo a lição? Cite os dois fatores.

---

## Parte B — Aplicação (40 pts, 10 pts cada)

**B1. Usar ou não usar agente?** Para cada caso, diga se um agente de IA faz sentido e justifique com os critérios da lição (problema aberto, múltiplas etapas, melhoria ao longo do tempo):
1. Converter um CSV de vendas em JSON todo dia às 8h
2. Um assistente que recebe "organize minha mudança para Lisboa em março" e precisa pesquisar voos, apartamentos e documentos
3. Classificar a sentença de um comentário como positiva/negativa
4. Um suporte técnico que resolve problemas de rede consultando logs, testando hipóteses e pedindo informações ao usuário

**B2. Classificação.** Para cada sistema, diga o tipo de agente mais adequado e por quê:
1. Um termostato que liga o ar quando passa de 26 °C
2. Um robô aspirador que mantém um mapa da casa e atualiza quando um móvel muda de lugar
3. Um sistema de recomendação de músicas que ajusta sugestões com base nos "pulei" e "curti"
4. Leilão em que vários agentes de empresas diferentes disputam espaços publicitários

**B3. Projeto.** Esboce um agente para uma clínica veterinária que agenda consultas. Defina: ambiente, 2 sensores, 2 atuadores, 3 ferramentas (nome + o que fazem), memória de curto e longo prazo, e **uma ação que o agente NÃO deveria poder fazer sozinho** (e por quê).

**B4. Crítica.** Um colega diz: "Vou criar um agente para tudo no meu sistema, assim fica mais inteligente." Escreva um contra-argumento técnico em 4–6 linhas (custo, previsibilidade, latência, depuração…).

---

## Parte C — Prática (30 pts)

**C1. Leitura de código (10 pts).** No notebook da lição:
1. Por que a docstring de `get_destinations()` importa para o funcionamento do agente?
2. O que muda entre `await agent.run(...)` e `agent.run(..., stream=True)` do ponto de vista do usuário?
3. As instruções do agente dizem para "usar a ferramenta get_destinations". O modelo é **obrigado** a chamá-la? Explique.

**C2. Desafio com testes (20 pts).** Implemente as funções em [`desafio.py`](./desafio.py) e rode:

```bash
python -m pytest avaliacoes/modulo-01 -v
```

Não altere `test_desafio.py`. Os testes não precisam de Azure. Na correção, além dos testes, avalio se seu código reflete os conceitos (sensor só lê, atuador muda o ambiente, utilidade compara opções).

**C3. Extra (opcional, sem pontos, mas conta na leitura de domínio).** No exercício `estudo/modulo01_agente_viagem.py` (ou no notebook, se tiver Azure), adicione uma segunda ferramenta `get_weather(city: str) -> str` (pode retornar dados fixos) e faça o agente recomendar um destino considerando o clima. Cole a pergunta, a resposta do agente e explique se ele chamou as duas ferramentas.
