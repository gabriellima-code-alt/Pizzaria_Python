import json
import os
from pizza import Pizza

ARQUIVO = "pedidos.json"

def carregar():
    if not os.path.exists(ARQUIVO):
        return [] 
    
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
            return [Pizza.from_dict(d) for d in dados]
    except (json.JSONDecodeError, FileNotFoundError):
        return []
    
def salvar(pedidos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump([p.to_dict() for p in pedidos], f, indent=4, ensure_ascii=False)