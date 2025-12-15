// File name: ARRAY_04.java
import java.util.Arrays;
import java.util.Scanner;

public class ARRAY_04 {
    Scanner sc = new Scanner(System.in);
    int[] arr = new int[100];  // Maximum array size
    int size = 0;              // Current number of elements

    // 1. Insert element at the end
    void insertAtEnd() {
        if (size == arr.length) {
            System.out.println("Array is full. Cannot insert new element.");
            return;
        }
        System.out.print("Enter element to insert: ");
        int val = sc.nextInt();
        arr[size] = val;
        size++;
        System.out.println(val + " inserted at the end of the array.");
    }

    // 2. Delete element by its value
    void deleteByValue() {
        if (size == 0) {
            System.out.println("Array is empty. Nothing to delete.");
            return;
        }
        System.out.print("Enter value to delete: ");
        int val = sc.nextInt();
        int index = -1;

        for (int i = 0; i < size; i++) {
            if (arr[i] == val) {
                index = i;
                break;
            }
        }

        if (index == -1) {
            System.out.println(val + " not found in the array.");
            return;
        }

        for (int i = index; i < size - 1; i++) {
            arr[i] = arr[i + 1];
        }
        size--;
        System.out.println(val + " deleted from the array.");
    }

    // 3. Search for an element
    void searchElement() {
        if (size == 0) {
            System.out.println("Array is empty.");
            return;
        }

        System.out.print("Enter value to search: ");
        int val = sc.nextInt();
        boolean found = false;

        for (int i = 0; i < size; i++) {
            if (arr[i] == val) {
                System.out.println(val + " found at position " + (i + 1));
                found = true;
                break;
            }
        }

        if (!found) {
            System.out.println(val + " not found in the array.");
        }
    }

    // 4. Sort the array in ascending order
    void sortArray() {
        if (size <= 1) {
            System.out.println("Array is too short to sort.");
            return;
        }

        Arrays.sort(arr, 0, size);
        System.out.println("Array sorted in ascending order.");
    }

    // 5. Display all elements
    void displayArray() {
        if (size == 0) {
            System.out.println("Array is empty.");
            return;
        }

        System.out.print("Array elements: ");
        for (int i = 0; i < size; i++) {
            System.out.print(arr[i] + " ");
        }
        System.out.println();
    }

    // Main menu
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ARRAY_04 array = new ARRAY_04();

        int choice;
        do {
            System.out.println("\n--- Array Operations Menu ---");
            System.out.println("1. Insert Element at End");
            System.out.println("2. Delete Element by Value");
            System.out.println("3. Search Element");
            System.out.println("4. Sort Array (Ascending)");
            System.out.println("5. Display Array");
            System.out.println("6. Exit");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();

            switch (choice) {
                case 1 -> array.insertAtEnd();
                case 2 -> array.deleteByValue();
                case 3 -> array.searchElement();
                case 4 -> array.sortArray();
                case 5 -> array.displayArray();
                case 6 -> System.out.println("Exiting program...");
                default -> System.out.println("Invalid choice! Please try again.");
            }
        } while (choice != 6);

        sc.close();
    }
}
