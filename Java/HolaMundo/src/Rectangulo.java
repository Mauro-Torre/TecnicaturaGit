import java.util.Scanner;

public class Rectangulo {
    
    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in);

        System.out.println("Digite el alto del rectangulo:");
        int alto = entrada.nextInt();

        System.out.println("Digite el ancho del rectangulo:");
        int ancho = entrada.nextInt();

        int area = alto * ancho;
        int perimetro = (alto + ancho) * 2;

        System.out.println("Area = " + area);
        System.out.println("Perimetro = " + perimetro);
    }
}

