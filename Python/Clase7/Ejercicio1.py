"""
Ejercicio 1: Calcular estación del año
Pedir al usuario que ingrese un mes del año,
el valor debe ser entre 1 y 12,
luego le decimos en qué estación del año está:

Verano
21/12 al 21/03
1, 2, 3

Otoño
21/03 al 21/06
4, 5, 6

Invierno
21/06 al 21/09
7, 8, 9

Primavera
21/09 al 21/12
10, 11, 12
"""
mes = int(input("Ingrese un mes del año (1-12): "))

if mes >= 1 and mes <= 3:
    print("La estacion es Verano")

elif mes >= 4 and mes <= 6:
    print("La estacion es Otoño")

elif mes >= 7 and mes <= 9:
    print("La estacion es Invierno")

elif mes >= 10 and mes <= 12:
    print("La estacion es Primavera")

else:
    print("Mes invalido")