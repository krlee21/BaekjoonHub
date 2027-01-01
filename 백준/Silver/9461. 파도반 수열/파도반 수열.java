import java.util.ArrayList;
import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        long cnt = sc. nextLong();

        for (int j = 0; j < cnt; j++) {


            int N = sc.nextInt();


            ArrayList<Long> arr = new ArrayList<>();


            arr.add(1L);
            arr.add(1L);
            arr.add(1L);


            for (int i = 3; i < N; i++) {
                arr.add(arr.get(i - 2) + arr.get(i - 3));
            }

            System.out.println(arr.get(N-1));
            arr.clear();
        }
    }
}
