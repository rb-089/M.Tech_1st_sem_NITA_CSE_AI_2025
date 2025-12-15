// File name: QUEUE_06.java
import java.util.Arrays;
import java.util.Scanner;

public class QUEUE_06 {
    Scanner sc = new Scanner(System.in);
    int[] queue = new int[100]; // maximum queue size
    int front = -1, rear = -1;  // queue initially empty

    // 1. Enqueue (Insert)
    void enqueue() {
        if (rear == queue.length - 1) {
            System.out.println("Queue Overflow! Cannot insert new element.");
            return;
        }

        System.out.print("Enter element to enqueue: ");
        int val = sc.nextInt();

        if (front == -1) front = 0; // first insertion
        queue[++rear] = val;

        System.out.println(val + " inserted into the queue.");
    }

    // 2. Dequeue (Delete)
    void dequeue() {
        if (front == -1 || front > rear) {
            System.out.println("Queue Underflow! No elements to dequeue.");
            return;
        }

        int val = queue[front++];
        System.out.println(val + " removed from the queue.");

        if (front > rear) { // reset queue when empty
            front = rear = -1;
        }
    }

    // 3. Search for an element
    void search() {
        if (front == -1) {
            System.out.println("Queue is empty.");
            return;
        }

        System.out.print("Enter element to search: ");
        int val = sc.nextInt();
        boolean found = false;
        int pos = -1;

        for (int i = front; i <= rear; i++) {
            if (queue[i] == val) {
                pos = i - front + 1; // position in queue (1-based)
                found = true;
                break;
            }
        }

        if (found)
            System.out.println(val + " found at position " + pos + " in the queue.");
        else
            System.out.println(val + " not found in the queue.");
    }

    // 4. Display all elements
    void display() {
        if (front == -1) {
            System.out.println("Queue is empty.");
            return;
        }

        System.out.print("Queue elements (Front → Rear): ");
        for (int i = front; i <= rear; i++) {
            System.out.print(queue[i] + " ");
        }
        System.out.println();
    }

    // 5. Sort elements in ascending order
    void sort() {
        if (front == -1 || front == rear) {
            System.out.println("Not enough elements to sort.");
            return;
        }

        Arrays.sort(queue, front, rear + 1);
        System.out.println("Queue elements sorted in ascending order.");
    }

    // Main menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        QUEUE_06 q = new QUEUE_06();
        int choice;

        do {
            System.out.println("\n--- Queue Menu ---");
            System.out.println("1. Enqueue (Insert)");
            System.out.println("2. Dequeue (Delete)");
            System.out.println("3. Search Element");
            System.out.println("4. Display Queue");
            System.out.println("5. Sort Queue (Ascending)");
            System.out.println("6. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1 -> q.enqueue();
                case 2 -> q.dequeue();
                case 3 -> q.search();
                case 4 -> q.display();
                case 5 -> q.sort();
                case 6 -> System.out.println("Exiting program...");
                default -> System.out.println("Invalid choice! Please try again.");
            }
        } while (choice != 6);

        sc.close();
    }
}
