'''
Faça um programa que receba um número.
Verifique se o número informado é par ou ímpar.
Exiba o resultado da seguinte maneira:
    o número x é impar
ou
    o número x é par
'''

# %%
def parOuImpar()->int:
    numero = int(input("Digite um número para saber se ele é par ou se é ímpar: "))

    if numero % 2 == 0:
        print(f"O número {numero} é par")
    else:
        print(f"O número{numero} é ímpar")

parOuImpar()

###########################################################

# média
# %%
def soma(a:float, b:float)->float:
    return a + b

def media (a:float, b:float)->float:
    return soma(a,b) / 2

a = float(input("Entre com o valor de a: "))
b = float(input("Entre com o valor de b: "))

print("Média = ", media(a,b))

# caso tenha um argumento opcional, coloque argumento = 0 ou um valor que queira já ser atribuído.
# argumentos opcionais sempre tem que estar DEPOIS dos argumentos obrigatórios.
'''
def soma(a:float, b:float, c=0)->float:
    return a + b + c
'''
#####################################################################
# args sempre no final
# pode ser qualquer nome no args, o nome args é só para convenção
# %%
def soma(a:float, b:float, *args)->float:
    valores = [a,b] + list(args)
    return sum(valores)

def media (a:float, b:float, *args)->float:
    return soma(a,b,*args) / (len(args)+2)

a = float(input("Entre com o valor de a: "))
b = float(input("Entre com o valor de b: "))
c = float(input("Entre com o valor de c: "))

print("Nota = ", a)
print("Nota = ", b)
print("Nota = ", c)

print("Média Final = ", media(a,b,c))

#####################################################################

# kwargs se comporta como um dicionario, chave:valor
# %%
def calc_imposto(preco:float, taxa_base:float, **kwargs):
    imposto = preco * taxa_base

    for i in kwargs:
        print(i, kwargs[i])
        imposto += preco * kwargs[i]

    return imposto

calc_imposto(100, 0.03, municipo=0.01, estadual=0.005, nacional=0.001)

# outra forma
# %%
def calc_imposto(preco:float, taxa_base:float, **kwargs):
    imposto = preco * taxa_base

    for i in kwargs:
        print(i, kwargs[i])
        imposto += preco * kwargs[i]

    return imposto
impostos_gerais = {
    "municipio":0.01,
    "estadual":0.005,
    "nacional":0.001,
}

calc_imposto(100, 0.03, **impostos_gerais, internacional=0.00001)