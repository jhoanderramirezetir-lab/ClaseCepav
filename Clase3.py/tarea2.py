import random
opciones = ["piedra" , "papel" , "tijera"]
maquina = random.choice(opciones)
jugador = (input("elegir opcion:")).lower()
print(maquina)
if jugador == maquina :
    print("empate")
elif(jugador == "tijera" and maquina == "papel") or (jugador == "piedra" and maquina == "tijera") or (jugador == "papel" and maquina == "piedra") :
    print("ganaste")
else :
    print("perdiste")