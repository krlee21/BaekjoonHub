import java.util.ArrayList;
import java.util.HashMap;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {

        HashMap<String, Integer> clothes = new HashMap<>();
        ArrayList<Integer> arr = new ArrayList<>();;
        Scanner sc = new Scanner(System.in);

        int cnt = sc.nextInt();



        for(int i = 0; i < cnt; i++){

            int res = 1;


            int clo_cnt = sc.nextInt();

            for(int j = 0; j < clo_cnt; j++){
                String name = sc.next();
                String type = sc.next();

                clothes.compute(type, (k, v) -> (v == null) ? 1 : v + 1);

            }

            for (String c : clothes.keySet()){
                int value = clothes.get(c);

                res *= (value + 1);;



            }

            clothes.clear();

            arr.add(res-1);


        }

        for (Integer i:arr){
            System.out.println(i);
        }
    }
}