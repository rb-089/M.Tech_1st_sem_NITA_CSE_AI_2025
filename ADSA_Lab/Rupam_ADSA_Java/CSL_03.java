// File name: CSL_03.java
import java.util.Scanner;

class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
        this.next = null;
    }
}

public class CSL_03 {
    Node last = null;  // Points to the last node
    Scanner sc = new Scanner(System.in);

    // 1. Insert a node at the end
    void insertAtEnd() {
        System.out.print("Enter value to insert: ");
        int val = sc.nextInt();
        Node newNode = new Node(val);

        if (last == null) {
            last = newNode;
            last.next = last; // Point to itself
        } else {
            newNode.next = last.next; // New node → first node
            last.next = newNode;      // Old last → new node
            last = newNode;           // Update last
        }

        System.out.println(val + " inserted at the end.");
    }

    // 2. Delete a node by value
    void deleteByValue() {
        if (last == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Enter value to delete: ");
        int val = sc.nextInt();

        Node current = last.next;
        Node prev = last;
        boolean found = false;

        do {
            if (current.data == val) {
                found = true;

                // Case 1: Only one node
                if (current == last && current.next == last) {
                    last = null;
                }
                // Case 2: Delete first node
                else if (current == last.next) {
                    last.next = current.next;
                }
                // Case 3: Delete last node
                else if (current == last) {
                    prev.next = current.next;
                    last = prev;
                }
                // Case 4: Middle node
                else {
                    prev.next = current.next;
                }

                System.out.println(val + " deleted from the list.");
                break;
            }

            prev = current;
            current = current.next;

        } while (current != last.next);

        if (!found) {
            System.out.println(val + " not found in the list.");
        }
    }

    // 3. Traverse
    void traverse() {
        if (last == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Circular List Elements: ");
        Node temp = last.next;

        do {
            System.out.print(temp.data + " ");
            temp = temp.next;
        } while (temp != last.next);

        System.out.println();
    }

    // 4. Search element
    void searchElement() {
        if (last == null) {
            System.out.println("List is empty.");
            return;
        }

        System.out.print("Enter value to search: ");
        int val = sc.nextInt();

        Node temp = last.next;
        int pos = 1;
        boolean found = false;

        do {
            if (temp.data == val) {
                System.out.println(val + " found at position " + pos);
                found = true;
                break;
            }
            temp = temp.next;
            pos++;
        } while (temp != last.next);

        if (!found) {
            System.out.println(val + " not found in the list.");
        }
    }

    // 5. Sort the circular linked list
    void sortList() {
        if (last == null || last.next == last) {
            System.out.println("List is too short to sort.");
            return;
        }

        Node current = last.next;
        Node index;
        int temp;

        do {
            index = current.next;

            while (index != last.next) {
                if (current.data > index.data) {
                    temp = current.data;
                    current.data = index.data;
                    index.data = temp;
                }
                index = index.next;
            }
            current = current.next;

        } while (current.next != last.next);

        System.out.println("List sorted in ascending order.");
    }

    // Main menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        CSL_03 list = new CSL_03();

        int choice;
        do {
            System.out.println("\n--- Circular Singly Linked List Menu ---");
            System.out.println("1. Insert at End");
            System.out.println("2. Delete by Value");
            System.out.println("3. Traverse");
            System.out.println("4. Search Element");
            System.out.println("5. Sort List");
            System.out.println("6. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1 -> list.insertAtEnd();
                case 2 -> list.deleteByValue();
                case 3 -> list.traverse();
                case 4 -> list.searchElement();
                case 5 -> list.sortList();
                case 6 -> System.out.println("Exiting program...");
                default -> System.out.println("Invalid choice! Try again.");
            }
        } while (choice != 6);

        sc.close();
    }
}
