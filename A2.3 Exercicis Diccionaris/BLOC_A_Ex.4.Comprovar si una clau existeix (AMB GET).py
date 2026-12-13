capital = {
    "Itàlia" : "Roma"
}
pais_escrit = input("Escriu un país: ")

print(capital.get(pais_escrit, "No tinc aquest país"))