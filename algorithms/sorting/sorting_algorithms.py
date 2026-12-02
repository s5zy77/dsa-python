def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a


def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def counting_sort(arr):
    if len(arr) == 0:
        return []
    max_val = arr[0]
    for x in arr:
        if x > max_val:
            max_val = x
    count = [0] * (max_val + 1)
    for x in arr:
        count[x] += 1
    output = []
    for val in range(len(count)):
        for _ in range(count[val]):
            output.append(val)
    return output


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Original:      ", sample)
    print("Bubble Sort:   ", bubble_sort(sample))
    print("Selection Sort:", selection_sort(sample))
    print("Insertion Sort:", insertion_sort(sample))
    print("Counting Sort: ", counting_sort(sample))