poma = {
    'p': 1, #0
    'o': 1, 
    'm': 1, 
    'a': 1 #3
}

banana = {
    'b': 1, 
    'a': 3, 
    'n': 2}

print("Paraules: poma, banana")
elecció_paraula = input("Escull una paraula:")
elecció_lletra = input("Escull una lletra per saber-ne el número de vegades repetida:")

print(elecció_paraula.get(elecció_lletra))


