def insertion_sort(arr, ascending=True):
    n = len(arr)
 
    for _ in range(n):
        for i in range(_, 0, -1):
            c = arr[i]
            p = arr[i-1]
 
            # print(i, c, p)
 
            if ascending and p > c:
                arr[i], arr[i-1] = arr[i-1], arr[i]
            if not ascending and p < c:
                arr[i], arr[i-1] = arr[i-1], arr[i]
 
        # print(f"done {_}")
   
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