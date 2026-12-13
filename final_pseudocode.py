#SET game end to false
#SET knife to weapon, 4 wdamage
#SET gruel to food, 1 nutrition, can be used to feed starving man
#SET key to tool for kitchen, opens the kitchen
#SET pen to tool, can be used for writing on paper
#SET paper to material, can be written on up to 10 times each paper
#SET umbrella to tool and weapon, can be used to give an extra ten seconds on the rain timer, set wdamage to 2
#SET rain coat to tool, can be used without using either carry slot, extends rain timer by 10 seconds, if you have both rain coat and umbrella you become immune to rain
#SET crowbar to tool and weapon, can be used to open crates in storage, set wdamage to 4
#SET mirror to tool, able to be used to make a second copy of one item
#SET computer to tool, cannot be picked up, used to save progress
#SET bkey to tool for basement, used to open the basement
#SET flashlight to tool, used to light up dark areas
#SET ohealth to 10
#SET odamage to 1
#SET onutrition to 5
#SET odesperation to 5
#SET oabrasiveness to 5
#SET mainplacelist to outside, food building, office building, executive building, outside
#SET foodlist to kitchen, storage, dining room
#SET officelist to office 1, office 2, office 3, break room, reception
#SET execlist to meeting room, break room, executive office 1, executive office 2, executive office 3
#SET baselist to electrical room, bedroom, door
#SET location to outside
#SET hitem1 to nothing
#SET notesaccess to false
#SET notes to an empty list
#SET writhmassf to false
#SET wirefight to false
#SET doorsolved to false
#SET basementunlock to false
#SET kitchenunlock to false
#SET storageopen to false
#SET pleadwirefight to false
#SET puzsolve to false
#SET closetspace to nothing
#SET raintimer to 30
#FUNCTION writhing mass fight
    #SET battlegrid to a 3x3 grid
    #SET battlocat to center
    #SET enlocat to center
    #SET enhel to 10
    #SET enda to 2
    #SET flee to false
    #IF dead is false
        #WHILE enhel is more than 0 and health is more than 0
            #IF flee is true 
                #END FUNCTION
            #OUTPUT "You are " battlocat
            #INPUT "Would you like to:
            #   attack
            #   leave
            #   move"
            #IF flee is false
            #IF the user chose attack
                #IF the user is holding a weapon
                    #SET damage to wdamage
                    #UPDATE enhel - damage
                #ELSE
                    #SET damage to odamage
                    #UPDATE enhel - damage
            #ELIF the user chose leave
                #SET flee to true
            #ELIF the user chose move
                #INPUT"Would you like to go:
                #   up
                #   down
                #   left
                #   right"
                #IF the user chose up
                    #UPDATE battlocat up one
                #IF the user chose left
                    #UPDATE battlocat left one
                #IF the user chose down
                    #UPDATE battlocat down one
                #IF the user chose right
                    #UPDATE battlocat right one
            #SET enemy choice to random number from 0 to 1
            #OUTPUT "The enemy is " enlocat
            #IF enemy choice is 0
                #IF enlocat is top middle
                    #SET storage to true
                    #OUTPUT "The wall came down and revealed the storage room"
                #UPDATE health - enda
                #UPDATE abrasiveness + 1
            #ELSE 
                #SET enchoice2 to random number from 0 to 3
                #IF enchoice2 is left
                    #UPDATE enlocat one to the left
                #IF enchoice2 is 1
                    #UPDATE enlocat one to the right
                #IF enchoice2 is 2
                    #UPDATE enlocat one up
                #IF enchoice2 is 3
                    #UPDATE enlocat one down
        #IF enhel is 0
            #SET writhmassf to true
            #END FUNCTION
        #ELIF health is 0
            #restart from last save
    #ELSE
        #END FUNCTION


#FUNCTION kitchen
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   gruel
        #   a knife
        #   The door to leave"
        #IF the user responded gruel
            #SET hitem1 to gruel
        #IF the user responded knife
            #SET hitem1 to knife
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION Storage
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   crates
        #   The door to leave"
        #IF the user responded cratres
            #IF the user has a crowbar
                #OUTPUT "The crates were opened, most filled with gruel, one with the key to the kitchen"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION Dining room
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   A drawer
        #   The door to leave"
        #IF the user responded drawer
            #INPUT "Heal?"
                #IF the user responded yes
                    #UPDATE health + 1
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION office 1
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   Paper and pens
        #   A closet
        #   The door to leave"
        #IF the user responded Paper and pens
            #SET notesaccess to true
        #IF the user responded "A closet"
            #IF hitem1 is nothing
                #SET hitem1 to umbrella
            #ELIF hitem2 is nothing
                #SET hitem2 to umbrella
            #ELSE
                #OUTPUT "Your hands are full"
            #OUTPUT "An umbrella"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION office 2
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   Paper and pens
        #   A closet
        #   The door to leave"
        #IF the user responded Paper and pens
            #SET notesaccess to true
        #IF the user responded "A closet"
            #IF hitem1 is nothing
                #SET hitem1 to crowbar
            #OUTPUT "A crowbar"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION

