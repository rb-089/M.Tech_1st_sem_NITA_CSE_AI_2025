// File name: GRAPH_07.java
import java.util.Scanner;

public class GRAPH_07 {
    Scanner sc = new Scanner(System.in);
    int[][] adjMatrix = new int[20][20]; // adjacency matrix
    String[] nodes = new String[20];     // node names
    int nodeCount = 0;                   // total number of nodes

    // Check if node exists
    int findNode(String node) {
        for (int i = 0; i < nodeCount; i++) {
            if (nodes[i].equals(node))
                return i;
        }
        return -1;
    }

    // 1. Add node
    void addNode() {
        System.out.print("Enter node name: ");
        String node = sc.next();

        if (findNode(node) != -1) {
            System.out.println("Node already exists!");
            return;
        }

        nodes[nodeCount++] = node;
        System.out.println("Node '" + node + "' added successfully.");
    }

    // 2. Add edge (undirected)
    void addEdge() {
        System.out.print("Enter first node: ");
        String n1 = sc.next();
        System.out.print("Enter second node: ");
        String n2 = sc.next();

        int i = findNode(n1);
        int j = findNode(n2);

        if (i == -1 || j == -1) {
            System.out.println("Both nodes must exist before adding an edge!");
            return;
        }

        adjMatrix[i][j] = 1;
        adjMatrix[j][i] = 1; // undirected edge
        System.out.println("Edge added between " + n1 + " and " + n2);
    }

    // 3. Delete node
    void deleteNode() {
        System.out.print("Enter node to delete: ");
        String node = sc.next();
        int index = findNode(node);

        if (index == -1) {
            System.out.println("Node does not exist!");
            return;
        }

        // Shift node names
        for (int i = index; i < nodeCount - 1; i++) {
            nodes[i] = nodes[i + 1];
        }

        // Shift matrix rows
        for (int i = index; i < nodeCount - 1; i++) {
            for (int j = 0; j < nodeCount; j++) {
                adjMatrix[i][j] = adjMatrix[i + 1][j];
            }
        }

        // Shift matrix columns
        for (int j = index; j < nodeCount - 1; j++) {
            for (int i = 0; i < nodeCount; i++) {
                adjMatrix[i][j] = adjMatrix[i][j + 1];
            }
        }

        nodeCount--;
        System.out.println("Node '" + node + "' deleted successfully.");
    }

    // 4. Delete edge
    void deleteEdge() {
        System.out.print("Enter first node: ");
        String n1 = sc.next();
        System.out.print("Enter second node: ");
        String n2 = sc.next();

        int i = findNode(n1);
        int j = findNode(n2);

        if (i == -1 || j == -1) {
            System.out.println("Both nodes must exist before deleting an edge!");
            return;
        }

        if (adjMatrix[i][j] == 1) {
            adjMatrix[i][j] = 0;
            adjMatrix[j][i] = 0;
            System.out.println("Edge between " + n1 + " and " + n2 + " deleted.");
        } else {
            System.out.println("No edge exists between " + n1 + " and " + n2);
        }
    }

    // 5. Display graph (adjacency matrix)
    void display() {
        if (nodeCount == 0) {
            System.out.println("Graph is empty!");
            return;
        }

        System.out.println("\nAdjacency Matrix:");
        System.out.print("    ");

        for (int i = 0; i < nodeCount; i++) {
            System.out.print(nodes[i] + " ");
        }
        System.out.println();

        for (int i = 0; i < nodeCount; i++) {
            System.out.print(nodes[i] + " | ");
            for (int j = 0; j < nodeCount; j++) {
                System.out.print(adjMatrix[i][j] + "  ");
            }
            System.out.println();
        }
    }

    // Main Menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        GRAPH_07 g = new GRAPH_07();
        int choice;

        do {
            System.out.println("\n--- Graph Menu ---");
            System.out.println("1. Add Node");
            System.out.println("2. Add Edge");
            System.out.println("3. Delete Node");
            System.out.println("4. Delete Edge");
            System.out.println("5. Display Graph");
            System.out.println("6. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1 -> g.addNode();
                case 2 -> g.addEdge();
                case 3 -> g.deleteNode();
                case 4 -> g.deleteEdge();
                case 5 -> g.display();
                case 6 -> System.out.println("Exiting program...");
                default -> System.out.println("Invalid choice! Try again.");
            }
        } while (choice != 6);

        sc.close();
    }
}
