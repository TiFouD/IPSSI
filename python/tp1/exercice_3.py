nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)
pair, impair = 0, 0
for i in nombres:
    if i % 2 == 0:
        pair = pair + 1
    else:
        impair = impair + 1
print(f"Nombre de nombres pairs : {pair}")
print(f"Nombre de nombres impairs : {impair}")