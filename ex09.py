################################################################
# Descrição: Elaborar um programa que leia dois vetores A e B
# com 12 elementos cada. O vetor A deve aceitar apenas valores
# divisíveis por 2 ou 3, enquanto B deve aceitar apenas valores
# que não sejam múltiplos de 5. A entrada deve ser validada
# pelo programa. Construir um vetor C com a junção de A e B,
# contendo 24 elementos. Apresentar os elementos de C.
# Parâmetros de entrada: Valores inteiros para os vetores A e B.
# Valores de saída: Vetor C contendo os elementos de A e B.
# Autor: Vitor Pontes Pereira
################################################################

A = []
B = []

print("Preenchimento do vetor A")

while len(A) < 12:
    valor = int(input("Digite um valor divisível por 2 ou 3: "))

    if valor % 2 == 0 or valor % 3 == 0:
        A.append(valor)
    else:
        print("Valor inválido! Tente novamente.")

print("Preenchimento do vetor B")

while len(B) < 12:
    valor = int(input("Digite um valor que não seja múltiplo de 5: "))

    if valor % 5 != 0:
        B.append(valor)
    else:
        print("Valor inválido! Tente novamente.")

C = A + B

print("Elementos do vetor C:", C)