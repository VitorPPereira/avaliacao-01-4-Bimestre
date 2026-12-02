################################################################
# Descrição: Escrever um programa que possibilite calcular a área
# total em metros de uma residência com seus diversos cômodos.
# O programa deve solicitar o nome, a largura e o comprimento
# de cada cômodo, apresentar sua área e perguntar se deseja
# continuar. Caso responda NÃO, apresentar a área total acumulada.
# Parâmetros de entrada: Nome, largura e comprimento dos cômodos
# e confirmação para continuar.
# Valores de saída: Área individual dos cômodos e área total
# acumulada da residência, em metros quadrados.
# Autor: Vitor Pontes Pereira
################################################################

area_total = 0

while True:
    nome = input("Nome do cômodo: ")
    largura = float(input("Largura do cômodo (m): "))
    comprimento = float(input("Comprimento do cômodo (m): "))

    area = largura * comprimento
    area_total = area_total + area

    print("Área do(a) {}: {} m²".format(nome, area))

    continuar = input("Deseja calcular outro cômodo? (SIM/NÃO): ")

    if continuar.strip().upper() == "NÃO":
        break

print("Área total da residência: {} m²".format(area_total))