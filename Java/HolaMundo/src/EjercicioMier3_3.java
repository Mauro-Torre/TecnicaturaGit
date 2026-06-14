/*
Ejercicio 3: Leer 2 números, si son iguales que los multiplique,
si el primero es mayor que el segundo que los reste y si no que los sume.
*/
import java.util.Scanner;

public class EjercicioMier3_3 {
    public static void main(String[] args) {
        Scanner escaner = new Scanner(System.in);
        double num1, num2, resultado;

        System.out.print("Digite el primer número: ");
        num1 = escaner.nextDouble();

        System.out.print("Digite el segundo número: ");
        num2 = escaner.nextDouble();

        if (num1 == num2) {
            resultado = num1 * num2;
        } else if (num1 > num2) {
            resultado = num1 - num2;
        } else {
            resultado = num1 + num2;
        }
        
        System.out.println("El resultado es: " + resultado);

    }
}
