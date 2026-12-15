import random
import threading
gamend=False
baseopen=False
notesaccess=False
kitaccess=False
storageaccess=False
flee=False
dead=False
cry=False
look=False
inhaven=False
locat="Outside"
turntimer=30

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

code=[random.randint(1,10),random.randint(1,10),random.randint(1,10),random.randint(1,10)]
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

closetslot1=umbrella
closetslot2=crowbar
closetslot3=raincoat

mainplacelist=["office building", "food building", "executive building", "outside"]

"""def computer():
    2"""

def win():
    while True:
        win=True

def death():
    print("You're dead")
    while True:
        dead=True
def mirror():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    ch=input("Which room would you like to mirror? "
    "   kitchen"
    "   executive office ").strip().capitalize()
    if ch=="Kitchen":
        ch=input("You see" \
        "   gruel" \
        "   a knife")
        if ch=="gruel":
            if hitem1=="":
                hitem1=gruel
            elif hitem2=="":
                hitem2=gruel
            else:
                print("Your hands are full")
        elif ch=="knife":
            if hitem1=="":
                hitem1=knife
            elif hitem2=="":
                hitem2=knife
            else:
                print("You hands are full")
        else:
            print("A prompted answer please")
    elif ch=="Executive office":
        ch=input("You see" \
        "   flashlight ").strip().capitalize()
        if ch=="Flashlight":
            if hitem1=="":
                hitem1=flashlight
            elif hitem2=="":
                hitem2=flashlight
            else:
                print("Your hands are full")
    else:
        print("A prompted answer please")
    return


def kitchen():
    global locat, raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    if kitaccess==True:
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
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
            "   the door to leave ").strip().capitalize()
            if ch == "Gruel":
                if hitem1=="":
                    hitem1=gruel
                    print("You got gruel")
                elif not hitem1=="" and hitem2=="":
                    hitem2=gruel
                    print("You got gruel")
                else:
                    print("Your hands are full")
                
            elif ch == "Knife":
                if hitem1=="":
                    hitem1=knife
                    print("You got the knife")
                elif not hitem1=="" and hitem2=="":
                    hitem2=knife
                    print("You got the Knife")
                else:
                    print("Your hands are full")
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
    else:
        print("Its closed")
        return

    
def storage():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    if storageaccess==True:
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
                else:
                    print("You don't have any gruel")
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        while leave == False:
            ch=input("You see:" \
            "   crates" \
            "   the door to leave ").strip().capitalize()
            if ch == "Crates":
                if hitem1==crowbar or hitem2==crowbar:
                    if kitaccess==False:
                        print("Gruel fell onto the floor, in a puddle, theres a key in the puddle")
                        print("You got the kitchen key")
                        kitaccess=True
                    else:
                        print("Nothing left for you here")
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
    else:
        print("It's locked")
        return 


def dining_room():
        global closetslot1, raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes?  ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        while leave == False:
            ch=input("You see:" \
            "   the drawer" \
            "   the door to leave").strip().capitalize()
            if ch == "The drawer":
                print("You taped your wounds shut")
                health+=1
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
            return

def office1():
        global closetslot1, raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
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
            "   the door to leave ").strip().capitalize()
            if ch == "Paper and pens":
                print("You can now take notes when entering a room")
                notesaccess=True
            elif ch=="A closet":
                if umbrellacollect==False:
                    if hitem1=="":
                        hitem1=umbrella
                        umbrellacollect=True
                        print("You got the umbrella")
                        closetslot1==""
                    elif hitem2=="":
                        hitem2=umbrella
                        umbrellacollect=True
                        print("You got the umbrella")
                        closetslot1=""
                    else:
                        print("Your hands are full")
                else:
                    if closetslot1=="":
                        ch=input("Set item down? ").strip().capitalize()
                        if ch == "Yes":
                            ch=input("item1 or item2? ").strip().capitalize()
                            if ch=="Item1":
                                hitem1=""
                                closetstorage1=hitem1
                            elif ch=="Item2":
                                hitem2=""
                                closetstorage2=hitem2
                        else:
                            print("Try the prompted answers next time")
                    elif not closetslot1=="":
                                            if hitem1=="":
                                                hitem1=closetslot1
                                                print("You got the ")
                                                closetslot1==""
                                            elif hitem2=="":
                                                hitem2=closetslot1
                                                print("You got the ")
                                                closetslot1=""
                                            else:
                                                print("Your hands are full")
                    else:
                        print("")
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
            return

        
