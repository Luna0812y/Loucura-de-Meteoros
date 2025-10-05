import json
import os

def salvar_simulacao_json(simulacao, arquivo="data/simulations.json"):
    # Verifica se a pasta existe, se não, cria
    if not os.path.exists("data"):
        os.makedirs("data")
    
    # Se o arquivo não existe ou está vazio, inicializa com lista vazia
    if not os.path.exists(arquivo) or os.stat(arquivo).st_size == 0:
        with open(arquivo, "w") as f:
            json.dump([], f)
    
    # Lê os dados existentes
    with open(arquivo, "r") as f:
        dados = json.load(f)
    
    # Adiciona a nova simulação
    dados.append(simulacao)
    
    # Salva de volta
    with open(arquivo, "w") as f:
        json.dump(dados, f, indent=4)

# Exemplo de uso:
nova_simulacao = {"meteoro": "A", "velocidade": 5000, "impacto": "alta"}
salvar_simulacao_json(nova_simulacao)