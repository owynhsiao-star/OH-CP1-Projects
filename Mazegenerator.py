#OH, period 1, Maze generator

import random
import turtle as t
mazex=(0, "r", "r", "r", "r", "r", "r", "r", "r", "r", 1)
mazex2=(1, 1, "r", "r", "r", "r", "r", "r", "r", "r", 1)
mazex3=(1, 1, "r", "r", "r", "r", "r", "r", "r", "r", 1)
mazex4=(1, "r", "r", "r", "r", "r", "r", "r", "r", "r", 1)
mazex5=(1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1)
mazex6=(1, "r", "r", "r", 0, 1, 0, 0, 0, 1, 1)
mazex7=(1, "r", "r", "r", "r", 1, 0, 0, 1, "r", 1)
mazex8=(1, "r", "r", "r", "r", "r", "r", 1, 0, 0, 1)
mazex9=(1, "r", "r", "r", "r", "r", "r", "r", "r", 1, 1)
mazex10=(1, "r", "r", "r", "r", "r", "r", "r", "r", "r", 1)
mazey=(1, 0, 0, 0, 0, 1, "r", "r", "r", "r", 1)
mazey2=(1, "r", "r", "r", 1, 1, "r", "r", "r", "r", 1)
mazey3=(1, "r", "r", 1, 0, 1, "r", "r", "r", "r", 1)
mazey4=(1, "r", "r", 1, 0, 0, 1, "r", "r", "r", 1)
mazey5=(1, "r", "r", "r", 1, 0, 1, "r", "r", "r", 1)
mazey6=(1, "r", "r", "r", 1, 1, 0, 1, "r", "r", 1)
mazey7=(1, "r", "r", "r", 1, 1, 1, 1, "r", "r", 1)
mazey8=(1, "r", "r", "r", 1, 1, 1, 0, "r", "r", 1)
mazey9=(1, "r", "r", "r", 1, 0, 1, 1, 1, "r", 1)
mazey10=(1, "r", "r", "r", "r", "r", "r", 1, 0, 0, 1)
xlist=(mazex, mazex2, mazex3, mazex4, mazex4, mazex6, mazex7, mazex8, mazex9, mazex10)
ylist=(mazey, mazey2, mazey3, mazey4, mazey5, mazey6, mazey7, mazey8, mazey9, mazey10)
doublist = (xlist, ylist)
for i in doublist:
    for l in i:
        if l == "r":
            l=random.randint(1, 11)
    print(*doublist)
    break
