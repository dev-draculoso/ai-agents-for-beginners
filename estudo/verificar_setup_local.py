"""Verifica o setup local do curso (Windows/macOS/Linux) com Foundry Local.

Roda o agente de viagens da lição 01 com um modelo na sua máquina, sem Azure.

Uso (na raiz do curso, com a venv ativa):
    python estudo/verificar_setup_local.py
    python estudo/verificar_setup_local.py --cpu                     # sem placa de vídeo
    python estudo/verificar_setup_local.py --modelo qwen2.5-1.5b      # menos RAM
    python estudo/verificar_setup_local.py --endpoint http://127.0.0.1:5273/v1 --model-id <id>
"""

import argparse
import asyncio
import importlib
import sys

OK, FALHA, AVISO = "[ok]", "[falha]", "[aviso]"


def passo(n: int, titulo: str) -> None:
    print(f"\n[{n}/5] {titulo}")


def checar_python() -> bool:
    passo(1, "Versão do Python")
    v = sys.version_info
    if v < (3, 12):
        print(f"  {FALHA} Python {v.major}.{v.minor}. O curso pede 3.12 ou superior.")
        print("  Instale com: winget install Python.Python.3.12  e recrie a venv com: py -3.12 -m venv venv")
        return False
    print(f"  {OK} Python {v.major}.{v.minor}.{v.micro}")
    return True


def checar_venv() -> None:
    passo(2, "Ambiente virtual")
    if sys.prefix == sys.base_prefix:
        print(f"  {AVISO} Você não está numa venv. Ative com: .\\venv\\Scripts\\Activate.ps1")
    else:
        print(f"  {OK} venv ativa em {sys.prefix}")


def checar_pacotes() -> bool:
    passo(3, "Pacotes do curso")
    faltando = []
    for mod in ("agent_framework", "agent_framework.openai", "openai", "foundry_local_sdk"):
        try:
            importlib.import_module(mod)
            print(f"  {OK} {mod}")
        except ImportError:
            print(f"  {FALHA} {mod} não encontrado")
            faltando.append(mod)
    if faltando:
        print("  Rode: pip install -r requirements.txt  (com a venv ativa)")
    return not faltando


def _variante_cpu(model):
    """Retorna a variante do modelo feita para CPU, ou None se não houver."""
    from foundry_local_sdk.model_info import DeviceType

    for v in model.variants:
        runtime = v.info.runtime
        if (runtime and runtime.device_type == DeviceType.CPU) or "cpu" in v.id.lower():
            return v
    return None


def _baixar_e_carregar(model) -> None:
    print(f"  Variante: {model.id}")
    if not model.is_cached:
        print("  Baixando o modelo (só na primeira vez, pode levar vários minutos)...")
        model.download(progress_callback=lambda pct: print(f"\r  {pct:5.1f}%", end="", flush=True))
        print()
    print("  Carregando o modelo na memória...")
    model.load()


def iniciar_foundry_local(alias: str, forcar_cpu: bool) -> tuple[str, str]:
    passo(4, f"Foundry Local com o modelo {alias}")
    from foundry_local_sdk import Configuration, FoundryLocalException, FoundryLocalManager

    if FoundryLocalManager.instance is None:
        FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
    manager = FoundryLocalManager.instance

    if not forcar_cpu:
        try:
            manager.download_and_register_eps()
        except FoundryLocalException as e:
            print(f"  {AVISO} Aceleradores não registrados ({e}); usando a CPU.")

    model = manager.catalog.get_model(alias)
    if model is None:
        raise SystemExit(f"  {FALHA} {alias!r} não está no catálogo. Veja as opções com: foundry model list")

    cpu = _variante_cpu(model)
    if forcar_cpu:
        if cpu is None:
            raise SystemExit(f"  {FALHA} {alias!r} não tem variante para CPU. Tente outro modelo.")
        model.select_variant(cpu)

    try:
        _baixar_e_carregar(model)
    except FoundryLocalException as e:
        if forcar_cpu or cpu is None:
            raise
        print(f"  {AVISO} A variante {model.id} não carregou neste computador:")
        print(f"  {str(e)[:200]}")
        print("  Tentando a variante para CPU...")
        model.select_variant(cpu)
        _baixar_e_carregar(model)

    if not manager.urls:
        manager.start_web_service()
    endpoint = manager.urls[0].rstrip("/") + "/v1"
    print(f"  {OK} Servindo {model.id} em {endpoint}")
    return endpoint, model.id


async def rodar_agente(endpoint: str, model_id: str) -> bool:
    passo(5, "Agente com ferramenta (lição 01, versão local)")
    from agent_framework import tool
    from agent_framework.openai import OpenAIChatCompletionClient

    chamadas = []

    @tool(approval_mode="never_require")
    def get_destinations() -> list[str]:
        """Get a list of popular vacation destinations."""
        chamadas.append(1)
        return ["Barcelona", "Paris", "Tokyo", "Rio de Janeiro", "Bali", "Cape Town"]

    client = OpenAIChatCompletionClient(base_url=endpoint, api_key="not-required", model=model_id)
    agent = client.as_agent(
        name="TravelAgent",
        instructions=(
            "You are a helpful travel agent. Always call the get_destinations tool "
            "before recommending, and only recommend destinations it returns."
        ),
        tools=[get_destinations],
    )
    resposta = await agent.run("I'm looking for a warm beach destination. What do you recommend?")
    print("\n  Resposta do agente:\n  " + str(resposta).replace("\n", "\n  "))
    if chamadas:
        print(f"\n  {OK} O modelo chamou a ferramenta get_destinations ({len(chamadas)}x).")
        return True
    print(f"\n  {AVISO} O modelo respondeu sem chamar a ferramenta. Modelos pequenos às vezes fazem isso;")
    print("  rode de novo ou use um modelo maior. O setup em si está funcionando.")
    return True


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modelo", default="qwen2.5-7b", help="alias no catálogo do Foundry Local")
    ap.add_argument("--cpu", action="store_true", help="usar a variante do modelo para CPU (sem placa de vídeo)")
    ap.add_argument("--endpoint", help="usar um servidor já rodando (pula o passo 4)")
    ap.add_argument("--model-id", help="id do modelo servido, junto com --endpoint")
    args = ap.parse_args()

    if not checar_python():
        sys.exit(1)
    checar_venv()
    if not checar_pacotes():
        sys.exit(1)
    if args.endpoint:
        passo(4, "Foundry Local (servidor informado)")
        endpoint, model_id = args.endpoint, args.model_id or args.modelo
        print(f"  {OK} Usando {endpoint}")
    else:
        endpoint, model_id = iniciar_foundry_local(args.modelo, args.cpu)
    ok = asyncio.run(rodar_agente(endpoint, model_id))
    print("\nSetup pronto para estudar o curso localmente." if ok else "\nAlgo falhou acima.")


if __name__ == "__main__":
    main()
