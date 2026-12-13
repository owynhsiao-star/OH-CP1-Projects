import random

gamend=False
baseopen=False
notesaccess=False
kitaccess=False
storageaccess=False
flee=False
dead=False

umbrellacollect=False
flashlightcollect=False
crowbarcollect=False
raincoatcollect=False
massdead=False
wiredead=False
angel=False
crateopen=False
manfed=False
puzzlesolved=False

umbrellacollect2=False
flashlightcollect2=False
crowbarcollect2=False
raincoatcollect2=False


#The way the items are set up is the type of item, then it's number function, (damage, healing, extend rain timer)

hitem1=""#Make both hitems lists
hitem2=""
hitems=[]#Put hitems in list
health=10
odamage=1
nutri=5
desp=5
abrase=1

closetstorage1=""
closetstorage2=""
closetstorage3=""
notes=["","","","","","","","","",""]

"""ohitem=""
ohitem2=""
okitaces=""
obaseopen=""
ostorageaccess=""
oclos1=""
oclos2=""
oclos3=""
onotes=""
opuzsol=""
odoorop=""
oumbrellacollect="""""

knife=["weapon", 4]
crowbar=["weapon", 4]
umbrella=["weapon", 2]

gruel=["food", 1]




flashlight=["Tool"]
penandpaper=["Tool", 10]
raincoat=["Tool"]



mainplacelist=["office building", "food building", "executive building", "outside"]

"""def computer():
    2"""


def mirror():
    ch=input("Which room would you like to mirror? ")
    if ch=="Kitchen":
        ch=input("You see" \
        "   gruel" \
        "   a knife")
        if ch==gruel:
            if hitem1=="":
                hitem1=gruel
            elif hitem2=="":
                hitem2=gruel
            else:
                print("Your hands are full")
    elif ch=="Executive office":
        ch=input("You see" \
        "   flashlight")
        if ch==flashlight:
            if hitem1=="":
                hitem1=flashlight
            elif hitem2=="":
                hitem2=flashlight
            else:
                print("Your hands are full")
    return


def kitchen():
    if kitaccess==True:
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
    else:
        print("Its closed")
        return

    
def storage():
    if storageaccess==True:
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   crates" \
            "   the door to leave").strip().title()
            if ch == "crates":
                if hitem1==crowbar or hitem2==crowbar:
                    if kitaccess==False:
                        print("Gruel fell onto the floor, in a puddle, theres a key in the puddle")
                        print("You got the kitchen key")
                        kitaccess=True
                    if kitaccess==True:
                        print("Nothing left for you here")
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
        else:
            print("It's locked")
            return


def dining_room():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   the drawer" \
            "   the door to leave").strip().title()
            if ch == "the drawer":
                print("You taped your wounds shut")
                health+=1
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
            return

def office1():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   paper and pens" \
            "   A closet" \
            "   the door to leave").strip().title()
            if ch == "paper and pens":
                print("You can now take notes when entering a room")
                notesaccess=True
            if ch=="The closet":
                if umbrellacollect==False:
                    if hitem1=="":
                        hitem1=umbrella
                        umbrellacollect=True
                    elif hitem2=="":
                        hitem2=umbrella
                        umbrellacollect=True
                else:
                    ch=input("Set item down? ").strip().title()
                    if ch == "Yes":
                        ch=input("item1 or item2?").strip().title()
                        if ch=="Item1":
                            hitem1=""
                            closetstorage1=hitem1
                        elif ch=="Item2":
                            hitem2=""
                            closetstorage2=hitem2
                        else:
                            print("Try the prompted answers next time")
                    else:
                        print("Okay")
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
            return

        
