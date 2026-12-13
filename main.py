import random

def bubble_sort(data):
    """Function for bubble sort algorithm."""
    n = len(data)
    comparisons = 0
    swaps = 0
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            comparisons += 1
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return data, comparisons, swaps

def selection_sort(data):
    """Function for selection sort algorithm."""
    n = len(data)
    comparisons = 0
    swaps = 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if data[j] < data[min_idx]:
                min_idx = j
        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]
            swaps += 1
    return data, comparisons, swaps

def insertion_sort(data):
    """Function for insertion sort algorithm."""
    comparisons = 0
    swaps = 0
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            comparisons += 1
            data[j+1] = data[j]
            swaps += 1
            j -= 1
        if j >= 0:
            comparisons += 1
        data[j+1] = key
    return data, comparisons, swaps

def generate_data(size):
    """Generates a list of random integers of the number specifiied by the user."""
    data = []
    for i in range(size):
        data.append(random.randint(0, 100))
    return data

def compare_algorithms(data):
    """Compares bubble sort, selection sort, and insertion sort based on the number of comparisons and swaps."""
    print("\nOriginal data:", data)
    bubble_result = bubble_sort(data.copy())
    selection_result = selection_sort(data.copy())
    insertion_result = insertion_sort(data.copy())
    
    print("\nBubble sort results:", bubble_result[0])
    print("Comparisons for bubble sort:", bubble_result[1])
    print("Swaps for bubble sort:", bubble_result[2])
    
    print("\nSelection sort results:", selection_result[0])
    print("Comparisons for selection sort:", selection_result[1])
    print("Swaps for selection sort:", selection_result[2])
    
    print("\nInsertion sort results:", insertion_result[0])
    print("Comparisons for insertion sort:", insertion_result[1])
    print("Swaps for insertion sort:", insertion_result[2])

def tests():
    """Runs the test for all the sorting algorithms."""
    print("\n==== Tests ====")
    test_1 = generate_data(5)
    test_2 = [1, 2, 3, 4, 5, 6, 7, 8]
    test_3 = [8, 7, 6, 5, 4, 3, 2, 1]
    test_4 = [1, 2, 5, 4, 3, 6, 7, 8]

    compare_algorithms(test_1)
    compare_algorithms(test_2)
    compare_algorithms(test_3)
    compare_algorithms(test_4)

def main():
    """Displays result of the sorting algorithms based on the user's choice."""
    print("\n==== Sorting Simulation ====")
    while True:
        size = int(input("Enter the amount of numbers you want to generate or (0) for tests: "))
        if size == 1:
            print("Enter either 0 or a number greater than 1.")
            continue
        if size == 0:
            tests()
            continue
        data = generate_data(size)
        print("Generated data:", data)
        print("\nChoose a sorting algorithm:")
        print("1. Bubble Sort")
        print("2. Selection Sort")
        print("3. Insertion Sort")
        print("4. Compare All Three")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            result = bubble_sort(data)
            print("\nSorted List:", result[0])
            print("Comparisons for bubble sort:", result[1])
            print("Swaps for bubble sort:", result[2])
        elif choice == "2":
            result = selection_sort(data)
            print("\nSorted List:", result[0])
            print("Comparisons for selection sort:", result[1])
            print("Swaps for selection sort:", result[2])
        elif choice == "3":
            result = insertion_sort(data)
            print("\nSorted List:", result[0])
            print("Comparisons for insertion sort:", result[1])
            print("Swaps for insertion sort:", result[2])
        elif choice == "4":
            compare_algorithms(data)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5")



if __name__ == "__main__":
    main()