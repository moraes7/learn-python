# LISTAS NO PYTHON NÃO SÃO ARRAYS

# %%
# Uma maneira de definir listas
idades = [29, 45, 65, 34, 21, 39, 40]
print(idades)
# %%
lista = ["Nicolas", "Moraes", 7, True, 5000.50]
type(lista)
# %%
# nome e sobrenome
print(lista[0], lista[1])

# %%
idades = [29, 45, 65, 34, 21, 39, 40]

print("Soma das idades:", sum(idades))

print("Quantidades de idades:", len(idades))

print("Média das idades: ", sum(idades) / len(idades))

print("Menor idade:", min(idades))

print("Maior idade:", max(idades))

# %%
lista = ["Nicolas", "Moraes", 7, True, 5000.50, ["A", "B", "C"]]
lista[5][0]

abc = lista[5]
a = abc[0]
print("Letra A:", a)

# %%
tamanho = len(lista)
posicao = tamanho - 1
lista[posicao][2]

# %%
# forma simplificada
lista[-1][-2]

# %%
# pegar apenas alguns itens da lista
lista[0:3] # start : stop

# %% 
lista[5][1:2] # 2 - 1   
# ou
# %%
lista[5][1:]

# %%
# start : stop : step
letras = lista[5]
letras[::-1] 

############################################
# %%
idades = []

while True:
    idade = input("Entre com a idade: ")

    if idade == "":
        break

    idades.append(int(idade))

soma = sum(idades)
media = sum(idades) / len(idades)
minimo = min(idades)
maximo = max(idades)
quantidade = len(idades)

print("IDADES: ", idades)
print("SOMA DAS IDADES: ", soma)
print("MÉDIA DE IDADES: ", media)
print("MENOR IDADE: ", minimo)
print("MAIOR IDADE: ", maximo)
print("QUANTIDADE DE IDADES: ", quantidade)