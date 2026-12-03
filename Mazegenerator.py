#OH, perandom.randint(1, 11)iod 1, Maze generandom.randint(1, 11)atorandom.randint(1, 11)

import random
import turtle as t

screen=t.Screen()
screen.tracer(0)
count=0 
yval=300
xval=-300
count2=0

xturt = xturt2 = xturt3 = {}

xturt=t.Turtle()
xturt2=t.Turtle()
xturt3=t.Turtle()
xturt4=t.Turtle()
xturt5=t.Turtle()
xturt6=t.Turtle()
xturt7=t.Turtle()
xturt8=t.Turtle()
xturt9=t.Turtle()
xturt10=t.Turtle()
xturt11=t.Turtle()
yturt=t.Turtle()
yturt2=t.Turtle()
yturt3=t.Turtle()
yturt4=t.Turtle()
yturt5=t.Turtle()
yturt6=t.Turtle()
yturt7=t.Turtle()
yturt8=t.Turtle()
yturt9=t.Turtle()
yturt10=t.Turtle()
yturt11=t.Turtle()

xturtlist=[xturt, xturt2, xturt3, xturt4, xturt5, xturt6, xturt7, xturt8, xturt9, xturt10, xturt11]
yturtlist=[yturt, yturt2, yturt3, yturt4, yturt5, yturt6, yturt7, yturt8, yturt9, yturt10, yturt11]
doublisturt=[xturtlist, yturtlist]

mazex=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
mazex2=[0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazex3=[0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazex4=[0, random.randint(1, 11), 1, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazex5=[0, 1, 0, 0, 1, 1, 1, 1, 1, random.randint(1, 11)]
mazex6=[1, 1, 1, 0, 0, 1, 1, 1, 0, random.randint(1, 11)]
mazex7=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, 0, 1, 1, 1, random.randint(1, 11)]
mazex8=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, 0, 1, 1]
mazex9=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0]
mazex10=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0]
mazex11=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
mazey=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
mazey2=[random.randint(1, 11), 1, 1, random.randint(1, 11), 0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazey3=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazey4=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazey5=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, 0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazey6=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0, 1, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazey7=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0, 0, 0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11)]
mazey8=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0, 0, 0, 1, 1, 1]
mazey9=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0, 0, 1, 0, random.randint(1, 11), 0]
mazey10=[random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, random.randint(1, 11), 0, 1, 1]
mazey11=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
xlist=[mazex, mazex2, mazex3, mazex4, mazex5, mazex6, mazex7, mazex8, mazex9, mazex10, mazex11]
ylist=[mazey, mazey2, mazey3, mazey4, mazey5, mazey6, mazey7, mazey8, mazey9, mazey10, mazey11]
doublist = [xlist, ylist]

for i in xlist:
    for l in i:
          dex=i.index(l)
          if not l==0 and not l==1:
               if l<=3:
                    i.remove(l)
                    l=1
                    i.insert(dex, l)
               else:
                    i.remove(l)
                    l=0
                    i.insert(dex, l)
for i in ylist:
    for l in i:
          dex=i.index(l)
          if not l==0 and not l==1:
               if l<=3:
                    i.remove(l)
                    l=1
                    i.insert(dex, l)
               else:
                    i.remove(l)
                    l=0
                    i.insert(dex, l)
"""for i in xturtlist:"""

for i in xturtlist:
     i.speed(100)
     i.up()
for i in yturtlist:
     i.speed(100)
     i.up()
for i in xturtlist:
          i.goto(-300, yval)
          yval-=60
for i in yturtlist:
          i.goto(xval, 300)
          i.right(90)
          xval+=60
for i in xlist:
     if i == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]:
           count +=1
     if count == 1:
          dex=xlist.index(i)
     if count == 2:
          dex=xlist.index(i)+10
     x=xturtlist[dex]
     for l in i:
          if l == 1:
                x.down()
                x.forward(60)
                x.up
          if l == 0:
                x.up()
                x.forward(60)
                x.down()
count=0
dex=0
for i in ylist:
     if i == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]:
           count +=1
     if count == 1:
          dex=ylist.index(i)
     if count == 2:
          dex=ylist.index(i)+10
     y=yturtlist[dex]
     for l in i:
          if l == 1:
                y.down()
                y.forward(60)
                y.up
          if l == 0:
                y.up()
                y.forward(60)
                y.down()   
screen.update()                 
t.done()