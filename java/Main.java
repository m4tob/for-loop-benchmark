import java.io.FileWriter;
import java.io.IOException;
import java.util.Random;

public class Main {
    static int[] ITERATIONS = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800, 3000, 3250, 3500, 3750, 4000, 4250, 4500, 4750, 5000};
    static Random rand = new Random();

    static int random() {
        return rand.nextInt(100) + 1;
    }

    static void benchmark(String name, Runnable func) {
        long start = System.currentTimeMillis();
        func.run();
        long end = System.currentTimeMillis();
        System.out.println(name + ": " + (end - start) + " ms");
    }

    public static void main(String[] args) {

        for (int n : ITERATIONS) {
            System.out.println("\n--- Java | Iterações: " + n + " ---");

            benchmark("Loop 1 - Soma", () -> {
                int total = 0;
                for (int i = 0; i < n; i++) {
                    total += random() + random();
                }
            });

            benchmark("Loop 2 - Log arquivo", () -> {
                try (FileWriter fw = new FileWriter("java_log.txt", true)) {
                    for (int i = 0; i < n; i++) {
                        fw.write((random() + random()) + "\n");
                    }
                } catch (IOException e) {
                    e.printStackTrace();
                }
            });

            benchmark("Loop 3 - Delay", () -> {
                int total = 0;
                for (int i = 0; i < n; i++) {
                    total += random() + random();
                    try {
                        Thread.sleep(rand.nextInt(80) + 20);
                    } catch (InterruptedException ignored) {}
                }
            });
        }
    }
}