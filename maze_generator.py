#OH, period 1, Maze generator assignment

import random
import turtle as t

cell={}
cell[0,0]=[-1, 2]

def initcell(cell):
    for x in range (7):
        for y in range (7):
            cell[x, y]=[0,0]
    return (cell)

def pathcarve(cell):
    xcount=0
    ycount=0
    xcount2=0
    ycount2=0
    while xcount<6 and ycount<6:
            choice=random.randint(0, 1)
            if choice == 0:
                xcount+=1
                cell[xcount,ycount]=[-1, 2]
            if choice == 1:
                ycount+=1
                cell[xcount, ycount] =[2, -1]
    if xcount==6:
        cell[xcount, ycount]=[-1, -1]
    if ycount==6:
        cell[xcount, ycount]=[-1, -1]
    while xcount2<6 and ycount2<6:
        if xcount==6 and xcount==xcount2:
            cell[xcount2, 6]=[-1, -1]
        else:
            cell[xcount2, 6]=[-1, 2]
        if ycount==6 and ycount==ycount2:
            cell[6, ycount2]=[-1, -1]
        else:
            cell[6, ycount2]=[2, -1]
        xcount2+=1
        ycount2+=1


def filmaze(cell):
    xcount=0
    ycount=0
    while ycount<6:
        xcount+=1
        if xcount==6:
                xcount=0
                ycount+=1
        else: 
            if not cell[xcount,ycount]==[-1,2]and not cell[xcount,ycount]==[2,-1]:
                cell[xcount, ycount]=[random.randint(10, 21), random.randint(10,21)]
                if cell [xcount, ycount][0]<14 and not cell [xcount, ycount][0]==-1 and not cell[xcount, ycount][0]==2:
                     cell[xcount, ycount][0]=0
                else:
                    cell[xcount, ycount][0]=1
                    if cell [xcount, ycount][1]<14 and not cell [xcount, ycount][1]==-1 and not cell[xcount, ycount][1]==2:
                        cell[xcount, ycount][1]=0
                    else:
                        cell[xcount, ycount][1]=1
def drawingtime(cell):
    xval=-300
    yval=300
    xcount=0
    ycount=0
    xcount2=0
    ycount2=0
    turt=t.Turtle()
    turt.up()
    while xcount<6:
        turt.goto(xval, yval)
        while xcount2<6:
                if cell[xcount, ycount][1] == 2 or cell[xcount, ycount][1] == 1:
                    turt.down()
                    turt.forward(60)
                    turt.up()
                else: 
                    turt.forward(60)
                xcount2+=1
        xcount+=1
        yval-=60
            
    t.done()

                



    #While loop with variables that decide wther to go right or left 
    #code to decide wether to fill in top and left or not
initcell(cell)
pathcarve(cell)
filmaze(cell)

print(cell)
#-1 is a main path
#number=<4 and not -1 or 2 is a non-main path
#number>4 is a not main wall
#2 is a main wall