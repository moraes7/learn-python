# Uma tupla é uma lista imutável, não é possível usar o método append()
# %%
# 2 formas para definir uma tupla, com () ou sem, é a mesma coisa
tupla_nicolas = ("Nicolas", 29, "dev java")
tupla_nicolas2 = "Nicolas", 29, "dev java"

print(type(tupla_nicolas))
tupla_nicolas[-1]

# %%
# uma lista dentro de uma tupla pode ser mutável
tupla_nicolas = ("Nicolas", 29,[20,30,40], "dev java",["estag", "jr", "pl"])

tupla_nicolas[-1].append("sr")
tupla_nicolas[2].append(50)


print(tupla_nicolas)

tupla_nicolas[-1].remove("sr")
tupla_nicolas[2].remove(50)

print(tupla_nicolas)