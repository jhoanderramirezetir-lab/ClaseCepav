password = input("Ingrese una contraseña ")

mayuscula = False
minuscula = False
numero = False
especial = False

for c in password:
    if c.isupper():
        mayuscula = True
    elif c.islower():
        minuscula = True
    elif c.isdigit():
        numero = True
    elif not c.isalnum():
        especial = True

longitud_ok = len(password) >= 8

if longitud_ok and mayuscula and minuscula and numero and especial:
    print("Contraseña válida")
else:
    print("Contraseña no válida. Faltan:")
    if not longitud_ok:
        print("- Tener al menos 8 caracteres")
    if not mayuscula:
        print("- Tener al menos una letra mayúscula")
    if not minuscula:
        print("- Tener al menos una letra minúscula")
    if not numero:
        print("- Tener al menos un número")
    if not especial:
        print("- Tener al menos un carácter especial")