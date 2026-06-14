# Tipos int, float, string, bool
x = 10
print(x)
print(type(x))
x = 14.5
print(x)
print(type(x))
x = "Hola alumnos"
print(x)
print(type(x))
x = True
print(x)
print(type(x))
x = False
print(x)
print(type(x))

# Manejo de cadenas (String)
miGrupoFavorito = "The Letter Black:"
caracteristicasGrupo = "The Best Rock Band"
print("Mi grupo favorito es:", miGrupoFavorito, caracteristicasGrupo)

primNum = "7"
seguNum = "8"
print(int(primNum) + int(seguNum))

# Tipos booleanos (Bool)
miBooleano = 3 > 2
print(miBooleano)

if miBooleano:
    print("El resultado es verdadero")
else:
    print("El resultado es falso")

# Procesar la entrada del usuario
# función input
#resultado = input("Digite un numero: ") # Regresa un dato tipo String
#print(resultado)

# Conversion de la entrada de datos
numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))
resultado = numero1 + numero2
print("El resultado de la suma es:", resultado)