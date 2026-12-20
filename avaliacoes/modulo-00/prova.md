# Prova — Módulo 00: Configuração do curso

Lição: [00-course-setup/README.md](../../00-course-setup/README.md)

Esta lição parece "só instalação", mas quase todo problema que você terá nas próximas lições vem daqui (autenticação, kernel errado, endpoint errado). A prova cobra se você sabe **diagnosticar**, não só seguir passos.

---

## Parte A — Conceitos (30 pts, 5 pts cada)

Justifique cada resposta em 1–2 frases. Sem justificativa, vale metade.

**A1.** Nos notebooks `*-python-agent-framework.ipynb`, onde a função Python decorada com `@tool` é executada?
- a) Nos servidores da Microsoft Foundry, depois que `as_agent()` publica o agente
- b) No kernel Jupyter da sua máquina (ou Codespace)
- c) Dentro do modelo de linguagem
- d) No Azure AI Search

**A2.** Verdadeiro ou falso: chamar `provider.as_agent(...)` cria um agente hospedado que aparece no portal da Foundry.

**A3.** Os notebooks usam `AzureCliCredential`. Qual a consequência prática disso?
- a) Você precisa colocar uma API key do modelo no `.env`
- b) A identidade usada é a da conta logada no VS Code
- c) A identidade usada é a que você escolheu com `az login` no ambiente onde o kernel roda
- d) Qualquer identidade disponível na máquina é usada, na ordem que o SDK preferir

**A4.** Quais são as **duas** variáveis obrigatórias do `.env` para a maioria das lições, e de onde vem cada uma no portal?

**A5.** Verdadeiro ou falso: se `az account get-access-token --resource https://ai.azure.com` retorna um timestamp, está provado que você tem permissão para usar o projeto.

**A6.** Por que o curso recomenda um ambiente virtual (`venv`) com Python 3.12+ em vez de instalar os pacotes no Python do sistema? Dê dois motivos concretos.

---

## Parte B — Aplicação e diagnóstico (40 pts, 10 pts cada)

**B1.** Você rodou `az login` no terminal, o comando de token funciona, mas o notebook no VS Code falha dizendo que não consegue obter o token. Liste, em ordem, o que você verificaria e por quê.

**B2.** A célula de preflight passa ("Foundry token acquired"), mas a primeira chamada ao agente retorna **403 PermissionDenied**. Qual a causa mais provável, o que você pediria a quem administra o projeto, e qual dado seu precisaria informar (e qual dado **não** serve)?

**B3.** Um colega diz: "Fiz uma chamada direta ao Azure OpenAI com o mesmo modelo e funcionou, então meu acesso à Foundry está ok." Ele está certo? Explique.

**B4.** Você trocou o `AZURE_AI_PROJECT_ENDPOINT` no `.env`, mas o notebook continua usando o valor antigo. Cite duas causas possíveis e como resolver cada uma.

---

## Parte C — Prática (30 pts)

**C1. (15 pts)** Abra [course_auth.py](../../course_auth.py) e responda:
1. Quais erros a função `foundry_preflight()` detecta **antes** de falar com o Azure?
2. O endpoint `https://minha-conta.openai.azure.com/` passaria na validação? Por quê?
3. Por que o código baixa o nível de log de `azure.identity` temporariamente? (dica: leia o comentário)
4. O que a função **não** consegue verificar, segundo a própria docstring?

**C2. (15 pts)** Faça o setup de verdade e cole em `respostas.md` a **saída** (não o token!) de:

```bash
python --version
pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
```

E o resultado da primeira célula do notebook da lição 01. Se você **não tem** assinatura Azure, diga isso: a correção vai considerar e indicar um caminho alternativo (Foundry Local, lição 17). Não ganhe pontos inventando saída.

> ⚠️ Nunca cole tokens, tenant ID, subscription ID ou e-mail nas respostas.
