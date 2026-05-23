import math

radio = float(input("Ingrese el radio del círculo: "))
# Calculamos el área y la longitud
area = math.pi * (radio ** 2)
longitud = 2 * math.pi * radio

print(f"El área del círculo es: {area}")
print(f"La longitud de la circunferencia es: {longitud}")
