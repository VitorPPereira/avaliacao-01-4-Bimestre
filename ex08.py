################################################################
# Descrição: Elaborar um programa que leia 15 elementos reais
# para um vetor A. Construir um vetor B de mesma dimensão,
# observando a seguinte lei de formação: todo elemento de A
# que possuir índice par deve ter seu elemento dividido por 2;
# caso contrário, o elemento deve ser multiplicado por 1.5.
# Apresentar os elementos do vetor B.
# Parâmetros de entrada: 15 valores reais para o vetor A.
# Valores de saída: Vetor B com os valores transformados.
# Autor: Vitor Pontes Pereira
################################################################

A = []
B = []

for i in range(15):
    valor = float(input("Digite o valor {} do vetor A: ".format(i + 1)))
    A.append(valor)

for i in range(15):
    if (i + 1) % 2 == 0:
        B.append(A[i] / 2)
    else:
        B.append(A[i] * 1.5)

print("Elementos do vetor B:", B)