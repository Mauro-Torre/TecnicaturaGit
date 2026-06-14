"""
Ejercicio 3: Leer 10 números e imprimir cuántos son positivos,
cuántos negativos y cuántos neutros.
"""
positivos = 0
negativos = 0
neutros = 0

for i in range(10):
    num = int(input("Digite un número: "))
    if num > 0:
        positivos += 1
    elif num < 0:
        negativos += 1
    else:
        neutros += 1

print("La cantidad de positivos es:", positivos)
print("La cantidad de negativos es:", negativos)
print("La cantidad de neutros es:", neutros)
