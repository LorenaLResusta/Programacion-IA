import java.nio.file.*;
import java.io.*;

public class Contar {
    public static void main(String[] args) throws IOException {
        long t = System.nanoTime();
        int[] horas = new int[24];
        try (BufferedReader r = Files.newBufferedReader(Path.of("datos/viajes.csv"))) {
            r.readLine();                                   // cabecera
            String linea;
            while ((linea = r.readLine()) != null) {
                String inicio = linea.split(",")[5];
                horas[Integer.parseInt(inicio.substring(11, 13))]++;
            }
        }
        System.out.println(java.util.Arrays.toString(horas));
        System.out.printf("%d ms%n", (System.nanoTime() - t) / 1_000_000);
    }
}
