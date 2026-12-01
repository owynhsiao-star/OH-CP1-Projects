#OH period 1 maze pseudocode assignment
#IMPORT random
#SET r random number from 1 to 10
#SET mazex to list of numbers (0, r, r, r, r, r, r, r, r, r, 1)
#SET mazex2 to list of numbers (1, 1, r, r, r, r, r, r, r, r, 1)
#SET mazex3 to list of numbers (1, 1, r, r, r, r, r, r, r, r, 1)
#SET mazex4 to list of numbers (1, r, r, r, r, r, r, r, r, r, 1)
#SET mazex5 to list of numbers (1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1)
#SET mazex6 to list of numbers (1, r, r, r, 0, 1, 0, 0, 0, 1, 1)
#SET mazex7 to list of numbers (1, r, r, r, r, 1, 0, 0, 1, r, 1)
#SET mazex8 to list of numbers (1, r, r, r, r, r, r, 1, 0, 0, 1)
#SET mazex9 to list of numbers (1, r, r, r, r, r, r, r, r, 1, 1)
#SET mazex10 to list of numbers (1, r, r, r, r, r, r, r, r, r, 1)
#SET mazey to list of numbers (1, 0, 0, 0, 0, 1, r, r, r, r, 1)
#SET mazey2 to list of numbers (1, r, r, r, 1, 1, r, r, r, r, 1)
#SET mazey3 to list of numbers (1, r, r, 1, 0, 1, r, r, r, r, 1)
#SET mazey4 to list of numbers (1, r, r, 1, 0, 0, 1, r, r, r, 1)
#SET mazey5 to list of numbers (1, r, r, r, 1, 0, 1, r, r, r, 1)
#SET mazey6 to list of numbers (1, r, r, r, 1, 1, 0, 1, r, r, 1)
#SET mazey7 to list of numbers (1, r, r, r, 1, 1, 1, 1, r, r, 1)
#SET mazey8 to list of numbers (1, r, r, r, 1, 1, 1, 0, r, r, 1)
#SET mazey9 to list of numbers (1, r, r, r, 1, 0, 1, 1, 1, r, 1)
#SET mazey10 to list of numbers (1, r, r, r, r, r, r, 1, 0, 0, 1)
#IF r is less than or equal to 3, r is a wall
#ELSE r is a path
#SET xlist to (mazex, mazex2, mazex3, mazex4, mazex5, mazex6, mazex7, mazex8, mazex9, mazex10)
#SET ylist to (mazey, mazey2, mazey3, mazey4, mazey5, mazey6, mazey7, mazey8, mazey9, mazey10)
#SET 2list to (xlist, ylist)

#I'll make four turtle variables, start one at each corner, and have them draw in the walls until they meet in the center