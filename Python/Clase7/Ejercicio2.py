"""
Ejercicio 4: Etapas de Vida
Haremos un programa que cuando el usuario ingrese su edad,
le diga, o imprima la etapa de su vida en una breve oración:

0 a 10 = La infancia es increíble y bella
10 a 19 = Tienes muchos cambios, mucho que estudiar
20 a 29 = Amor y comienza el trabajo
Para las siguientes etapas, deberás completarlo...
"""
edad = int(input("Ingrese su edad: "))

if edad >= 0 and edad <= 10:
    print("La infancia es increible y bella")

elif edad >= 11 and edad <= 19:
    print("Tienes muchos cambios, mucho que estudiar")

elif edad >= 20 and edad <= 29:
    print("Amor y comienza el trabajo")

elif edad >= 30 and edad <= 59:
    print("Etapa de mucho trabajo y resposabilidades")

elif edad >= 60:
    print("Tiempo de descansar y disfrutar la vida")

else:
    print("Edad invalida")