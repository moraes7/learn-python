# %%
txt = "Escrevendo um arquivo..."

nome_arquivo = "historia_02.txt"

with open(nome_arquivo, mode="w") as open_file:
    open_file.write(txt)

# adicionando outro arquivo de texto a partir do ultimo caractere do outro arquivo, isso usando o "a" ao invés de "w"
# %%
txt = "Adicionando um arquivo\n"
with open(nome_arquivo, mode="a") as open_file:
    open_file.write(txt)