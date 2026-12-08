# 1. Bubble Sort (Based on Salary)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j]["salary"] > arr[j + 1]["salary"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 2. Selection Sort (Based on Salary)
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j]["salary"] < arr[min_idx]["salary"]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# 3. Insertion Sort (Based on Salary)
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j]["salary"] > key["salary"]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# 4. Merge Sort (Based on Salary)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    result = []
    while left and right:
        if left[0]["salary"] <= right[0]["salary"]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    return result + left + right

# 5. Quick Sort (Based on Salary)
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x["salary"] <= pivot["salary"]]
    bigger = [x for x in arr[:-1] if x["salary"] > pivot["salary"]]
    return quick_sort(smaller) + [pivot] + quick_sort(bigger)

# Helper function to display records cleanly
def display_records(title, records):
    print(f"\n--- {title} ---")
    print(f"{'Sr No':<10} {'Name':<20} {'Salary':<10}")
    print("-" * 40)
    for emp in records:
        print(f"{emp['sr_no']:<10} {emp['name']:<20} {emp['salary']:<10}")

# --- Main Menu & Switch Case (match-case) ---
while True:
    print("\n=== EMPLOYEE SALARY SORTING MENU ===")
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
        n = int(input("How many employees do you want to enter? "))
        employees = []
        
        for i in range(n):
            print(f"\nEnter details for Employee {i + 1}:")
            sr_no = int(input("  Serial Number: "))
            name = input("  Name: ")
            salary = float(input("  Salary: "))
            employees.append({"sr_no": sr_no, "name": name, "salary": salary})

        display_records("Original Employee List", employees)

        # Python Switch-Case (match-case)
        match choice:
            case 1:
                sorted_list = bubble_sort(employees.copy())
                display_records("Bubble Sorted by Salary", sorted_list)
            case 2:
                sorted_list = selection_sort(employees.copy())
                display_records("Selection Sorted by Salary", sorted_list)
            case 3:
                sorted_list = insertion_sort(employees.copy())
                display_records("Insertion Sorted by Salary", sorted_list)
            case 4:
                sorted_list = merge_sort(employees)
                display_records("Merge Sorted by Salary", sorted_list)
            case 5:
                sorted_list = quick_sort(employees)
                display_records("Quick Sorted by Salary", sorted_list)
    else:
        print("Invalid choice! Please enter a number between 1 and 6.")
