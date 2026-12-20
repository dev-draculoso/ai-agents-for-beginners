"""Exercício do Módulo 01: monte o TravelAgent da lição no seu modelo local.

Complete os TODOs. Use o notebook da lição 01 como referência, mas escreva
o código você mesmo. Se travar, pergunte antes de olhar uma solução pronta.

Uso (na raiz do curso, com a venv ativa):
    python estudo/modulo01_agente_viagem.py --cpu

Digite perguntas para o agente. Ele responde em streaming (palavra por palavra)
e avisa quando usa a ferramenta. Digite "sair" para terminar.

Experimente mudar e rodar de novo:
- a lista de destinos em get_destinations();
- a docstring da ferramenta (o modelo só sabe o que ela faz por ali);
- as instruções do agente;
- tirar tools=[...] e ver se ele passa a inventar destinos.
"""

import argparse
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verificar_setup_local import iniciar_foundry_local  # noqa: E402


async def conversar(endpoint: str, model_id: str) -> None:
    from agent_framework import tool
    from agent_framework.openai import OpenAIChatCompletionClient

    # TODO 1: transforme esta função numa ferramenta do agente (qual decorador?).
    # TODO 2: escreva a docstring. Pense: é a única descrição que o modelo vê.
    def get_destinations() -> list[str]:
        print("\n  [ferramenta] get_destinations() foi chamada pelo modelo\n  ", end="")
        # TODO 3: retorne a lista de destinos que o agente pode recomendar.
        raise NotImplementedError

    client = OpenAIChatCompletionClient(base_url=endpoint, api_key="not-required", model=model_id)
    # TODO 4: crie o agente com client.as_agent(...): nome, instruções e ferramentas.
    # Antes de escrever, responda para si: o que muda se você não passar tools=?
    agent = None

    print("\nAgente pronto. Cada pergunta é independente (memória é assunto da lição 13).")
    while True:
        try:
            pergunta = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if pergunta.lower() in {"sair", "exit", "quit", ""}:
            break
        print("Agente: ", end="", flush=True)
        # TODO 5: rode o agente com a pergunta em modo streaming e imprima cada pedaço.
        raise NotImplementedError
        print()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modelo", default="qwen2.5-7b")
    ap.add_argument("--cpu", action="store_true", help="usar a variante para CPU")
    ap.add_argument("--endpoint", help="usar um servidor já rodando")
    ap.add_argument("--model-id", help="id do modelo servido, junto com --endpoint")
    args = ap.parse_args()
    if args.endpoint:
        endpoint, model_id = args.endpoint, args.model_id or args.modelo
    else:
        endpoint, model_id = iniciar_foundry_local(args.modelo, args.cpu)
    asyncio.run(conversar(endpoint, model_id))


if __name__ == "__main__":
    main()
