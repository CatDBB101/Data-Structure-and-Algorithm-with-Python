def selection_sort(arr, ascending=True):
    n = len(arr)
    if n <= 1:
        return arr

    for f in range(n - 1):
        mi = f
        for i in range(f + 1, n):
            is_better = (arr[i] < arr[mi]) if ascending else (arr[i] > arr[mi])
            if is_better:
                mi = i

        if mi != f:
            arr[f], arr[mi] = arr[mi], arr[f]

    return arr
 
if __name__ == "__main__":
    import sys
    sys.path.append("../utils")
    from create_arr import create_arr
    
    n = 10
    arr = create_arr(n)
    _arr = selection_sort(arr.copy(), ascending=True)
    
    print(f"before : {arr}")
    print(f"after : {_arr}")