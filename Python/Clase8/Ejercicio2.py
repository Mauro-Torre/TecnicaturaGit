"""
Ejercicio 2: Calcular la suma de "N" primeros numeros
"""
n = int(input("Digite la cantidad de numeros a sumarse : "))
suma = 0

for i in range(1,n + 1):
    suma += i

print("La suma es: ",suma)
