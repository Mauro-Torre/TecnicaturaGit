/* 
Ejercicio 1: Determinar si un alumno aprueba o reprueba un curso, sabiendo que
aprobara si su promedio de tres calificaciones es mayor o igual a 70
reprueba caso contrario.
*/
import java.util.Scanner;

public class EjercicioMier3 {
    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in);

        double nota1, nota2, nota3, promedio;

        System.out.print("Digite la primera calificación: ");
        nota1 = entrada.nextDouble();

        System.out.print("Digite la segunda calificación: ");
        nota2 = entrada.nextDouble();

        System.out.print("Digite la tercera calificación: ");
        nota3 = entrada.nextDouble();

        promedio = (nota1 + nota2 + nota3) / 3;

        if (promedio >= 70) {
            System.out.println("El alumno está aprobado con: " + promedio);
        } else {
            System.out.println("El alumno está desaprobado con: " + promedio);
        }

    }
}
