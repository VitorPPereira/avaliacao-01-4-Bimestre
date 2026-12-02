################################################################
# Descrição: Elaborar um programa que apresente o resultado
# inteiro da divisão de dois números quaisquer, representando
# o dividendo e o divisor. Não utilizar o operador de divisão
# com quociente inteiro. Utilizar um laço de repetição para
# apresentar quantas vezes o divisor cabe no dividendo.
# Parâmetros de entrada: Dividendo e divisor inteiros.
# Valores de saída: Quociente inteiro da divisão.
# Autor: Vitor Pontes Pereira
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Não é possível dividir por zero.")
else:
    resto = abs(dividendo)
    divisor_abs = abs(divisor)
    quociente = 0

    while resto >= divisor_abs:
        resto = resto - divisor_abs
        quociente = quociente + 1

    if (dividendo < 0) != (divisor < 0):
        quociente = -quociente

    print("Quociente inteiro:", quociente)