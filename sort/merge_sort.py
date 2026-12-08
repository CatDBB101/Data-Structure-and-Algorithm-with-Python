import math
 
def merge_sort(arr, ascending=True):
    n = len(arr)
    if n <= 1:
        return arr

    mid = n // 2
    left = merge_sort(arr[:mid], ascending=ascending)
    right = merge_sort(arr[mid:], ascending=ascending)

    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        take_left = (left[i] < right[j]) if ascending else (left[i] > right[j])
        if take_left:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
 
if __name__ == "__main__":
    import sys
    sys.path.append("../utils")
    from create_arr import create_arr

    n = 6
    arr = create_arr(n)
    _arr = merge_sort(arr.copy(), ascending=True)
    
    print(f"before : {arr}")
    print(f"after : {_arr}")