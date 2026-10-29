label bad_endc1:
    $ persistent.bad_endc1 = True
    "Cater ending I unlocked"
    menu:
        "delete all data":
            jump resetallendings
        "nah":
            $ renpy.quit()
    return

label good_endc:
    $ persistent.good_endc = True
    return

label bad_endc2:
    $ persistent.bad_endc2 = True
    return

label resetallendings:
    $ persistent._clear()
    return
