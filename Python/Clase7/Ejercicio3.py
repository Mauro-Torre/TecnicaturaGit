"""
Ejercicio 3: Sistema de Calificaciones
El objetivo del programa será crear un sistema de calificaciones de la siguiente manera:
Le pedimos al usuario que ingrese un valor del 0 al 10.
Luego si ingresó 9 o 10 imprimimos A
Entre 8 y menor a 9 imprimimos B
Entre 7 y menor a 8 imprimimos C
Entre 6 y menor a 7 imprimimos D
Entre 0 y menor a 6 imprimimos F
De lo contrario el valor ingresado es incorrecto
"""
nota = float(input("Ingrese una nota del 0 al 10: "))

if nota >= 9 and nota <= 10:
    print("A")

elif nota >= 8 and nota < 9:
    print("B")

elif nota >= 7 and nota < 8:
    print("C")

elif nota >= 6 and nota < 7:
    print("D")

elif nota >= 0 and nota < 6:
    print("F")

else:
    print("El valor ingresado es incorrecto")