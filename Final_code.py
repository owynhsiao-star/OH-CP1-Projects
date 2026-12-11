gamend=False
baseopen=False
notesaccess=False

#The way the items are set up is the type of item, then it's number function, (damage, healing, extend rain timer)

hitem1=""#Make both hitems lists
hitem2=""
hitems=[]#Put hitems in list
health=10
odamage=1
nutri=5
desp=5
abrase=1

notes=["","","","","","","","","",""]

knife=["weapon", 4]
crowbar=["weapon", 4]
umbrella=["weapon", 2]

gruel=["food", 1]

kitkey=["Key"]

flashlight=["Tool"]
penandpaper=["Tool", 10]
raincoat=["Tool"]



mainplacelist=["office building", "food building", "executive building", "outside"]

def computer(r):



    def mirror(r):
        2


def kitchen(r):
    leave=False 
    ch=input("Use an item").strip().title()
    if ch == "Yes":

        print(hitem1, hitem2)
    if notesaccess==True:
            while True:
                ch=input("Take notes? ").title().strip
                if ch == "Yes":
                    notesx=input("Write notes here: ")
                    dex=notes.index("")
                    notes.pop(dex)
                    notes.insert(dex, notesx)
                if ch == "No":
                    ch=input("read notes?")
                    if ch == "Yes":
                        for i in notes:
                            print(i)
                            break
                        break
                    if ch == "No":
                        print("")
                        break
                    else:
                        print("Try 'yes' or 'no'")
                else:
                    print("Try yes or no")
    while leave == False:
        ch=input("You see:" \
        "   gruel" \
        "   knife" \
        "   the door to leave").strip().title()
        if ch == "Gruel":
            if hitem1=="":
                hitem1=gruel
                print("You got gruel")
            if not hitem1=="" and hitem2=="":
                hitem2=gruel
                print("You got gruel")
            if not hitem1=="" and not hitem2=="":
                print("Your hands are full")
        if ch == "Knife":
            if hitem1=="":
                hitem1=knife
                print("You got the knife")
            if not hitem1=="" and hitem2=="":
                hitem2=knife
                print("You got the Knife")
            if not hitem1=="" and not hitem2=="":
                print("Your hands are full")