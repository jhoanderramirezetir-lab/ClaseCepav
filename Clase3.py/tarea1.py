import random
numero_secreto = random.randint(1, 100)
numero_de_usuario = int(input("Ingrese un numero"))
while numero_de_usuario != numero_secreto :
    if numero_de_usuario < numero_secreto :
        print("El numero secreto es mayor")
    else :
        print ("El numero secreto es menor")
    numero_de_usuario = int(input("Intenta de nuevo"))
print("Llegaste exacto")