numero= int(input("Ingresa unumeronúmero entero: "))

# Determinar signo
if numero> 0:
    print(f"El número {numero} es positivo.")
elif numero< 0:
    print(f"El número {numero} es negativo.")
else:
    print(f"El número {numero} es cero.")

# Determinar paridad
if numero% 2 == 0:
    print(f"El número {numero} es par.")
else:
    print(f"El número {numero} es impar.")