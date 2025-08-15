# importando a biblioteca math
# %%
import math

# raíz quadrada
math.sqrt(9)

# exponenciação
math.pow(2, 4)

# pi
math.pi

# %%
# importanto apenas algumas funções da biblioteca, sem precisar importar ela inteira:
from math import sqrt, pow, pi

print(pi)
sqrt(10)

# %%
# encurtando o nome da biblioteca, pode ser qualquer palavra
import math as fodase
fodase.pi

print(fodase.pi)
fodase.sqrt(10)

# %%
# gerando um número aleatorio
import random

random.randint(1, 10)

sorteio = ["Nicolas", "Fulano", "Ciclano"]

random.choice(sorteio)