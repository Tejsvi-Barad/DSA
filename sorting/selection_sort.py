def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# User Input
user_input = input("Enter numbers separated by space for Selection Sort: ")
arr = [int(x) for x in user_input.split()]

print("Original List:", arr)
print("Sorted List:", selection_sort(arr))
