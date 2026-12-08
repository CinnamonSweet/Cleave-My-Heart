#int variables
default LeonaLove = 0
default MalleusLove = 0
default IdiaLove = 0
default CaterLove = 0
default RookLove = 0
default TreyLove = 0
default LiliaLove = 0
default NeigeLove = 0
default TreyLust = 0
default dayofmonth = 3 #The first day where date matters in the game is the 3rd of September
default dayofweek = 0 #0 is Monday 
default morality = 5 #Different morality levels affect different gameplay elements throughout the process and affect what endings you can unlock

#booleans
default NeigeUnlocked = False
default CaterChosen = False

#Array variables to be a little more human-readable
#I think I'll get rid of July and August as options bc of summer break and this taking place over one school year
#December and January can stay even though they canonically have a winter break bc I can skip the 2-3 weeks for their break
#set up like this so I can have the current month string set to a place in the array 


#name variables
define vi = Character("Vil", color = "C25AF2") #A nice lavender
define crow = Character("Crowley", color = "080E54") #Deep blue
define mir = Character("Dark Mirror") #default
define mal = Character("Malleus", color = "0EC72E") #green kinda like Toothless's eyes
define cat = Character("Cater", color = "E00909") #deep red
define tr = Character("Trey", color = "13451C") #nice mossy forest green
define rk = Character ("Rook", color = "471E5C") #either a leathery brown or like purple velvet
define li = Character("Lilia", color = "D611A4") #hot pink
define ia = Character("Idia", color ="2727F5")
define le = Character("Leona", color = "FDB621") #dusty yellow
define nei = Character("Neige", color = "8CB7F5") #change the color to like a baby blue
define mysteryman = Character("???", color = "FFFFFF")#change the color to be something like a stark white

#inventorystuff
default interactableisobject = False
default inventoryitem = []
default itemdescription = {"knife": "Not exactly the sharpest weapon, but it could be useful."}

#sprite positions
transform midleft:
    xpos 0.25
transform midright:
    xpos 0.5

#player stat blocks that's right, it's stats
#might implement stat decay or something
#highest one should be 10
default playerstr = 6
default playersan = 10
default playerrep = 10 #Reputation makes it so that people are more or less likely to want to hang around you, you could weasel your way out of a death in some circumstances if you have a high enough reputation
#reputation is based on something like playerrep = ((playerchar+playersan)/2)+playerrep but it cannot exceed 10
#these one's shouldn't decay bc it's like literally just actual classwork for this
default playeralc = 0
default playerhis = 2
default playerallotherclasses = 5
default playerchar = 7 #starts as a 7 because you are Vil Schoenheit, should decay naturally if you don't talk to ppl but cannot reach 0 unlike other stats bc Vil Schoenheit 
#dynamically can alter (e.g. common sense can be altered by choosing key choices such as who you'd like to hang out with alone between Normal McNormalson and Rook Hunt)
default playercomsen = 3
default playermorality = 5 #Different morality levels affect different gameplay elements throughout the game and affect what ending you get, you can go through the same route and get a completely different ending in certain cases depending on morality
default playerblot = 0 #works inversely to every other stat; the higher it is the worse it is


#init:
    #if persistent.good_endc and persistent.good_endr == True: