def _merge(arr, left, mid, right):
    L = arr[left : mid + 1]
    R = arr[mid + 1 : right + 1]
    i = j = 0
    k = left

    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1

    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1


def merge_sort_recursive(arr, left, right):
    if left < right:
        mid = (left + right) // 2
        merge_sort_recursive(arr, left, mid)
        merge_sort_recursive(arr, mid + 1, right)
        _merge(arr, left, mid, right)


def merge_sort_iterative(arr):
    n = len(arr)
    size = 1
    while size < n:
        left = 0
        while left < n - 1:
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)
            if mid < right:
                _merge(arr, left, mid, right)
            left += 2 * size
        size *= 2


if __name__ == "__main__":
    a1 = [38, 27, 43, 3, 9, 82, 10]
    a2 = a1[:]
    merge_sort_recursive(a1, 0, len(a1) - 1)
    merge_sort_iterative(a2)
    print("Recursive Merge Sort:", a1)
    print("Iterative Merge Sort:", a2)