# Esse programa deve ser capaz de estimar matematicamente, com os dados fornecidos, uma projeção de investimentos única para cada um

import math

# Interface
print('Bem vindo ao Planejador de Investimentos!')
print("Um software que irá te ajudar a estimar suas projeções de investimentos.")
print('\n==================================================================================')
print('Escolha o tipo de cálculo:')
print('1: Juros Simples (taxa fixa)')
print('2: Juros Compostos (aportes únicos)')
print('3: Juros Compostos (aportes mensais)')
print('0: Sair do programa')

print('Escreva o número correspondente a sua escolha:', input(int()))
print('\n==================================================================================')
print('Me diga qual dessas informações você quer estimar:')
print('1: Montante (valor que irá receber no final de sua aplicação)')
print('2: Capital (valor que irá aplicar)')
print('3: Tempo (tempo qu irá aplicar seu capital)')
print('4: Taxa (taxa de juros que seu dinheiro será aplicado)')
print('Escreva o número correspondente a sua escolha:', input(int()))

# Equações modelos
# M = Montante
# C = Capital
# t = Tempo
# i = Taxa

    # Juros Simples:
        # M = C . i . t
    # Juros Compostos (aportes únicos):
        # M = C(1 + i)^t
    # Juros Compostos (aportes mensais):
        # M = {C[(1 + i)^t - 1]}/i

# Resposta a cada saída escolhida

("Digite o Capital (C): R$ ")
("Digite a taxa de juros (i) ao período (ex: 0.01 para 1%): ")
("Digite o tempo (t) em períodos: ")
("Digite o Montante (M): R$ ")

"""Calcula juros compostos com aporte único."""
print("\n--- Juros Compostos (Aporte Único) ---")
print("Qual informação você quer estimar?")
print("1: Montante (M)")
print("2: Capital (C)")
print("3: Tempo (t)")
print("4: Taxa (i)")

"""Calcula juros compostos com aportes mensais."""
print("\n--- Juros Compostos (Aportes Mensais) ---")
print("Qual informação você quer estimar?")