def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# User Input
user_input = input("Enter numbers separated by space for Insertion Sort: ")
arr = [int(x) for x in user_input.split()]

print("Original List:", arr)
print("Sorted List:", insertion_sort(arr))
