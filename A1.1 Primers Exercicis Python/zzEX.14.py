#Inversor de text iterant la cadena

frase = "hola"

for i in range(len(frase)-1, -1, -1): #Recuerda que es: desde long(frase), hasta 0, con pasos de -1.
    print(frase[i])