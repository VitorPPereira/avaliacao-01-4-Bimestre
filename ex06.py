################################################################
# Descrição: Elaborar um programa que leia 20 elementos reais
# correspondentes a temperaturas em graus Celsius e armazene
# esses valores em uma matriz A de uma dimensão. Ao final,
# apresentar a menor, a maior e a média das temperaturas.
# Parâmetros de entrada: 20 valores reais de temperatura.
# Valores de saída: Menor temperatura, maior temperatura
# e média das temperaturas.
# Autor: Vitor Pontes Pereira
################################################################

A = []
soma = 0

for i in range(20):
    temperatura = float(input("Digite a temperatura {}: ".format(i + 1)))

    A.append(temperatura)
    soma = soma + temperatura

menor = min(A)
maior = max(A)
media = soma / 20

print("Menor temperatura:", menor, "°C")
print("Maior temperatura:", maior, "°C")
print("Média das temperaturas:", media, "°C")