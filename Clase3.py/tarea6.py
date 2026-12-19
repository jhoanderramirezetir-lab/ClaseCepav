frase = (input("Ingrese una frase ")). lower()
vocales = 0 
for caracter in frase :
    if caracter in "aeiou" :
        vocales += 1
print(vocales)