import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.IOException;

public class Main {

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

      
        String[] firstLine = br.readLine().split(" ");
        int a = Integer.parseInt(firstLine[0]);
        int b = Integer.parseInt(firstLine[1]);


        int[] arr = new int[a + 1];
        int[] Sum = new int[a + 1];

        String[] arrElements = br.readLine().split(" ");
        for (int i = 1; i <= a; i++) {
            arr[i] = Integer.parseInt(arrElements[i - 1]);
            Sum[i] = Sum[i - 1] + arr[i];
        }


        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < b; i++) {
            String[] range = br.readLine().split(" ");
            int c = Integer.parseInt(range[0]);
            int d = Integer.parseInt(range[1]);

            int result = Sum[d] - Sum[c - 1];
            sb.append(result).append("\n");
        }


        System.out.print(sb);

        br.close();
    }
}
