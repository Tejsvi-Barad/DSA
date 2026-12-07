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

# User Input
user_input = input("Enter numbers separated by space for Merge Sort: ")
arr = [int(x) for x in user_input.split()]

print("Original List:", arr)
print("Sorted List:", merge_sort(arr))
