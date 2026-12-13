 # Compta quantes vegades apareix un determinat valor dins d’una llista.

llista_nums = [2, 7, 4, 5, 1, 8, 3, 9, 6, 10]
numero = int(input("Insereix el nombre que vols consultar: "))
contador = 0

for i in llista_nums:
    if i == numero:
        contador += 1

print("El teu nombre apareix ", contador, "vegades")