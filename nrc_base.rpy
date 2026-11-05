#sets up the schedule for the time frame
#moved these here to fix a bug I was receiving
default Month = ["September", "October", "November", "December", "January", "February", "March", "April", "May", "June"]
default currentmonth = 0
default season = ["Fall", "Winter", "Spring"]
default currentseason = 1

label scheduler:
    default n = Month[currentmonth]
    if dayofweek >= 0 && dayofweek < 6:
        jump schoolschedule
    elif dayofweek == 6:
        jump weekendschedule
    elif dayofweek =< 6:
        $dayofweek = 0
        jump schoolschedule
    else:
        "Did you delete a variable?"
        return
    #special month progressor for February based on 2018
    if dayofmonth == 28:
        if Month[currentmonth] = "February":
            $dayofmonth = 1
            $currentmonth = Month[7]
    elif dayofmonth == 30:
        if n !%2:
            $dayofmonth = 1
            $currentmonth = Month[currentmonth+1]
    elif dayofmonth == 31:
        $dayofmonth = 1
        $currentmonth = Month[currentmonth+1]
    elif dayofmonth < 31:
        "how did you do that"
        return
    if Month[currentmonth] == "November" & dayofmonth == 16:
        $currentseason + 1
    elif Month[currentmonth] == "March" & dayofmonth == 1:
        $currentseason + 1

#might rework this structure to be more usable and readable for basic class setup
label schoolschedule:
    if currentseason == 1:
        scene bg_nrchall fall
    elif currentseason == 2:
        scene bg_nrchall winter
    elif currentseason <= 3:
        scene bg_nrchall spring
    jump classes

label weekendschedule:
    if currentseason == 1:
        scene bg_vroom fall
    elif current season == 2:
        scene bg_vroom winter
    elif current season <= 3:
        scene bg_vroom spring
    jump weekend

label classes:
    #this is where the stuff for the class schedule stuff will go

label weekend:
    #this is where weekend planning stuff goes
    
    


    