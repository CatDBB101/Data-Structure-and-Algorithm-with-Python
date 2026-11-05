def selection_sort(arr, ascending=True):
    n = len(arr)
   
    f = 0
   
    for _ in range(n):
        m = arr[f]
        mi = f
 
        for i in range(f, n):
            num = arr[i]
 
            if ascending:
                if num < m:
                    m = num
                    mi = i
            else:
                if num > m:
                    m = num
                    mi = i
 
            # print(arr, f, i, num, m, mi)
 
        arr[f], arr[mi] = m, arr[f]        
        f += 1
 
        # print(f"done {_ + 1}")
 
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