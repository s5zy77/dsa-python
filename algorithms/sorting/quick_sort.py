def _partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort_recursive(arr, low, high):
    if low < high:
        pi = _partition(arr, low, high)
        quick_sort_recursive(arr, low, pi - 1)
        quick_sort_recursive(arr, pi + 1, high)


def quick_sort_iterative(arr):
    if len(arr) <= 1:
        return
    stack = [(0, len(arr) - 1)]
    while len(stack) > 0:
        low, high = stack.pop()
        if low < high:
            pi = _partition(arr, low, high)
            stack.append((low, pi - 1))
            stack.append((pi + 1, high))


if __name__ == "__main__":
    a1 = [10, 7, 8, 9, 1, 5]
    a2 = a1[:]
    quick_sort_recursive(a1, 0, len(a1) - 1)
    quick_sort_iterative(a2)
    print("Recursive Quick Sort:", a1)
    print("Iterative Quick Sort:", a2)