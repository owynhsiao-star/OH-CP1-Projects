#OH, period 1, Maze generator assignment

import random
import turtle as t

cell={}
cell[0,0]=[-1, 2]

def initcell(cell):
    for x in range (6):
        for y in range (6):
            cell[x, y]=[0,0]
    return (cell)

def pathcarve(cell):
    xcount=0
    ycount=0
    while xcount<6 and ycount<6:
            choice=random.randint(0, 1)
            if choice == 0:
                xcount+=1
                cell[xcount,ycount]=[-1, 2]
            if choice == 1:
                ycount+=1
                cell[xcount, ycount] =[2, -1]



    #While loop with variables that decide wther to go right or left 
    #code to decide wether to fill in top and left or not
initcell(cell)
pathcarve(cell)
print(cell)
#-1 is a main path
#number=<4 and not -1 or 2 is a non-main path
#number>4 is a not main wall
#2 is a main wall