def office2():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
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
            "   the door to leave ").strip().capitalize()
            if ch == "Paper and pens":
                print("You can now take notes when entering a room")
                notesaccess=True
            if ch=="A closet":
                if crowbarcollect==False:
                    if hitem1=="":
                        hitem1=crowbar
                        crowbarcollect=True
                        print("You got the crowbar")
                    elif hitem2=="":
                        hitem2=crowbar
                        crowbarcollect=True
                        print("You got the crowbar")
                    else:
                        print("Your hands are full")
                else:
                    ch=input("Set item down? ").strip().capitalize()
                    if ch == "Yes":
                        ch=input("item1 or item2? ").strip().capitalize()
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
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
            return


def office3():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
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
            "   the door to leave ").strip().capitalize()
            if ch == "Paper and pens":
                print("You can now take notes when entering a room")
                notesaccess=True
            if ch=="A closet":
                if raincoatcollect==False:
                    if hitem1=="":
                        hitem1=raincoat
                        raincoatcollect=True
                        print("You got the raincoat")
                    elif hitem2=="": 
                        raincoatcollect=True
                        print("You got the raincoat")
                        hitem2==raincoat
                    else:
                        print("Your hands are full")
                else:
                    ch=input("Set item down or pick item up? ").strip().capitalize()
                    if ch == "Set item down":
                        ch=input("titem1 or item2? ").strip().capitalize()
                        if ch=="Item1":
                            closetstorage3=hitem1
                            hitem1=""
                        elif ch=="Item2":
                            closetstorage3=hitem2
                            hitem2=""
                            closetstorage2=hitem2
                        else:
                            print("Try the prompted answers next time")
                    elif ch=="Pick item up":
                        if closetstorage3=="":
                            print("It's empty")
                        elif not closetstorage3=="":
                            hitem1=closetstorage3
                            closetstorage3=""
                    else: 
                        print("One of the prompted answers please")
            if ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
            return


def breakroom():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        while leave == False:
            ch=input("You see:" \
            "   a mirror" \
            "   the door to leave ").capitalize()
            if ch == "A mirror":
                mirror()
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")

            return


def meetingroom():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess, defscore
        defscore=0
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        enhel=10
        enda=2
        while massdead==False and flee==False and health>0:
            print(health)
            print(enhel)
            print("The writhing mass sees you ")
            bc=input("Would you like to: " \
            "   attack" \
            "   leave" \
            "   defend ").strip().capitalize()
            if bc=="Attack":
                if hitem1==umbrella or hitem2==umbrella:
                    enhel-2
                    print("You hit the writhing mass")
                elif hitem1==crowbar or hitem2 == crowbar or hitem1==knife or hitem2==knife:
                    enhel-=4
                    print("You hit the writhing mass")
                else:
                    print("You hit the writhing mass")
                    enhel-=1
            elif bc =="Leave":
                flee=True
            elif bc == "Defend":
                defscore=random.randint(1,10)
            else:
                print("Input something provided please")
            dsc=random.randint(1,10)
            if dsc>defscore:
                health-=2
                abrase+=1
                print("The writhing mass hit you")
            if enhel<1:
                massdead=True
                print("You won!")
            if health==0:
                death()
        if dead==False:
            print("You noticed it broke down the wall to the storage room")
            while leave == False:
                    ch=input("You see:" \
                    "   the storage room" \
                    "   the door to leave ").strip().capitalize()
                    if ch == "The storage room":
                        storageaccess=True
                        storage()
                    elif ch == "The door to leave":
                        leave=True
                        return
                    else:
                        print("one of the prompted answers please")
            


