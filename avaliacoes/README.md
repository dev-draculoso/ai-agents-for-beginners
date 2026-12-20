# Avaliações por módulo

Uma prova para cada lição do curso (00 a 18). O objetivo é medir se você **entendeu e sabe aplicar** o conteúdo, não se decorou o texto.

## Como funciona

1. Estude a lição (README + notebook em `code_samples/`).
2. Abra `avaliacoes/modulo-XX/prova.md` e responda **sem consultar o material** na Parte A. Nas Partes B e C, consultar a lição é permitido, mas não copie trechos: explique com suas palavras.
3. Escreva suas respostas em `avaliacoes/modulo-XX/respostas.md`.
4. Se o módulo tiver desafio de código (`desafio.py`), implemente e rode os testes:

   ```bash
   python -m pytest avaliacoes/modulo-01 -v
   ```

5. Me envie as respostas na conversa (ou diga "corrija o módulo XX"). Eu corrijo, dou a nota e digo **exatamente** onde você errou ou ficou raso.

O gabarito **não fica no repositório** de propósito: se estiver aqui, a tentação de olhar acaba com o valor da prova.

## Estrutura de cada prova (100 pontos)

| Parte | O que mede | Peso |
|-------|-----------|------|
| A. Conceitos | Múltipla escolha e verdadeiro/falso, com justificativa obrigatória | 30 |
| B. Aplicação | Cenários reais: você decide, projeta ou diagnostica | 40 |
| C. Prática | Ler/escrever código ou desafio com testes automáticos | 30 |

Questão de múltipla escolha **sem justificativa vale metade**, mesmo certa. Acertar por chute não prova nada.

## Critérios de correção (o que "sincera" significa aqui)

- **Resposta vaga é resposta errada.** "O agente usa ferramentas para fazer coisas" não explica nada.
- **Correto mas incompleto** recebe nota parcial, com o que faltou apontado.
- **Termos usados errado** (ex.: chamar *memória* de *contexto*) perdem pontos mesmo se a ideia geral estiver certa.
- Testes passando não garantem nota máxima: o código também é avaliado por clareza e por fazer o que a questão pede.
- Notas não são arredondadas para cima.

## Escala

| Nota | Leitura | Próximo passo |
|------|---------|---------------|
| 90–100 | Domínio | Siga para a próxima lição |
| 75–89 | Bom, com lacunas | Revise os pontos apontados e siga |
| 60–74 | Entendimento parcial | Refaça a lição e as questões erradas antes de seguir |
| < 60 | Não consolidado | Refaça a lição inteira; nova prova com questões diferentes |

As provas dos módulos seguintes são criadas à medida que você avança, baseadas no conteúdo atual de cada lição. Acompanhe suas notas em [PROGRESSO.md](./PROGRESSO.md).
