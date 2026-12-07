a, b, c, mediane = 0, 0, 0, 0
a = input("Quel est le premier nombre? ")
b = input("Quel est le deuxieme nombre? ")
c = input("Quel est le troisieme nombre? ")

if (b <= a <= c) or (c <= a <= b):
    mediane = a
elif (a <= b <= c) or (c <= b <= a):
    mediane = b
else:
    mediane = c

print(f"La médiane est : {mediane}")