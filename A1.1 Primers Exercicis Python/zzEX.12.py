#Imprimeix la posició quan la trobi.
text =  "Hello World"
text2 = "Hola mon!!!" 

contador_de_a = 0

for i in range(0, len(text)):
    if text[i] == text2[i]:
        print("Pos.", i+1, " - Són iguals")

