# %%
def f(x):
    resultado = 1 + x
    return resultado

f(1)

# juros compostos
# %%
def juros_compostos(aporte, taxa,anos):
    return aporte * (1 + taxa) ** anos
# tem que ser na mesma ordem quando invocar:
# %%
print(f"Juros compostos = {juros_compostos(1000, 0.13, 4)}")

# uma boa pratica é definir os nomes quando invocar, assim podendo trocar a ordem se quiser:
# %%
print(f"Juros compostos = {juros_compostos(anos=4, taxa=0.13, aporte=1000)}")

# documentando a função (type hint)
# %%
def juros_compostos(aporte:int, taxa:float,anos:int)->float:
    """
    juros_compostos serve para calcular o retorno financeiro a partir de um aporte. Deve-se considerar o valor, a taxa de juros e o tempo (em anos) para o cálculo do valor ser retomado.
    * aporte: um número inteiro, que apresente o valor em R$.
    * taxa: um número float entre 0 e 1 que represente o valor taxa de juros.
    * anos: um número inteiro >= 1 que representa o tempo que o investimento terá liquidez.
    """
    return aporte * (1 + taxa) ** anos

print(f"Juros compostos = {juros_compostos(anos=4, taxa=0.13, aporte=1000)}")