################################################################
# Descrição: Elaborar um programa que leia sucessivamente valores
# numéricos e apresente no final o somatório, a média e o total
# de valores lidos. O programa deve ler os valores enquanto o
# usuário estiver fornecendo valores positivos. O programa deve
# parar quando o usuário fornecer um valor negativo.
# Parâmetros de entrada: Valores numéricos digitados pelo usuário.
# Valores de saída: Somatório, média e quantidade de valores lidos.
# Autor: Vitor Pontes Pereira
################################################################

soma = 0
quantidade = 0

while True:
    valor = float(input("Digite um valor (negativo para parar): "))

    if valor < 0:
        break

    soma = soma + valor
    quantidade = quantidade + 1

if quantidade > 0:
    media = soma / quantidade

    print("Somatório:", soma)
    print("Média:", media)
    print("Total de valores lidos:", quantidade)
else:
    print("Nenhum valor foi informado.")
