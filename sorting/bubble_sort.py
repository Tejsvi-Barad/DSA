def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# User Input
user_input = input("Enter numbers separated by space for Bubble Sort: ")
arr = [int(x) for x in user_input.split()]

print("Original List:", arr)
print("Sorted List:", bubble_sort(arr))