def office2():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   paper and pens" \
            "   A closet" \
            "   the door to leave").strip().title()
            if ch == "paper and pens":
                print("You can now take notes when entering a room")
                notesaccess=True
            if ch=="The closet":
                if crowbarcollect==False:
                    if hitem1=="":
                        hitem1=crowbar
                        crowbarcollect=True
                    elif hitem2=="":
                        hitem2=crowbar
                        crowbarcollect=True
                else:
                    ch=input("Set item down? ").strip().title()
                    if ch == "Yes":
                        ch=input("item1 or item2?").strip().title()
                        if ch=="Item1":
                            hitem1=""
                            closetstorage1=hitem1
                        elif ch=="Item2":
                            hitem2=""
                            closetstorage2=hitem2
                        else:
                            print("Try the prompted answers next time")
                    else:
                        print("Okay")
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
            return


def office3():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   paper and pens" \
            "   A closet" \
            "   the door to leave").strip().title()
            if ch == "paper and pens":
                print("You can now take notes when entering a room")
                notesaccess=True
            if ch=="The closet":
                if raincoatcollect==False:
                    if hitem1=="":
                        hitem1=raincoat
                    elif hitem2=="": 
                        hitem2==raincoat
                else:
                    ch=input("Set item down? ").strip().title()
                    if ch == "Yes":
                        ch=input("item1 or item2?").strip().title()
                        if ch=="Item1":
                            hitem1=""
                            closetstorage1=hitem1
                        elif ch=="Item2":
                            hitem2=""
                            closetstorage2=hitem2
                        else:
                            print("Try the prompted answers next time")
                    else:
                        print("Okay")
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
            return


def breakroom():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   a mirror" \
            "   the door to leave").strip().title()
            if ch == "a mirror":
                mirror()
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")

            return


def meetingroom():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
        enhel=10
        enda=2
        while massdead==False and flee==False and health>0:
            print("The writhing mass sees you ")
            bc=input("Would you like to: " \
            "   attack" \
            "   leave" \
            "   defend").strip().title()
            if bc=="Attack":
                if hitem1==umbrella or hitem2==umbrella:
                    enhel-2
                if hitem1==crowbar or hitem2 == crowbar or hitem1==knife or hitem2==knife:
                    enhel-=4
                else:
                    enhel-=1
            if bc =="Leave":
                flee=True
            if bc == "Defend":
                defscore=random.randint(1,10)
            else:
                print("Input something provided please")
            dsc=random.randint(1,10)
            if dsc>defscore:
                health-=2
            if enhel<1:
                massdead=True
            defscore=0
            if health==0:
                print("You lose!")
                dead=True
        print("You noticed it broke down the wall to the storage room")
        while leave == False:
                ch=input("You see:" \
                "   the storage room" \
                "   the door to leave").strip().title()
                if ch == "the storage room":
                    storage()
                if ch == "The door to leave":
                    leave=True
                    return
                else:
                    print("Please choose an actual answer")


def exec1():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   a man under the table" \
            "   the door to leave").strip().title()
            if ch == "The man":
                if puzzlesolved==False:
                    if abrase>9:
                        print("You said something rude")
                        print("He told you the answer to the puzzle")
                        puzzlesolved=True
                    else:
                        print("He looks hungry")
                        if hitem1==gruel or hitem2==gruel:
                            ch=input("Give him gruel?").strip().title()
                            if ch=="Yes":
                                print("He told you the answer to the puzzle")
                                puzzlesolved=True
                                if hitem1==gruel:
                                    hitem1=""
                                elif hitem2==gruel:
                                    hitem2=""
                            if ch=="No":
                                print("He is still hungry")
                elif puzzlesolved==True:
                    print("Thank you")
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
            return


def exec2():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            "   a computer" \
            "   the door to leave").strip().title()
            if ch == "The computer":
                if puzzlesolved==False:
                    print("Something to do first")
                elif puzzlesolved==True:
                    print("The basement just opened, didn't it?")
                    baseopen=True
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
        return


def exec3():
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").title().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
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
            if flashlightcollect==False:
                ch=input("You see:" \
                "   a flashlight" \
                "   the door to leave").strip().title()
                if ch == "The flashlight":
                    if hitem1=="":
                        hitem1=flashlight
                    elif hitem2=="":
                        hitem2=flashlight
                    else:
                        print("Your hands are full")
            if flashlightcollect==True:
                print("An empty box")
                leave=True
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("Please choose an actual answer")
        return