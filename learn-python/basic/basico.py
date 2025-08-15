nome_usuario = str(input("Qual o seu nome? "))
idade_usuario = int(input("Qual a sua idade? "))
altura_usuario = float(input("Qual a sua altura? "))

print("O seu nome é", nome_usuario,", você tem ",idade_usuario,"anos e sua altura é de",altura_usuario)


if idade_usuario < 18:
    print("Você é menor de idade!")
elif idade_usuario >= 18 and idade_usuario < 60:
    print("Você é maior de idade!")
else:
    print("Você já é um senhor(a)!")

###############################################################

lista_numeros = [1,2,3]
lista_numeros[1] = 10
print("total:", len(lista_numeros))
print("menor valor:", min(lista_numeros))
print("maior valor:", max(lista_numeros))

lista_vazia = []
# inserindo valores no array
lista_vazia.append("Olá")
lista_vazia.append(7)
print(lista_vazia)