def exec1():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        while leave == False:
            ch=input("You see:" \
            "   a man under the table" \
            "   the door to leave ").capitalize()
            if ch == "The man under a table" or ch=="A man under the table":
                if puzzlesolved==False:
                    if abrase>9:
                        print("You said something rude")
                        print("He told you the answer to the puzzle")
                        puzzlesolved=True
                    else:
                        print("He looks hungry")
                        if hitem1==gruel or hitem2==gruel:
                            ch=input("Give him gruel?"
                            "   yes"
                            "   no ").strip().capitalize()
                            if ch=="Yes":
                                print("He told you the answer to the puzzle")
                                puzzlesolved=True
                                if hitem1==gruel:
                                    hitem1=""
                                elif hitem2==gruel:
                                    hitem2=""
                                else:
                                    watermelon=True
                            elif ch=="No":
                                print("He is still hungry")
                            else:
                                print("Please choose a prompted answer")
                else:
                    print("Thank you")
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
                return


def exec2():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        while leave == False:
            ch=input("You see:" \
            "   a computer" \
            "   the door to leave ").capitalize()
            if ch == "The computer" or ch=="A computer":
                if puzzlesolved==False:
                    print("Something to do first")
                else:
                    print("The basement just opened, didn't it?")
                    baseopen=True
            elif ch == "The door to leave":
                leave=True
                return
            else:
                print("one of the prompted answers please")
        return


def exec3():
        global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
        leave=False 
        if hitem1==gruel and health<10 or hitem2==gruel and health<10:
            ch=input("Heal? ").capitalize().strip()
            if ch=="Yes":
                health+=1
                if hitem1==gruel:
                    hitem1=""
                elif hitem2==gruel:
                    hitem2=""
        if notesaccess==True:
                while True:
                    ch=input("Take notes? ").capitalize()
                    if ch == "Yes":
                        notesx=input("Write notes here: ")
                        dex=notes.index("")
                        notes.pop(dex)
                        notes.insert(dex, notesx)
                    elif ch == "No":
                        ch=input("read notes? ").capitalize()
                        if ch == "Yes":
                            for i in notes:
                                print(i)
                                break
                            break
                        elif ch == "No":
                            print("")
                            break
                        else:
                            print("Try 'yes' or 'no'")
                    else:
                        print("Try yes or no")
        while leave == False:
                ch=input("You see:" \
                "   a closet" \
                "   the door to leave ").capitalize()
                if ch == "The closet" or ch=="A closet":
                    if flashlightcollect==False:
                        if hitem1=="":
                            hitem1=flashlight
                            print("You got the flashlight")
                        elif hitem2=="":
                            hitem2=flashlight
                            print("You got the flashlight")
                        else:
                            print("Your hands are full")
                    if flashlightcollect==True:
                        print("An empty box")
                    leave=True
                elif ch == "The door to leave":
                    leave=True
                    return
                else:
                    print("one of the prompted answers please")
        return


def house():
    leave=False
    while leave==False:
        ch=input("You see" \
        "   The angel" \
        "   the path back ").strip().title()
        if ch=="The angel":
            ch=input("Is it time to go?")
            if ch=="Yes":
                print("Let us go, then")
                print("You won")
                win()
            else:
                print("I shall wait then")
        elif ch=="The path back":
            leave=True


