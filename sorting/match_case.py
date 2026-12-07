# 1. Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 2. Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# 3. Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# 4. Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    result = []
    while left and right:
        if left[0] <= right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    return result + left + right

# 5. Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x <= pivot]
    bigger = [x for x in arr[:-1] if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(bigger)

# --- Main Menu & Switch Case (match-case) ---
while True:
    print("\n--- SORTING ALGORITHMS MENU ---")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("4. Merge Sort")
    print("5. Quick Sort")
    print("6. Exit")

    choice = int(input("Enter your choice (1-6): "))

    if choice == 6:
        print("Exiting program. Goodbye!")
        break

    if 1 <= choice <= 5:
        user_input = input("Enter numbers separated by space: ")
        arr = [int(x) for x in user_input.split()]
        print("Original List:", arr)

        # Python Switch-Case (match-case)
        match choice:
            case 1:
                print("Bubble Sorted List:", bubble_sort(arr))
            case 2:
                print("Selection Sorted List:", selection_sort(arr))
            case 3:
                print("Insertion Sorted List:", insertion_sort(arr))
            case 4:
                print("Merge Sorted List:", merge_sort(arr))
            case 5:
                print("Quick Sorted List:", quick_sort(arr))
    else:
        print("Invalid choice! Please enter a number between 1 and 6.")
