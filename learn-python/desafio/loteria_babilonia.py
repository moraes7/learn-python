'''
Construa um programa que realiza o sorteio de um número entre 1 e 15.
O usuário terá 3 chances de acertar o valor.
A cada tentativa você deve informar se o chute é maior ou menor que o número sorteado.
Caso o usuário acerte, dê os parabéns
'''

import random

def get_input():
    while True:
        try:
            numero_usuario = int(input("Digite um número ente 1 e 15: "))
        except ValueError as err:
            print("Valor inválido! Tente novamente.")
            continue
        
        # if numero_usuario > 15 or numero_usuario < 1
        if 1 <= numero_usuario <= 15:
            return numero_usuario

        print("Valor inválido! O valor deve ser entre 1 e 15.")

def check_numbers(sorteio, usuario):
    if sorteio == usuario:
        print("Parabéns! Você acertou o número!")
        return True
    elif usuario > sorteio:
        print("Número muito alto. Tente novamente!")
        return False
    else:
        print("Número muito baixo. Tente novamente!")
        return False


numero_sorteio = random.randint(1, 15)


for i in range(3):
    numero_usuario = get_input()

    if check_numbers(sorteio=numero_sorteio, usuario=numero_usuario):
        break

   
else:
    print("Sua tentativas acabaram!")