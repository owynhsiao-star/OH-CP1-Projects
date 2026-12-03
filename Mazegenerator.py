#OH, perandom.randint(1, 11)iod 1, Maze generandom.randint(1, 11)atorandom.randint(1, 11)

import random
import turtle as t
count=0 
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


mazex=[0, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazex2=[1, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1 ]
mazex3=[1, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazex4=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazex5=[1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1]
mazex6=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 0, 1, 0, 0, 0, 1, 1]
mazex7=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 0, 0, 1, random.randint(1, 11), 1]
mazex8=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 0, 0, 1]
mazex9=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1]
mazex10=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazey=[1, 0, 0, 0, 0, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazey2=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazey3=[1, random.randint(1, 11), random.randint(1, 11), 1, 0, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazey4=[1, random.randint(1, 11), random.randint(1, 11), 1, 0, 0, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazey5=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 0, 1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1]
mazey6=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, 0, 1, random.randint(1, 11), random.randint(1, 11), 1]
mazey7=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, 1, 1, random.randint(1, 11), random.randint(1, 11), 1]
mazey8=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 1, 1, 0, random.randint(1, 11), random.randint(1, 11), 1]
mazey9=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 0, 1, 1, 1, random.randint(1, 11), 1]
mazey10=[1, random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), random.randint(1, 11), 1, 0, 0, 1]

xlist=[mazex, mazex2, mazex3, mazex4, mazex4, mazex6, mazex7, mazex8, mazex9, mazex10]
ylist=[mazey, mazey2, mazey3, mazey4, mazey5, mazey6, mazey7, mazey8, mazey9, mazey10]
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






