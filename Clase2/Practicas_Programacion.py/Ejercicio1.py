num1 = float(input("Ingrese el primer numero"))
num2 = float(input("Ingrese el segundo numero"))
operador = input("Ingrese el operador (+, -, *, /): ")
if operador == "+":
    resultado = num1 + num2
elif operador == "-":
    resultado = num1 - num2
elif operador == "*":
    resultado = num1 * num2
elif operador == "/":
    resultado = num1 / num2
print(resultado)