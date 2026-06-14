# Ejercicio Valor dentro de un rango
num = int(input("Ingrese un numero: "))
numMinimo = 0
numMaximo = 5
dentroRango = num >= numMinimo and num <= numMaximo
if dentroRango:
    print(f"El valor {num} esta dentro del rango")
else:
    print(f"El valor {num} no esta dentro del rango")