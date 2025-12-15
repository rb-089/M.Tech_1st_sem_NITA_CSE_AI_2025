// File name: SLL_01.java
import java.util.Scanner;

class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
        this.next = null;
    }
}

public class SLL_01 {
    Node head = null;
    Scanner sc = new Scanner(System.in);

    // 1. Insert a node at the end
    void insertAtEnd() {
        System.out.print("Enter value to insert: ");
        int val = sc.nextInt();
        Node newNode = new Node(val);

        if (head == null) {
            head = newNode;
        } else {
            Node temp = head;
            while (temp.next != null) {
                temp = temp.next;
            }
            temp.next = newNode;
        }
        System.out.println(val + " inserted at the end.");
    }

    // 2. Delete a node by value
    void deleteByValue() {
        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Enter value to delete: ");
        int val = sc.nextInt();

        if (head.data == val) {
            head = head.next;
            System.out.println(val + " deleted from the list.");
            return;
        }

        Node temp = head;
        Node prev = null;

        while (temp != null && temp.data != val) {
            prev = temp;
            temp = temp.next;
        }

        if (temp == null) {
            System.out.println(val + " not found in the list.");
        } else {
            prev.next = temp.next;
            System.out.println(val + " deleted from the list.");
        }
    }

    // 3. Traverse (display)
    void traverse() {
        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Linked List: ");
        Node temp = head;
        while (temp != null) {
            System.out.print(temp.data + " ");
            temp = temp.next;
        }
        System.out.println();
    }

    // 4. Search for an element
    void search() {
        if (head == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Enter value to search: ");
        int val = sc.nextInt();
        Node temp = head;
        int pos = 1;
        boolean found = false;

        while (temp != null) {
            if (temp.data == val) {
                System.out.println(val + " found at position " + pos);
                found = true;
                break;
            }
            temp = temp.next;
            pos++;
        }

        if (!found) {
            System.out.println(val + " not found in the list.");
        }
    }

    // 5. Sort the linked list in ascending order
    void sortList() {
        if (head == null || head.next == null) {
            System.out.println("List is too short to sort.");
            return;
        }

        Node current = head;
        Node index = null;
        int temp;

        while (current != null) {
            index = current.next;

            while (index != null) {
                if (current.data > index.data) {
                    temp = current.data;
                    current.data = index.data;
                    index.data = temp;
                }
                index = index.next;
            }
            current = current.next;
        }
        System.out.println("List sorted in ascending order.");
    }

    // Main menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        SLL_01 list = new SLL_01();

        int choice;
        do {
            System.out.println("\n--- Singly Linked List Menu ---");
            System.out.println("1. Insert at End");
            System.out.println("2. Delete by Value");
            System.out.println("3. Traverse");
            System.out.println("4. Search Element");
            System.out.println("5. Sort List");
            System.out.println("6. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1:
                    list.insertAtEnd();
                    break;
                case 2:
                    list.deleteByValue();
                    break;
                case 3:
                    list.traverse();
                    break;
                case 4:
                    list.search();
                    break;
                case 5:
                    list.sortList();
                    break;
                case 6:
                    System.out.println("Exiting program...");
                    break;
                default:
                    System.out.println("Invalid choice! Please try again.");
            }
        } while (choice != 6);

        sc.close();
    }
}
