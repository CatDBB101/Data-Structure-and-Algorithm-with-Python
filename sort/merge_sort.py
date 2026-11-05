import math
 
def merge_sort(arr, ascending=True):
    n = len(arr)
 
    if n == 1:
        return arr
    else:
        fh = math.ceil(n / 2)
        sh = n - fh
 
        # print(n, fh, sh)
 
        f = arr[0:fh].copy()
        s = arr[fh:].copy()
 
        # print(f, s)
 
        fs = merge_sort(f, ascending=ascending)
        ss = merge_sort(s, ascending=ascending)
       
        nfs = len(fs)
        nss = len(ss)
       
        new = []
 
        while len(new) < (nfs + nss):
            if len(fs) == 0:
                new += ss
            elif len(ss) == 0:
                new += fs
            else:
                # print(">", fs[0], ss[0], new)
                if ascending:
                    if fs[0] < ss[0]:
                        new.append(fs[0])
                        del fs[0]
                    else:
                        new.append(ss[0])
                        del ss[0]
                else:
                    if fs[0] > ss[0]:
                        new.append(fs[0])
                        del fs[0]
                    else:
                        new.append(ss[0])
                        del ss[0]
        return new
 
if __name__ == "__main__":
    import sys
    sys.path.append("../utils")
    from create_arr import create_arr

    n = 6
    arr = create_arr(n)
    _arr = merge_sort(arr.copy(), ascending=True)
    
    print(f"before : {arr}")
    print(f"after : {_arr}")