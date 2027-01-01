import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.*;

public class Main {

    static ArrayList<Integer>[] array;

    private static int N;

    public static void main(String[] args) throws IOException {

        BufferedReader bf = new BufferedReader(new InputStreamReader(System.in));

        StringTokenizer a = new StringTokenizer(bf.readLine());




        N = Integer.parseInt(a.nextToken());
        int M = Integer.parseInt(a.nextToken());
        int V = Integer.parseInt(a.nextToken());

        boolean[] boolArray = new boolean[N+1];

        array = new ArrayList[N+1];

        for (int i = 0; i < N+1; i++) {
            array[i] = new ArrayList<>();
        }

        for (int i = 1; i <= M; i++) {

        a = new StringTokenizer(bf.readLine());
        int v1 = Integer.parseInt(a.nextToken());
        int v2 = Integer.parseInt(a.nextToken());


        array[v1].add(v2);
        array[v2].add(v1);

        array[v1].sort(new Comparator<Integer>() {
            @Override
            public int compare(Integer o1, Integer o2) {
                return o1-o2;
            }
        });

        array[v2].sort(new Comparator<Integer>() {
            @Override
            public int compare(Integer o1, Integer o2) {
                return o1-o2;
            }
        });




        }

        dfs(V, boolArray);
        System.out.print("\n");
        bfs(V);


    }

    private static void bfs(int start) {

        Queue<Integer> q = new LinkedList<>();

        boolean[] visited = new boolean[N + 1];

        q.add(start);
        visited[start] = true;

        while (!q.isEmpty()) {

            int index = q.poll();

            System.out.print(index + " ");

            for (int i : array[index]) {

                if (!visited[i]) {
                    visited[i] = true;
                    q.add(i);
                }

            }

        }


    }

    private static void dfs(int n, boolean[] b) {

        System.out.print(n + " ");

        b[n] = true;

        for (int x : array[n]) {
            if (!b[x]) {
                dfs(x, b);
            }
        }



    }

}
