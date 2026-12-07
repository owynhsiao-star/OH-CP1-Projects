#SET game end to false
#SET knife to weapon, 4 damage
#SET gruel to food, 1 nutrition, can be used to feed starving man
#SET key to tool for kitchen, opens the kitchen
#SET pen to tool, can be used for writing on paper
#SET paper to material, can be written on up to 10 times each paper
#SET umbrella to tool and weapon, can be used to give an extra ten seconds on the rain timer, set damage to 2
#SET rain coat to tool, can be used without using either carry slot, extends rain timer by 10 seconds, if you have both rain coat and umbrella you become immune to rain
#SET crowbar to tool, can be used to open crates in storage, set damage to 4
#SET
#WHILE game end is false
    #SET rain timer to 30
    #OUTPUT "You're outside, there are three grey brutalist buildings around you, the ground is wet and theres a timer counting down above you"
  