// File name: DFS_09.java
import java.util.Scanner;

public class DFS_09 {

    int[][] adjList = new int[20][20]; 
    int[] degree = new int[20];        
    int n, e;                          
    boolean[] visited = new boolean[20];

    // DFS traversal (recursive)
    void dfs(int v) {
        visited[v] = true;
        System.out.print(v + " ");

        for (int i = 0; i < degree[v]; i++) {
            int neighbor = adjList[v][i];
            if (!visited[neighbor]) {
                dfs(neighbor);
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        DFS_09 g = new DFS_09();

        System.out.print("Enter number of vertices: ");
        g.n = sc.nextInt();

        System.out.print("Enter number of edges: ");
        g.e = sc.nextInt();

        System.out.println("Enter each edge as a pair of vertices (e.g., 0 1):");
        for (int i = 0; i < g.e; i++) {
            int u = sc.nextInt();
            int v = sc.nextInt();

            g.adjList[u][g.degree[u]++] = v;
            g.adjList[v][g.degree[v]++] = u;
        }

        System.out.print("Enter starting vertex for DFS: ");
        int start = sc.nextInt();

        System.out.print("DFS Traversal: ");
        g.dfs(start);
        System.out.println();

        sc.close();
    }
}
