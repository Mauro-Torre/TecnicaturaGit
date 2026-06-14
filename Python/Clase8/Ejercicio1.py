"""
Ejercicio 1: Diseñar un programa que ingresando un año, nos devuelva
por consola si es un año bisisesto o no, repetir la accion
hasta que el usuario lo desida.
"""
opcion = " "

while opcion != "n":

    print("Comprobamos que año es bisiesto")
    anio = int(input("Ingrese el año: "))

    if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
        print("El año es bisiesto")
    else:
        print("El año no es bisiesto")

    opcion = (input("Desea comprobar otro año? s/n: "))

print("Fin del programa")