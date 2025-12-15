// File name: STACK_05.java
import java.util.Arrays;
import java.util.Scanner;

public class STACK_05 {
    Scanner sc = new Scanner(System.in);
    int[] stack = new int[100]; // Maximum stack size
    int top = -1; // Stack is initially empty

    // 1. Push (Insert)
    void push() {
        if (top == stack.length - 1) {
            System.out.println("Stack Overflow! Cannot push new element.");
            return;
        }
        System.out.print("Enter element to push: ");
        int val = sc.nextInt();
        stack[++top] = val;
        System.out.println(val + " pushed onto the stack.");
    }

    // 2. Pop (Delete)
    void pop() {
        if (top == -1) {
            System.out.println("Stack Underflow! No elements to pop.");
            return;
        }
        int val = stack[top--];
        System.out.println(val + " popped from the stack.");
    }

    // 3. Search for an element (from bottom)
    void search() {
        if (top == -1) {
            System.out.println("Stack is empty.");
            return;
        }

        System.out.print("Enter element to search: ");
        int val = sc.nextInt();
        boolean found = false;
        int pos = -1;

        for (int i = 0; i <= top; i++) {
            if (stack[i] == val) {
                pos = i + 1; // position from bottom (1-based)
                found = true;
                break;
            }
        }

        if (found)
            System.out.println(val + " found at position " + pos + " (from bottom).");
        else
            System.out.println(val + " not found in the stack.");
    }

    // 4. Sort elements in ascending order
    void sort() {
        if (top <= 0) {
            System.out.println("Not enough elements to sort.");
            return;
        }

        Arrays.sort(stack, 0, top + 1);
        System.out.println("Stack elements sorted in ascending order.");
    }

    // 5. Display stack (Top → Bottom)
    void display() {
        if (top == -1) {
            System.out.println("Stack is empty.");
            return;
        }

        System.out.println("Stack elements (Top → Bottom):");
        for (int i = top; i >= 0; i--) {
            System.out.println(stack[i]);
        }
    }

    // Main menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        STACK_05 s = new STACK_05();
        int choice;

        do {
            System.out.println("\n--- Stack Menu ---");
            System.out.println("1. Push (Insert)");
            System.out.println("2. Pop (Delete)");
            System.out.println("3. Search Element");
            System.out.println("4. Sort Stack (Ascending)");
            System.out.println("5. Display Stack");
            System.out.println("6. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1 -> s.push();
                case 2 -> s.pop();
                case 3 -> s.search();
                case 4 -> s.sort();
                case 5 -> s.display();
                case 6 -> System.out.println("Exiting program...");
                default -> System.out.println("Invalid choice! Please try again.");
            }
        } while (choice != 6);

        sc.close();
    }
}
