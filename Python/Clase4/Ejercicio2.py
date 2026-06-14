# Ejercicio par e impar
num = int(input("Ingrese un numero: "))
print(f"El residuo de la division es: {num % 2}")
if num % 2 == 0:
    print(f"El valor de num es: {num} es un numero PAR")
else:
    print(F"El valor de num es: {num} es un numero IMPAR")