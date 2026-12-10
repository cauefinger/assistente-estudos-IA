import json
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent.parent / "data"
PASTA_DADOS.mkdir(exist_ok=True)
ARQUIVO = PASTA_DADOS / "historico.json"


def carregar_historico():
    if not ARQUIVO.exists():
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except json.JSONDecodeError:
        print("Aviso: historico.json está corrompido. Começando uma conversa nova.")
        return []
    # O prompt de sistema não é salvo: ele é montado a cada pergunta, então mudar o SYSTEM vale na hora.
    return [tuple(msg) for msg in dados if msg[0] != "system"]


def salvar_historico(historico):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(historico, f, ensure_ascii=False, indent=2)
