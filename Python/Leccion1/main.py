"""
miVariable = 3
print(miVariable)
miVariable = "hola a todos los alumnos de la tecnicatura"
print(miVariable)
miVariable = 3.5
print(miVariable)
x = 10
y = 2
z = x + y
print(id(x))
# Las literales se escriben x528 los ultimos 3 numeros del id
print(id(y))
print(id(z))

# Tipos int, float, String, Bool
x = 10
print(x)
print(type(x))
x = 14.5
print(x)
print(type(x))
x = "Hola Alumnos"
print(x)
print(type(x))
x = True
print(x)
print(type(x))
x = False
print(x)
print(type(x))

# Manejo de cadenas (String)
miGrupoFavorito = "Falling in Reverse:"
caracteristicas = "The Best Rock Band"
print("Mi grupo favorito es:", miGrupoFavorito, caracteristicas)

numero1 = "7"
numero2 = "8"
print(int(numero1) + int(numero2))

# Tipos Boleanos (bool)
miBooleano = 3 > 2
print(miBooleano)

if miBooleano:
    print("El resultado es verdadero")
else:
    print("El resultado es falso")

# Procesar la entrada del usuario
# Funcion input (entrada)
# resultado = input("Digite un numero: ")  # regresa un dato tipo string
# print(resultado)

# Conversion de la entrada de datos
numero1 = int(input("Escribe el primer numero: "))
numero2 = int(input("Escribe el segundo numero: "))
resultado = numero1 + numero2
print("El resultado de la suma es: ", resultado)
"""
"""
operandoA = 8
operandoB = 5
suma = operandoA + operandoB
#print("Resultado de la suma es:",suma)
print(f"El resultado de la suma es: {suma}")

resta = operandoA - operandoB
print(f"El resultado de la resta es: {resta}")

multiplicacion = operandoA * operandoB
print(f"El resultado de la multiplicacion es: {multiplicacion}")

division = operandoA / operandoB
print(f"El resultado de la division es: {division}")
dividendo = operandoA // operandoB
print(f"El resultado de la division (int) es: {dividendo}")
modulo = operandoA % operandoB
print(f"El resultado de la division o residuo (modulo) es: {modulo}")
exponente = operandoA ** operandoB
print(f"El resultado del exponente es: {exponente}")
"""
"""
alto = int(input("Proporciona el alto del rectangulo: "))
ancho = int(input("Proporciona el ancho del rectangulo: "))
area = alto * ancho
perimetro = (alto + ancho) * 2
print("Area: ", area)
print("Perimetro: ", perimetro)
"""
"""
miVariable3 = 10
print(miVariable3)

# Operadores de reasignacion
miVariable3 = miVariable3 + 1
print(miVariable3)

miVariable3 += 1
print(miVariable3)

# miVariable3 = miVariable3 - 2
miVariable3 -= 2
print(miVariable3)

# miVariable3 = miVariable3 * 3
miVariable3 *= 3
print(miVariable3)

# miVariable3 = miVariable3 / 2
miVariable3 /= 2
print(miVariable3)

# Operadores de Comparacion
d = 4
b = 2
resultado = d == b # Comprobamos si son iguales
print(resultado)

# Operador Diferente
resultado = d != b
print(resultado)

# Operador Mayor que
resultado = d > b
print(resultado)

# Operador Menor que
resultado = d < b
print(resultado)

# Operador Menor o Igual que
resultado = d <= b
print(resultado)

# Operador Mayor o Igual que
resultado = d >= b
print(resultado)
"""
"""
# Ejercicio par e impar
num = int(input("Ingrese un numero: "))
print(f"El residuo de la division es: {num % 2}")
if num % 2 == 0:
    print(f"El valor de num es: {num} es un numero PAR")
else:
    print(F"El valor de num es: {num} es un numero IMPAR")
"""
"""
# Ejercicio Determinar si es mayor de edad
edadAdulto= 18
edad = int(input("Ingrese su edad: "))
if edad >= edadAdulto:
    print(f"Su edad es: {edad} años, usted es mayor de edad")
else:
    print(f"Su edad es: {edad} años, usted es menor de edad")
"""
"""
# Operadores Logicos
a = True
b = True
resultado = a and b
print(resultado)

# Operador Or
resultado = b or a
print(resultado)

# Operador not
resultado = not a
print(resultado)
"""
"""
# Ejercicio Valor dentro de un rango
num = int(input("Ingrese un numero: "))
numMinimo = 0
numMaximo = 5
dentroRango = num >= numMinimo and num <= numMaximo
if dentroRango:
    print(f"El valor {num} esta dentro del rango")
else:
    print(f"El valor {num} no esta dentro del rango")
"""
"""
# Ejercicio con el operador or, Operador not
vacaciones = False
diaDescanso = False
if not (vacaciones or diaDescanso):
    print("Puede asistir al juego")
else:
    print("Tiene trabajo que hacer")
"""
"""
# Ejercicio: Rango entre 20 y 30 años
edad = int(input("Ingrese su edad: "))
# veinte = edad >= 20 and edad < 30
# print (veinte)
# treinta = edad >= 30 and edad < 40
# print (treinta)
# if veinte or treinta:
if (20 >= edad < 30) or (30 >= edad < 40): # Sintaxis simplificada del operador and
    print("Esta dentro del rango de los (20\'0) a (30\'0) años")
# if veinte :
#    print("Esta dentro del rango de los (20\'0) años")
#elif treinta :
#    print("Esta dentro del rango de los (30\'0) años")
else:
    print("No esta dentro del rango de los (20\'0) a (30\'0) años")
"""
"""
#Ejercicio el mayor de dos numeros
numero1 = int(input("digite el valor para el numero1: "))
numero2 = int(input("digite el valor para el numero2: "))

if numero1 > numero2:
    print("El numero mayor es el numero 1")
else:
    print("El numero mayor es el numero 2")
"""
"""
#Ejercicio tienda de libros
print("Ingre los siguientes datos del libro")
nombreLibro = input("Digite el nombre del libro: ")
idLibro = int(input("Digite el ID del libro: "))
precioLibro = float(input("Digite el precio del libro: "))
envioLibro = input("Indicar si el envio es gratuito (True/False): ")

if envioLibro == "True":
    envioLibro = True
elif envioLibro == "False":
    envioLibro = False
else:
    envioLibro = "El valor es incorrecto, debe escribir True/False"

print(f'''
        Nombre del Libro: {nombreLibro}
        ID del Libro: {idLibro}
        Precio del Libro: {precioLibro}
        Envio del Libro: {envioLibro}
''')
"""





