numero = int(input("Ingrese un numero entero positivo "))
for fila in range(1, numero + 1) :
    for num in range(1, fila + 1) :
        print(num, end=" ")
    print()