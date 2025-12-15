// File name: DIJKSTRA_11.java
import java.util.*;

class Edge {
    int dest, weight;
    Edge(int dest, int weight) {
        this.dest = dest;
        this.weight = weight;
    }
}

public class DIJKSTRA_11 {
    int vertices;
    ArrayList<Edge>[] adjList;

    // Constructor
    public DIJKSTRA_11(int v) {
        vertices = v;
        adjList = new ArrayList[v];
        for (int i = 0; i < v; i++)
            adjList[i] = new ArrayList<>();
    }

    // Add edge (undirected graph)
    void addEdge(int src, int dest, int weight) {
        adjList[src].add(new Edge(dest, weight));
        adjList[dest].add(new Edge(src, weight)); // remove if graph is directed
    }

    // Dijkstra's Algorithm
    void dijkstra(int start) {
        int[] dist = new int[vertices];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[start] = 0;

        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        pq.offer(new int[]{0, start});

        boolean[] visited = new boolean[vertices];

        while (!pq.isEmpty()) {
            int[] node = pq.poll();
            int currentDist = node[0];
            int u = node[1];

            if (visited[u]) continue;
            visited[u] = true;

            for (Edge edge : adjList[u]) {
                int v = edge.dest;
                int weight = edge.weight;

                if (!visited[v] && currentDist + weight < dist[v]) {
                    dist[v] = currentDist + weight;
                    pq.offer(new int[]{dist[v], v});
                }
            }
        }

        // Output shortest distances
        System.out.println("\nShortest distances from source vertex " + start + ":");
        for (int i = 0; i < vertices; i++) {
            if (dist[i] == Integer.MAX_VALUE)
                System.out.println("Vertex " + i + " : INF");
            else
                System.out.println("Vertex " + i + " : " + dist[i]);
        }
    }

    // Main method
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of vertices: ");
        int V = sc.nextInt();

        System.out.print("Enter number of edges: ");
        int E = sc.nextInt();

        DIJKSTRA_11 graph = new DIJKSTRA_11(V);

        System.out.println("Enter edges as: src dest weight");
        for (int i = 0; i < E; i++) {
            int src = sc.nextInt();
            int dest = sc.nextInt();
            int weight = sc.nextInt();
            graph.addEdge(src, dest, weight);
        }

        System.out.print("Enter source vertex: ");
        int start = sc.nextInt();

        graph.dijkstra(start);

        sc.close();
    }
}
