def linear_search(arr, target):
    for i, num in enumerate(arr):
        if num == target:
            return i
    return -1
        
if __name__ == "__main__":
    import sys
    sys.path.append("../utils")
    from create_arr import create_arr_sorted
    from random import choice as random;
    
    n = 10
    arr = create_arr_sorted(n)
    target = random(arr)
    _arr = linear_search(arr, target)
    
    print("before :", arr, "find", target)
    print("after :", _arr)