#FUNCTION office 3
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   Paper and pens
        #   A closet
        #   The door to leave"
        #IF the user responded Paper and pens
            #SET notesaccess to true
        #IF the user responded "A closet"
            #IF hitem1 is nothing
                #SET hitem1 to wetcoat
            #OUTPUT "A wetcoat"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION breakroom
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   A mirror
        #   The door to leave"
        #IF the user responded A mirror
            #FOR every item in mainplacelist
                #FOR every item2 in item
                    #OUTPUT item2
            #INPUT "Which room should it reflect?"
            #FOR item in mainplacelist
                #FOR item2 in item
                    #IF user responded with item2
                        #OUTPUT items in item2
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION reception
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   A computer
        #   The door to leave"
        #IF the user responded A computer
            #SET hitems1 to hitem1
            #SET hitems2 to hitem2
            #SET writhmassfs to writhmassf
            #SET healths to health
            #SET doorsolveds to doorsolved
            #SET storages to storage
            #SET kitchens to kitchen
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION meeting room
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #IF writhmassf is true and storageopen is true
        #INPUT "Would you like to:
        #   Leave
        #   enter storage"
    #ELIF writhmassf is true and storageopen is false
        #INPUT "Would you like to:
        #   leave
        #   enter storage"
    #IF abrasiveness is 10
        #SET storageopen to true
        #OUTPUT "The cracked wall came down, revealing the storage room"
    #CALL writhing mass fight
    #END FUNCTION


#FUNCTION exec1
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   A man under the table
        #   The door to leave"
        #IF the user chose the man under the table
            #OUTPUT "He looks starving"
            #IF abrasiveness is more than 8
                #OUTPUT "You said something rude"
                #OUTPUT "He told you the solution to the puzzle"
                #SET puzsolve to true
            #ELIF abrasiveness is less than 9
                #OUTPUT "He looks starving"
                #IF hitem1 or hitem2 is gruel
                    #INPUT "Give gruel to the starving man?"
                        #IF user gives gruel
                            #SET puzsolve to true
                            #OUTPUT "he told you the answer"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION

#FUNCTION exec2
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   A computer with a puzzle on it
        #   The door to leave"
        #IF the user responded computer
            #IF puzsolve is true
                #OUTPUT "A door opened in a building far away"
            #IF puzsolve is false
                #OUTPUT "You couldn't solve it"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION exec3
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   A flashlight
        #   The door to leave"
        #IF the user responded Flashlight
            #SET hitem to flashlight
            #SET closetspace to hitem
            #OUTPUT "You obtained the flashlight and set down " + hitem
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION electrical room
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #INPUT "You see:
        #   An electrical box
        #   The door to leave"
        #IF the user responded electrical box
            #INPUT "Turn the lights off?"
                #IF the user responded yes
                #OUTPUT "the bedroom lights turned off"
        #IF the user responded "The door to leave"
            #SET leave to true
    #END FUNCTION


#FUNCTION bedroom
    #SET leave to false
    #IF notesaccess is true
        #INPUT "Would you like to take notes?"
            #IF they said yes
                #INPUT "What would you like to write down?"
                #ADD what they wrote down to notes
        #INPUT "Would you like to read notes?"
            #IF yes 
                #OUTPUT notes
    #WHILE leave is false   
        #IF the lights are on
            #INPUT "You see:
            #   An empty crib
            #   An eye 
            #   A notepad on the table
            #   The door to leave"
            #IF the user responded crib
                #OUTPUT "It's empty, but you hear babbling"
            #IF the user responded eye
                #OUTPUT "Shes looking at you"
            #IF the user responded notepad
                #OUTPUT "There are five riddles,
                #   "I’m as a star in the sky, but held by man, what am I?”
                #   “The twin of the star, but never to fly quite as high”
                #   “I am you, I am not you, I am anything and nothing, I can show you the truth, I can show you lies, I am nothing but mimicry,  what am I?”
                #   “In the dark I appear, but without the prying I can’t be more than the dark itself”
                #   “I control it’s sun, I control it’s moon, my veins hold power and my heart is flipped, what am I?”
            #IF the user responded "The door to leave"
                #SET leave to true
    #END FUNCTION


#OUTPUT "you're outside, it's foggy and raining slightly, there are three brutalist buildings"
#WHILE game end is false
    #IF location is outside
        #FOR item in mainplacelist
            #INPUT "Would you like to go to" + item
        #IF the user responded with Food building
            #INPUT "would you like to go to:
            #       Kitchen
            #       storage
            #       Dining room"
            #IF user responded kitchen
                #CALL kitchen
            #IF user responded dining room
                #CALL dining room
            #IF user responded storage
                #IF storageopen is true
                    #CALL storage
                #ELSE
                    #OUTPUT "It's locked"
        #IF the user responded office building
            #INPUT "would you like to go to: 
            #       Office 1
            #       Office 2
            #       Office 3
            #       Break room
            #       Reception
            #IF user responds office 1, 2, or 3
                #CALL corresponding function
            #IF user responded break room
                #CALL break room
            #IF user responded reception
                #CALL reception
        #IF the user responded executive building
            #INPUT "Would you like to go to:
            #       Executive office 1
            #       Executive office 2
            #       Executive office 3
            #       break room
            #       Meeting room"
            #IF the user responded meeting room
                #IF writhmassf is false
                    #CALL writhing mass fight
                    #CALL meeting room
                #IF writhmassf is true
                    #CALL meeting room
            #IF the user responding executive office 1 2 or 3
                #CALL corresponding function
            #IF the user responded break room
                #CALL break room
    #IF nutrition is more than 0
        #UPDATE nutrition - 1
    #IF desperation is less than ten
        #UPDATE desperation + 1

