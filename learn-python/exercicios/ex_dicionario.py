'''
Considere a lista: [120, "Python", 120.01, "asw", False, [10,20]]
Faça um programa que retorne as seguintes informações:
    * Elemento na posição -1 da lista
    * Elemento na primeira posição da lista
    * O último caractere do segundo elemento da lista
'''
# %%
lista = [120, "Python", 120.01, "asw", False, [10,20]]

print(f"Elemento na posição -1 da lista -> {lista[-1]}")

print(f"Elemento na primeira posição da lista -> {lista[0]}")

print(f"O último caractere do segundo elemento da lista -> {lista[1][-1]}")

#################################################################################

'''
Escreva um programa que crie um dicionário com nomes de frutas como chaves e seus respectivos preços como valores. Solicite ao usuário o nome de uma fruta e exiba o preço correspondente.
    Maçã: R$1,50
    Banana: R$2,75
    Uva: R$1,90
    Pera: R$1,25
    Laranja: R$0,65
    Limão: R$1,25
    Goiaba: R$2,15
    Abacaxi: R$3,20
    Jaca: R$5,80
'''
# %%
print("PREÇO DAS FRUTAS")
print("""
    (1) Maçã: R$1,50
    (2) Banana: R$2,75
    (3) Uva: R$1,90
    (4) Pera: R$1,25
    (5) Laranja: R$0,65
    (6) Limão: R$1,25
    (7) Goiaba: R$2,15
    (8) Abacaxi: R$3,20
    (9) Jaca: R$5,80
    """)

fruta = input("Escolha uma fruta pelo número listado: " )

frutas = {
    "1": ("Maçã", "R$1,50"),
    "2": ("Banana", "R$2,75"),
    "3": ("Uva", "R$1,90"),
    "4": ("Pera", "R$1,25"),
    "5": ("Laranja", "R$0,65"),
    "6": ("Limão", "R$1,25"),
    "7": ("Goiaba", "R$2,15"),
    "8": ("Abacaxi", "R$3,20"),
    "9": ("Jaca", "R$5,80"),
    }

if fruta in frutas:
    print(frutas[fruta])
else:
    print("Valor incorreto! Tente novamente.")

#################################################################################

'''
Escreva um programa que solicite frases ao usuário. Para parar de solicitar frases, ele pode apertar o "enter"
Seu programa deve apresentar cada frase e quantas vezes ela foi repetida
'''

# %%
dados = {}

while True:
    frase = input("Entre com uma frase: ")
    if frase == "":
        break
    
    if frase not in dados:
        dados[frase] = 1
    else:
        dados[frase] += 1

for i, j in dados.items():
    print(i, "->", j)