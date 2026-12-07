def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x <= pivot]
    bigger = [x for x in arr[:-1] if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(bigger)

# User Input
user_input = input("Enter numbers separated by space for Quick Sort: ")
arr = [int(x) for x in user_input.split()]

print("Original List:", arr)
print("Sorted List:", quick_sort(arr))
