import java.util.Scanner;

public class Ejercicio3 {
    public static void main(String[] args) {
        // Solicitar las calificaciones
        try (Scanner entrada = new Scanner(System.in)) {
            // Solicitar las calificaciones
            System.out.print("Ingrese la nota de participación: ");
            double participacion = entrada.nextDouble();
            
            System.out.print("Ingrese la nota del primer examen parcial: ");
            double parcial1 = entrada.nextDouble();
            
            System.out.print("Ingrese la nota del segundo examen parcial: ");
            double parcial2 = entrada.nextDouble();
            
            System.out.print("Ingrese la nota del examen final: ");
            double examenFinal = entrada.nextDouble();
            
            // Calcular la calificación final
            double notaFinal = (participacion * 0.10)
                    + (parcial1 * 0.25)
                    + (parcial2 * 0.25)
                    + (examenFinal * 0.40);
            
            // Mostrar resultado
            System.out.println("La calificación final del estudiante es: " + notaFinal);
        }
    }
}