import java.util.Scanner;

public class Ejercicio6 {
    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in);

        double dolarsGuillermo, dolarsLuis, dolarsJuan, total;

        System.out.print("Ingrese la cantidad de dólares que tiene Guillermo: ");
        dolarsGuillermo = entrada.nextDouble();
        dolarsLuis = dolarsGuillermo / 2;
        dolarsJuan = (dolarsGuillermo + dolarsLuis) / 2;
        total = dolarsGuillermo + dolarsLuis + dolarsJuan;
        System.out.println("\n--- Resultados ---");
        System.out.println("Guillermo tiene: $" + dolarsGuillermo);
        System.out.println("Luis tiene: $" + dolarsLuis);
        System.out.println("Juan tiene: $" + dolarsJuan);
        System.out.println("El dinero total entre los tres es: $" + total);
    }
}