def haven():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    left=0
    right=0
    enda=4
    back=False
    turncount=0
    print("It's your ending")
    while gamend==False:
        ch=input("The world is bright green, there is:"
                "   A path to the left"
                "   A path to the right"
                "   A path to the house ").strip().capitalize()
        if ch=="A path to the left":
            while left>0:
                left+=1
                if left==5:
                    print("Well wouldn't you know it")
                    print("\n")
                    print("\n")
                    print("\n")
                    print("\n")
                    print("There is a door, through the door sits a house that isn't familiar, a hand knocked on the door")
                    print("The peading wires came out of the door")
                    while gamend==False:
                        if health<1:
                            death()
                        if turncount==15:
                            if hitem1==umbrella or hitem2==umbrella and hitem1==raincoat or hitem2==raincoat:
                                gamend=True
                                print("The rain began to fall")
                                print("You went through the door")
                                print("Through the door you went home, the house isn't familiar, but the feeling of unfamiliarity now is")
                                print("You won")
                            else:
                                print("The rain began to fall")
                                print("A piece of the puzzle was missing")
                                print('"Goodbye"')
                                death()
                        print(health)
                        ch=input("Attack" \
                        "   Defend ").strip().capitalize()
                        if ch=="Attack":
                            print("You hit the pleading wires")
                            print("No you didn't")
                        elif ch=="Defend":
                            defense=random.randint(1,10)
                        else:
                            print("Not an option")
                        ench=random.randint(1,3)
                        if ench==1:
                            plead=input("PLEAD ")
                            timer=threading.Thread(target=haven, daemon=True)
                            timer.start()
                            timer.join(timeout=5)
                            if timer.is_alive():
                                health-=4
                                turncount+=1
                                print("You didn't plead")
                            else:
                                print("It plead back")
                                turncount+=1
                        if ench==2:
                            plead=input("PLEAD ")
                            timer=threading.Thread(target=haven, daemon=True)
                            timer.start()
                            timer.join(timeout=5)
                            if timer.is_alive():
                                health-=4
                                turncount+=1
                                print("You didn't plead")
                            else:
                                print("It plead back")
                                turncount+=1
                        if ench==3:
                            print("what are you waiting for?")
                ch=input("There is a path forward and a path back ")
                if ch=="A path forward":
                    left+=1
                elif ch=="A path back":
                    left-=1
                else:
                    print("A prompted answer please")
        elif ch=="A path to the right":
            while back==False:
                ch=input("Go back? ")
                if ch=="No":
                    right+=1
                elif ch=="Yes":
                    back=True
                else:
                    print("Please choose a prompted answer")
        elif ch=="A path to the house":
            house()
        else:
            print("A prompted answer, please")
                
                
def basement():
    global code, raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    leave=False
    success=False
    if baseopen==True:
        print("You're here")
        while leave == False:
            leave2=False
            ch=input("You see:" \
            "   electrical room" \
            "   bedroom" \
            "   grey door" \
            "   door to leave ").capitalize()
            if ch=="Electrical room":
                while leave2==False:
                    ch=input("You see:" \
                    "   electrical box" \
                    "   the door to leave ").capitalize()
                    if ch=="Electrical box":
                        ch=input("Turn the switch off? ").strip().capitalize()
                        if ch=="Yes":
                            print("It cried")
                            cry=True
                        elif ch=="No":
                            cry==False
                        else:
                            print("one of the prompted answers please")
                    elif ch=="The door to leave":
                        leave2=True
                    else:
                        print("one of the prompted answers please")
            elif ch=="Bedroom":
                leave2=False
                while leave2==False: 
                    ch=input("You see: " \
                    "   It's cradle" \
                    "   a notepad" \
                    "   the door to leave ").capitalize()
                    if ch=="It's cradle":
                        print("A cradle and it's watchful eye")
                        if cry==True:
                            print("The cradle is filled with one of it, the eye is closed as it weeps")
                            if hitem1==flashlight or hitem2==flashlight:
                                ch=input("Shine the flashlight on it? "
                                "   yes"
                                "   no ").capitalize()
                                if ch=="Yes":
                                    print("It has been lit")
                                    if hitem1==flashlight and hitem2==flashlight:
                                        ch=input("Shine the other flashlight on the eye?" \
                                        "   Yes" \
                                        "   No ").strip().capitalize()
                                        while success==False:
                                            if ch=="Yes":
                                                print("The eye is watching it")
                                                print("It began to play with the numbers on it's mobile")
                                                print(code)
                                                success=True
                                            else:
                                                print("Try again")
                        if cry==False:
                            print("An empty cradle, you're being watched")
                    elif ch=="Notepad":
                        print("" \
                        "   I'm a star in the sky but held by man, what am I?" \
                        "   "   \
                        "   The twin of the star, but never to shine as bright, what am I?" \
                        "   "   \
                        "   I am you, I am not you, I am anything and I am nothing, I can show you the truth, I can show you lies, I am nothing but mimicry, What am I?" \
                        "   "   \
                        "   In the dark I appear, but without the prying I can't be more than the dark itself"  \
                        "   "   \
                        "   I control it's sun, I control it's moon, my veins hold power and my heart is flipped, what am I?")
                    elif ch=="The door to leave":
                        leave2=True
                    else:
                        print("Choose one of the prompted answers")
            elif ch=="Grey door":
                leave2=False
                while leave2==False:
                    ch=input("Would you like to enter the code? ").strip().capitalize()
                    if ch=="Yes":
                        ch=list(input("What was the old code again?: "))
                        if ch==code:
                            print("You went through")
                            haven()
                        elif not ch==code:
                            print("You'll have to ask it")
                        else:
                            print("That isnt the code")
                    elif ch=="No":
                        print("You left")
                        leave=True
                    else:
                        print("A prompted answer please")
            elif ch=="The door to leave":
                leave=True
            else:
                print("A prompted answer please")
        return


