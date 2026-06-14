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