# Bem pra inicio eu pensei eu pensei que teria duas maneiras do usuário entrar com valores no sistema

# 1° Ele iria informar a categoria de gastos por exemplo: Cinema, Comida, Lazer, Esportes. E o teto (valor máximo que ele deve gastar nessa categoria, ex: 100, 200)

# 2° Ele iria colocar de fato os gastos sendo ele mais dois campos: Nome e o valor gasto, exemplo: Lanche - 15 R$, e teria que informar a categoria, nesse caso seria Comida  

import json
from funcoes import *

# Entreda das categorias e dos tetos 
while True:
    categoria = input("Digite a categoria que quer incluir: ")
    teto = int(input("Digite o teto que quer incluir: "))

    novos_dados = {
        "categoria":categoria,
        "teto": teto
    }   

    carregar()

    adicionar_meta(categoria, teto)

    resposta = int(input("Quer adicionar mais uma categoria?\n0 - Não\n1 - Sim\n>"))

    if resposta == 0:
        break


print("\n-------------\n")

dados = carregar()
categorias_disponiveis = dados["metas"].keys()

# Entrada dos nomes e dos gastos 
while True:
    nome_gasto = input("Digite o nome do gasto: ")
    valor_gasto = int(input("Digite o valor do gasto: "))

    if not categorias_disponiveis:
        print("Não há categorias cadastradas. Cadastre uma categoria primeiro.")
    else:
        print("Categorias disponíveis:")
        for cat in categorias_disponiveis:
            print("-", cat)

        categoria = input("Informe a categoria do gasto: ")
        while categoria not in categorias_disponiveis:
            print("Categoria inválida. Tente novamente.")
            categoria = input("Informe a categoria do gasto: ")

        adicionar_gasto(nome_gasto, valor_gasto, categoria)

    resposta = int(input("Quer adicionar mais um gasto?\n0 - Não\n1 - Sim\n>"))

    if resposta == 0:
        break

print("\n=====DASHBOARD=====")

dados_dos_gastos()
gasto_por_categoria()
insights()
score()