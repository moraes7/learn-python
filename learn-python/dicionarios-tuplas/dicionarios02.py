pessoa = {
    "nome": "Nicolas",
    "idade": 29,
    "sexo": "M"
}

print(pessoa['nome'])
print(pessoa['idade'])
print(pessoa['sexo'])

print("#########################################")

# informações do jogador
player = {
    "nome": "Nicolas",
    "level": 1,
    "hp": 100,
    "exp": 0,
    "dano": 5,
}

# lista de inimigos
npcs = [ 
    #lista de dicionarios
    {"nome_npc": "Monstrinho", "dano": 2, "hp": 50, "exp": 5},
    {"nome_npc": "Monstro", "dano": 5, "hp": 100, "exp": 10},
    {"nome_npc": "Monstrão", "dano": 10, "hp": 150, "exp": 15},
    {"nome_npc": "Chefão", "dano": 25, "hp": 200, "exp": 20},
]

for npc in npcs:
    print(f"Nome: {npc['nome_npc']}, Dano: {npc['dano']}, HP: {npc['hp']}, EXP: {npc['exp']}")
