def tous_differents(liste):
    parcourus = []
    for i in liste:
        if i in parcourus:
            return False
        parcourus.append(i)
    return True

print(tous_differents([1, 5, 7, 9]))
print(tous_differents([2, 4, 5, 5, 7, 9]))