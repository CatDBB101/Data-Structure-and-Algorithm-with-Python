import math
from time import sleep

def binary_search(arr, target):
    n = len(arr)
    
    si = 0
    ei = n-1
    mi = math.floor((ei + si)/2)
    
    while si < (ei+1):
        # s = arr[si]
        # e = arr[ei]
        m = arr[mi]
        
        # print(si, ei, mi, m, arr[si:ei+1])
        
        if target > m:
            si = mi + 1
        elif target < m:
            ei = mi - 1
        else:
            return mi
        
        mi = math.floor((ei + si)/2)
    return -1
        
if __name__ == "__main__":
    import sys
    sys.path.append("../utils")
    from create_arr import create_arr_sorted
    from random import choice as random;
    
    n = 6
    arr = create_arr_sorted(n)
    target = random(arr)
    print("before :", arr, "find", target)
    _arr = binary_search(arr, target)
    print("after :", _arr)