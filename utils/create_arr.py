from random import choice as random
from random import randint
 
def create_arr(n=-1):
    if n == -1:
        n = randint(5, 20)
    all_num = [i+1 for i in range(n)]
    arr = []
    for i in range(n):
        num = random(all_num)
        all_num.remove(num)
        arr.append(num)
    return arr

def create_arr_sorted(n=-1):
    if n == -1:
        n = randint(5, 20)
    arr = [randint(1, 100)  for i in range(n)]
    arr.sort()
    return arr