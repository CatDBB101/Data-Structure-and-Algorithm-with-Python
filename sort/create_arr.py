from random import choice as random
 
def create_arr(n):
    all_num = [i+1 for i in range(n)]
    arr = []
    for i in range(n):
        num = random(all_num)
        all_num.remove(num)
        arr.append(num)
    return arr
