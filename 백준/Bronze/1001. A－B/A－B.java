import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        
        int[] array = new int[2];
        
        for(int i = 0; i < 2; i++) {
            array[i] = sc.nextInt();
        }
        
        System.out.println(array[0]-array[1]);
    }
}