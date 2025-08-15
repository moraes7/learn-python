# LOOP FOR
notas = []

for x in range(3):
    codigo_aluno = input("Código:  ")
    nota = float(input("Nota: "))
    resultado = [codigo_aluno, nota]
    notas.append(resultado)

print("Quantidade de notas:", len(notas))

for n in notas:
    codigo_aluno = n[0]
    nota = n[1]
    print("O Aluno", codigo_aluno, "tirou a nota:", nota)

    # %%

    numero = 2
    max_numero = 10

    for i in range(1, max_numero+1):
        print(numero, "x", i, "=", numero * i)