// File name: MST_10.java
import java.util.Scanner;

public class MST_10 {

    int[][] cost = new int[20][20]; // adjacency matrix for weights
    int n, e;                       // number of vertices and edges

    // ---------- PRIM'S ALGORITHM ----------
    void prims(int start) {
        int[] visited = new int[n];
        int[] parent = new int[n];
        int[] key = new int[n];

        for (int i = 0; i < n; i++) {
            key[i] = 9999;
            visited[i] = 0;
            parent[i] = -1;
        }

        key[start] = 0;
        int totalCost = 0;

        for (int count = 0; count < n - 1; count++) {
            int u = -1, min = 9999;

            // Pick minimum key vertex not yet selected
            for (int v = 0; v < n; v++) {
                if (visited[v] == 0 && key[v] < min) {
                    min = key[v];
                    u = v;
                }
            }

            visited[u] = 1;

            for (int v = 0; v < n; v++) {
                if (cost[u][v] != 0 && visited[v] == 0 && cost[u][v] < key[v]) {
                    parent[v] = u;
                    key[v] = cost[u][v];
                }
            }
        }

        System.out.println("\n--- Prim's MST ---");
        for (int i = 0; i < n; i++) {
            if (parent[i] != -1) {
                System.out.println(parent[i] + " - " + i + " : " + cost[i][parent[i]]);
                totalCost += cost[i][parent[i]];
            }
        }
        System.out.println("Total Minimum Cost (Prim's) = " + totalCost);
    }

    // ---------- KRUSKAL'S ALGORITHM ----------
    int find(int[] parent, int i) {
        while (parent[i] != i)
            i = parent[i];
        return i;
    }

    void union(int[] parent, int i, int j) {
        int a = find(parent, i);
        int b = find(parent, j);
        parent[a] = b;
    }

    void kruskal() {
        int[][] edges = new int[100][3];
        int k = 0;

        // Build edge list
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (cost[i][j] != 0) {
                    edges[k][0] = i;
                    edges[k][1] = j;
                    edges[k][2] = cost[i][j];
                    k++;
                }
            }
        }

        // Sort edges by weight
        for (int i = 0; i < k - 1; i++) {
            for (int j = 0; j < k - i - 1; j++) {
                if (edges[j][2] > edges[j + 1][2]) {
                    int temp0 = edges[j][0];
                    int temp1 = edges[j][1];
                    int temp2 = edges[j][2];
                    edges[j][0] = edges[j + 1][0];
                    edges[j][1] = edges[j + 1][1];
                    edges[j][2] = edges[j + 1][2];
                    edges[j + 1][0] = temp0;
                    edges[j + 1][1] = temp1;
                    edges[j + 1][2] = temp2;
                }
            }
        }

        int[] parent = new int[n];
        for (int i = 0; i < n; i++)
            parent[i] = i;

        int totalCost = 0, edgeCount = 0;

        System.out.println("\n--- Kruskal's MST ---");
        for (int i = 0; i < k && edgeCount < n - 1; i++) {
            int u = edges[i][0];
            int v = edges[i][1];
            int w = edges[i][2];

            int setU = find(parent, u);
            int setV = find(parent, v);

            if (setU != setV) {
                System.out.println(u + " - " + v + " : " + w);
                totalCost += w;
                union(parent, setU, setV);
                edgeCount++;
            }
        }

        System.out.println("Total Minimum Cost (Kruskal's) = " + totalCost);
    }

    // ---------- MAIN ----------
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        MST_10 g = new MST_10();

        System.out.print("Enter number of vertices: ");
        g.n = sc.nextInt();

        System.out.print("Enter number of edges: ");
        g.e = sc.nextInt();

        // Initialize cost matrix
        for (int i = 0; i < g.n; i++)
            for (int j = 0; j < g.n; j++)
                g.cost[i][j] = 0;

        System.out.println("Enter edges as: u v weight");
        for (int i = 0; i < g.e; i++) {
            int u = sc.nextInt();
            int v = sc.nextInt();
            int w = sc.nextInt();
            g.cost[u][v] = w;
            g.cost[v][u] = w;
        }

        System.out.print("Enter starting vertex for Prim's: ");
        int start = sc.nextInt();
        g.prims(start);

        g.kruskal();

        sc.close();
    }
}
