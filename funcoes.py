# ---- Funções para o banco de dado ----

import json

ARQUIVO = "database.json"

def carregar():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as banco:
            return json.load(banco)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"metas": {}, "gastos": []}

def salvar(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as banco:
        json.dump(dados, banco, indent=4)

def adicionar_meta(categoria, teto):
    dados = carregar()
    dados["metas"][categoria] = teto
    salvar(dados)

def adicionar_gasto(nome, valor, categoria):
    dados = carregar()
    gasto = {
        "nome": nome,
        "valor": float(valor),
        "categoria": categoria,
    }
    dados["gastos"].append(gasto)
    salvar(dados)

# ---- Funções para o dashboard ----
 
# Para o dashboard eu pensei em dividir em 4 setores 

# 1 - Gasto total + 3 maiores gastos 

# 2 - Gasto por categoria + meta (exemplo: Lazer - Gasto: 50 | Meta: 100) ou seja está ok

# 3 - Insights, seriam mensagens pré configuradas que alertariam tipo tal categoria está a 20 reais de chegar ao teto de gasto. Parece complicado mas é só usar função para modificar a categoria e usar condicionais comparando o valor do teto com o gasto total da categoria em si

# 4 - Score, essa eu pensei com a sua ideia de gameficação, seria uma parte onde teria 100 pontos e esses pontos iriam diminuindo a partir do momento que uma das categorias ultrapasse o valor de teto

# 1°
def dados_dos_gastos():
    dados = carregar()
    
    total = sum(gasto["valor"] for gasto in dados["gastos"])
    # A IA me ajudou aqui, então é bom ver se vale a pena tentar por essa gambiarra
    maiores_gastos = sorted(dados["gastos"], key=lambda x: x["valor"], reverse=True)
    print("\n--- Quadro geral de gastos ---")
    print(f"O gasto geral foi: {total}")
    print(f"Os 3 maiores gastos foram: ")
    for gasto in maiores_gastos:
        print(f"{gasto["nome"]}: {gasto["valor"]}")

# 2°
def gasto_por_categoria():
    dados = carregar()
    
    print("\n--- Gastos por Categoria ---")
    
    for categoria, meta in dados["metas"].items():
        gasto_categoria = sum(
            gasto["valor"] for gasto in dados["gastos"] 
            if gasto["categoria"] == categoria
        )
        
        print(f"{categoria} - Gasto: {gasto_categoria} | Meta: {meta}")

# 3°
# 3°
def insights():
    dados = carregar()
    
    print("\n--- Insights Financeiros ---")
    
    for categoria, meta in dados["metas"].items():
        gasto_categoria = sum(
            gasto["valor"] for gasto in dados["gastos"] 
            if gasto["categoria"] == categoria
        )
        
        # Insight 1: Ultrapassou a meta
        if gasto_categoria > meta:
            excesso = gasto_categoria - meta
            print(f"{categoria}: Estourou em R${excesso:.2f}")
        
        # Insight 2: Está muito perto (acima de 80%)
        elif gasto_categoria >= meta * 0.8:
            restante = meta - gasto_categoria
            print(f"{categoria}: Cuidado! Faltam R${restante:.2f} para o limite")
        
        # Insight 3: Está ok
        else:
            restante = meta - gasto_categoria
            print(f"{categoria}: Você tem R${restante:.2f} disponíveis")

# 4°
def score():
    dados = carregar()
    
    score = 100
    desconto_por_estouro = 10  
    
    print("\n--- Score de Disciplina Financeira ---")
    
    for categoria, meta in dados["metas"].items():
        gasto_categoria = sum(
            gasto["valor"] for gasto in dados["gastos"] 
            if gasto["categoria"] == categoria
        )
        # deixei os prints só pra ver como fica mas n sei se precisa mostrar as categorias já que a função de insights já faz isso
        if gasto_categoria > meta:
            score -= desconto_por_estouro
            print(f"{categoria}: Estourou (Gasto: {gasto_categoria} > Meta: {meta})")
        else:
            print(f"{categoria}: OK (Gasto: {gasto_categoria} ≤ Meta: {meta})")
    
    score = max(0, score)
    
    print(f"\nScore final: {score} / 100")
