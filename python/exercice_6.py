temp = input("Température à convertir : ").strip()

valeur = float(temp[:-1])
unite = temp[-1]

if unite == "F":
    resultat = (valeur - 32) * 5 / 9
    print(f"La température en Celsius est de {resultat} degrés.")
else:
    resultat = valeur * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {resultat} degrés.")
