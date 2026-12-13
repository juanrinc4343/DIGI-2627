#Imprimeix la posició quan la trobi.
textdna =  "atggatcattta"
contador_de_a = 0

for i in range(0, len(textdna)):
    if textdna[i] == "a":
        print(i + 1)

