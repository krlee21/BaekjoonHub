import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int k = sc.nextInt();
        int[] arr = new int[k + 1];

        arr[0] = 1;
        arr[1] = 1;

        System.out.println(fibonacci(k, arr));
    }

    public static int fibonacci(int n, int[] arr) {
        if (arr[n] > 0) {
            return arr[n];
        }

       
        arr[n] = (fibonacci(n - 1, arr) + fibonacci(n - 2, arr) + arr[n - 2]) % 10007;

        return arr[n];
    }
}
