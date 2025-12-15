// File name: DLL_02.java
import java.util.Scanner;

class Node {
    int data;
    Node prev, next;

    Node(int data) {
        this.data = data;
        this.prev = this.next = null;
    }
}

public class DLL_02 {
    Node head = null;
    Node tail = null;
    Scanner sc = new Scanner(System.in);

    // 1. Insert a node at the end
    void insertAtEnd() {
        System.out.print("Enter value to insert: ");
        int val = sc.nextInt();
        Node newNode = new Node(val);

        if (head == null) {
            head = tail = newNode;
        } else {
            tail.next = newNode;
            newNode.prev = tail;
            tail = newNode;
        }

        System.out.println(val + " inserted at the end.");
    }

    // 2. Delete a node by its value
    void deleteByValue() {
        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Enter value to delete: ");
        int val = sc.nextInt();
        Node temp = head;

        while (temp != null && temp.data != val) {
            temp = temp.next;
        }

        if (temp == null) {
            System.out.println(val + " not found in the list.");
            return;
        }

        if (temp == head) {
            head = head.next;
            if (head != null)
                head.prev = null;
            else
                tail = null;
        } else if (temp == tail) {
            tail = tail.prev;
            tail.next = null;
        } else {
            temp.prev.next = temp.next;
            temp.next.prev = temp.prev;
        }

        System.out.println(val + " deleted from the list.");
    }

    // 3. Traverse forward (head → tail)
    void traverseForward() {
        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("List (Forward): ");
        Node temp = head;
        while (temp != null) {
            System.out.print(temp.data + " ");
            temp = temp.next;
        }
        System.out.println();
    }

    // 4. Traverse reverse (tail → head)
    void traverseReverse() {
        if (tail == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("List (Reverse): ");
        Node temp = tail;
        while (temp != null) {
            System.out.print(temp.data + " ");
            temp = temp.prev;
        }
        System.out.println();
    }

    // 5. Search for an element
    void searchElement() {
        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Enter value to search: ");
        int val = sc.nextInt();
        Node temp = head;
        int pos = 1;

        while (temp != null) {
            if (temp.data == val) {
                System.out.println(val + " found at position " + pos);
                return;
            }
            temp = temp.next;
            pos++;
        }

        System.out.println(val + " not found in the list.");
    }

    // 6. Sort the list (ascending)
    void sortList() {
        if (head == null || head.next == null) {
            System.out.println("List is too short to sort.");
            return;
        }

        for (Node i = head; i.next != null; i = i.next) {
            for (Node j = i.next; j != null; j = j.next) {
                if (i.data > j.data) {
                    int temp = i.data;
                    i.data = j.data;
                    j.data = temp;
                }
            }
        }
        System.out.println("List sorted in ascending order.");
    }

    // Main Menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        DLL_02 list = new DLL_02();

        int choice;
        do {
            System.out.println("\n--- Doubly Linked List Menu ---");
            System.out.println("1. Insert at End");
            System.out.println("2. Delete by Value");
            System.out.println("3. Traverse (Forward)");
            System.out.println("4. Traverse (Reverse)");
            System.out.println("5. Search Element");
            System.out.println("6. Sort List");
            System.out.println("7. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1 -> list.insertAtEnd();
                case 2 -> list.deleteByValue();
                case 3 -> list.traverseForward();
                case 4 -> list.traverseReverse();
                case 5 -> list.searchElement();
                case 6 -> list.sortList();
                case 7 -> System.out.println("Exiting program...");
                default -> System.out.println("Invalid choice! Please try again.");
            }
        } while (choice != 7);

        sc.close();
    }
}
