################################################################
# Descrição: Elaborar um programa que leia um vetor A de uma
# dimensão com dez elementos numéricos inteiros. Apresentar
# o total de elementos ímpares existentes no vetor e o
# percentual de números ímpares em relação à quantidade
# total de elementos armazenados no vetor.
# Parâmetros de entrada: 10 números inteiros.
# Valores de saída: Quantidade e percentual de números ímpares.
# Autor: Vitor Pontes Pereira
################################################################

A = []
quantidade_impares = 0

for i in range(10):
    valor = int(input("Digite o valor {}: ".format(i + 1)))
    A.append(valor)

    if valor % 2 != 0:
        quantidade_impares = quantidade_impares + 1

percentual = (quantidade_impares / 10) * 100

print("Quantidade de números ímpares:", quantidade_impares)
print("Percentual de números ímpares: {}%".format(percentual))