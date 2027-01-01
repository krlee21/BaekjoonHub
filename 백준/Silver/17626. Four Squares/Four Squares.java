import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int k = sc.nextInt();
        int[] arr = new int[k + 1];

        for (int i = 1; i <= k; i++) {
            arr[i] = i;
        }

        arr[0] = 0;

        for (int i = 1; i <= k; i++) {
            for (int j = 1; j * j <= i; j++) {
                arr[i] = Math.min(arr[i], arr[i - j * j] + 1);
            }
        }

        System.out.println(arr[k]);
    }
}
