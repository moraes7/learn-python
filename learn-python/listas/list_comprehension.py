# list comprehension
# %%

x = []
for i in range(1,11):
    x.append(i)

y = [i for i in range(1,11)]
print(y)

# %%

def eh_par(x):
    return x % 2 == 0

z = [eh_par(i) for i in range(1,11)]
z

# %%
w = [i for i in range(1,11) if eh_par(i)]
w