def insertion_sort(arr, ascending=True):
    n = len(arr)

    for start in range(1, n):
        for i in range(start, 0, -1):
            should_swap = (arr[i - 1] > arr[i]) if ascending else (arr[i - 1] < arr[i])
            if not should_swap:
                break
            arr[i], arr[i - 1] = arr[i - 1], arr[i]

    return arr

if __name__ == "__main__":
    import sys
    sys.path.append("../utils")
    from create_arr import create_arr

    n = 10
    arr = create_arr(n)
    _arr = insertion_sort(arr.copy(), ascending=True)
    
    print(f"before : {arr}")
    print(f"after : {_arr}")