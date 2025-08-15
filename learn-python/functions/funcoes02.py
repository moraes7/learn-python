def soma(num1, num2):
    return num1 + num2

while True:
    num1 = int(input("Valor 1: "))
    num2 = int(input("Valor 2: "))

    resultado = soma(num1, num2)

    print(num1,"+",num2,"=", resultado )