/* 
Ejercicio 2: En un almacén se hace un 20% de descuento a los clientes 
cuya compra supere los $100. ¿Cuál será la cantidad que pagará una persona por su compra?
*/ 

import java.util.Scanner;

public class EjercicioMier3_2 {
    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in);
        double compra, descuento, precioFinal;

        System.out.print("Digite la cantidad a pagar: ");
        compra = entrada.nextDouble();

        if (compra > 100) {
            descuento = compra * 0.2;
        } else {
            descuento = 0;
        }

        precioFinal = compra - descuento;
        System.out.println("El precio a pagar es: " + precioFinal);

    }
}

