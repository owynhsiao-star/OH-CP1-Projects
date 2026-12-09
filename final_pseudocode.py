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
#FUNCTION writhing mass fight
    #SET battlegrid to a 3x3 grid
    #SET battlocat to center
    #SET enlocat to center
    #SET enhel to 10
    #SET enda to 2
    #SET flee to false
    #IF dead is false
        #WHILE enhel is more than 0 and health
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
                #UPDATE health - enda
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
            #SET dead to true
            #END FUNCTION
        #ELIF health is 0
            #restart from last save
    #ELSE
        #END FUNCTION
#WHILE game end is false
    #SET rain timer to 30
    #OUTPUT "You're outside, there are three grey brutalist buildings around you, the ground is wet and theres a timer counting down above you"
    #INPUT "Would you like to go to:
    #       The office building
    #       The food building
    #       The executive building"
    #IF the user chose   