# Lendo arquivos (não é a forma mais comum)
# %%
nome_arquivo = "historia.txt"

# abre o arquivo em formatod e leitura
open_file = open(nome_arquivo)

# lê os dados do arquivo
conteudo = open_file.read()
print(conteudo)

# fecha o arquivo
open_file.close()

# forma mais comum
# %%
nome_arquivo = "historia.txt"

with open(nome_arquivo) as open_file:
    conteudo = open_file.read()

print(conteudo)
