chaine = str(input("Saisissez une chaine : "))
lettre, chiffre = 0, 0
for i in chaine:
    if i.isdigit():
        chiffre = chiffre + 1
    else:
        lettre = lettre + 1

print(f"Lettres : {lettre}")
print(f"Chiffres : {chiffre}")