def food():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    leavee=False
    while leavee==False:
        ch=input("You see:" \
        "   The kitchen" \
        "   The storage room" \
        "   The dining room" \
        "   The door to leave ").capitalize()
        if ch=="The kitchen":
            
                 
                 
            kitchen()
        elif ch=="The storage room":
            
                 
                 
            storage()
        elif ch=="The dining room":
            
                 
                 
            dining_room()
        elif ch=="The door to leave":
            
                  
                 
            leavee=True
            return
        else:
            
                  
                 
            print("Please choose a viable option")


def ofc():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    leavee=False
    while leavee==False:
        ch=input("You see:" \
        "   Office 1" \
        "   Office 2" \
        "   Office 3" \
        "   Break room" \
        "   Meeting room"
        "   The door to leave ").capitalize()
        if ch=="Office 1":
            
                 
                 
            office1()
        elif ch=="Office 2":
            
                 
                 
            office2()
        elif ch=="Office 3":
            
                 
                 
            office3()
        elif ch=="Break room":
            
            
                 
                 
            breakroom()
        elif ch=="Meeting room":
            
            
                 
                 
            meetingroom()
        elif ch=="The door to leave":
            
            
                 
                 
            leavee=True
        else:
            
            
                 
                 
            print("one of the prompted answers please")


def exec():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    leavee=False
    while leavee==False:
        ch=input("You see:" \
        "   executive office 1" \
        "   executive office 2" \
        "   executive office 3" \
        "   Break room" \
        "   the basement door" \
        "   The door to leave ").capitalize()
        if ch=="Executive office 1":
            
            
                 
                 
            exec1()
        elif ch=="Executive office 2":
            
            
                  
                 
            exec2()
        elif ch=="Executive office 3":
            
            
                 
                 
            exec3 ()
        elif ch=="Break room":
            
            
                 
                 
            breakroom()
        elif ch=="The basement door":
            
            
                 
                 
            if baseopen==True:
                
                     
                     
                basement()
        elif ch=="The door to leave":
            
            
                 
                 
            leavee=True
        else:
            
            
                 
                 
            print("Please choose a prompted option")


def outside():
    global raincoat, penandpaper, flashlight, gruel, umbrella, crowbar, knife, notes, closetstorage3, closetstorage2, closetstorage1, abrase, desp, nutri, odamage, health, hitems, hitem2, hitem1, raincoatcollect2, crowbarcollect2, umbrellacollect2, flashlightcollect2, puzzlesolved, manfed, crateopen, angel, wiredead, massdead, raincoatcollect, crowbarcollect, flashlightcollect, umbrellacollect, inhaven, look, cry, dead, flee, storageaccess, kitaccess, baseopen, gamend, notesaccess
    print("You don't remember")
    global gamend
    while gamend==False:
        ch=input("You see:" \
        "   The food building" \
        "   The office building" \
        "   The executive building ").capitalize()
        if ch=="The food building":
            
            
                 
                 
            food()
        elif ch=="The office building":
            
            
                  
                 
            ofc()
        elif ch=="The executive building":
            
            
                  
                 
            exec()
        else:
            
            
                 
                 
            print("Please choose a prompted option")

baseopen=True
hitem1=flashlight
hitem2=flashlight
basement()
    