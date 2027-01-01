
import java.util.Scanner;

public class Main {


    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);
        int k = sc.nextInt();
        long[] arr = new long[k+1];

        arr[0] = 1L;
        arr[1] = 1L;

        System.out.println(fibonacci(k, arr));
    }

    public static int fibonacci(int n, long[] arr) {

        if (arr[n] > 0){
            return Math.toIntExact(arr[n])%10007;
        }
        arr[n] = fibonacci(n-1, arr) + fibonacci(n-2, arr);
        return Math.toIntExact(arr[n])%10007;
    }
}
