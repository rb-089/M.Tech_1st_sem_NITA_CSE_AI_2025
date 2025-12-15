// File name: BFS_08.java
import java.util.Scanner;

public class BFS_08 {

    // Adjacency list implemented using 2D array
    int[][] adjList = new int[20][20]; 
    int[] degree = new int[20];        
    int n, e;                          

    // BFS traversal
    void bfs(int start) {
        boolean[] visited = new boolean[n];
        int[] queue = new int[50];
        int front = 0, rear = 0;

        visited[start] = true;
        queue[rear++] = start;

        System.out.print("BFS Traversal: ");

        while (front < rear) {
            int current = queue[front++]; 
            System.out.print(current + " ");

            for (int i = 0; i < degree[current]; i++) {
                int neighbor = adjList[current][i];
                if (!visited[neighbor]) {
                    visited[neighbor] = true;
                    queue[rear++] = neighbor; 
                }
            }
        }
        System.out.println();
    }

    // Main function
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        BFS_08 g = new BFS_08();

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

        System.out.print("Enter starting vertex for BFS: ");
        int start = sc.nextInt();

        g.bfs(start);

        sc.close();
    }
}
