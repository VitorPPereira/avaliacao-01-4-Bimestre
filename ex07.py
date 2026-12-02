################################################################
# Descrição: Elaborar um programa que leia um vetor A com 20
# elementos inteiros. Construir um vetor B do mesmo tipo e
# dimensão, sendo cada elemento de B o somatório de 1 até o
# valor do elemento correspondente armazenado em A.
# Apresentar os elementos do vetor B.
# Parâmetros de entrada: 20 números inteiros para o vetor A.
# Valores de saída: Vetor B com os somatórios correspondentes.
# Autor: Vitor Pontes Pereira
################################################################

A = []
B = []

for i in range(20):
    valor = int(input("Digite o valor {} do vetor A: ".format(i + 1)))
    A.append(valor)

for i in range(20):
    soma = 0

    for numero in range(1, A[i] + 1):
        soma = soma + numero

    B.append(soma)

print("Elementos do vetor B:", B)
