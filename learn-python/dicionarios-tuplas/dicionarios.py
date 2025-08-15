# dicionários são conjuntos de PARES (sempre 2) chave associados à um valor
# essa chave corresponde à um valor

# %%
# as chaves do dicionario podem ser do tipo string, int e float(muito raro, não recomendado)
# os valores do dicionario podem ser de QUALQUER tipo

dados_nicolas ={
    "nome":"Nicolas",
    "sobrenome":"Moraes",
    29:"idade", 
    "formacao":["Análise e Desenvolvimento de Sistemas", "Matemática", "Confeitaria"],
    "cargos": [
        {"nome":"cargo estag", "empresa": "empresa 1"},
        {"nome":"cargo jr", "empresa": "empresa 2"},
        {"nome":"cargo pl", "empresa": "empresa 3"},
        {"nome":"cargo sr", "empresa": "empresa 4"},
    ]}

print(dados_nicolas)
# %%
dados_nicolas["formacao"][-1]
dados_nicolas["cargos"][-1]["empresa"] # ultima empresa que trabalhei

# %%
# criar uma chave nova no dicionário
dados_nicolas["estado civil"] = "solteiro"
print(dados_nicolas)

# %%
# keys() retorna a lista de chaves que podemos acessar
print("Chaves:", dados_nicolas.keys())

# values() retorna a lista de valores 
print("Valores:",dados_nicolas.values())

# items()
print("Items:",dados_nicolas.items())

# %%
for i in dados_nicolas:
    print(i, "->", dados_nicolas[i])

# %%
for chave, valor in dados_nicolas.items():
    print(f"{chave}(chave) -> {valor}(valor)")