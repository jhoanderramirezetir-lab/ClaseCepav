precio = float(input("Ingrese el precio"))
descuento = float(input("Ingrese descuento"))

precio_final = precio - (precio * descuento / 100)
print(precio_final)