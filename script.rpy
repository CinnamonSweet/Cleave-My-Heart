# The script of the game goes in this file.
# Declare characters used by this game. The color argument colorizes the
# name of the character.

# The game starts here.

label start:
    scene bg_nrcext

    crow "{cps=*0.5}Oh, Dark Mirror I beckon thee.{p}Reflect unto your surface the answers I seek.{/cps}"
    crow "{cps=*0.5}We'll soon our chrysalis, as season have changed{p}So, animate a new genesis, and show me their names.{/cps}"

    scene bg_nhallway

    crow "{cps=*0.5}Amongst our alumni, stands the strongest of scholars{p}And as such, our disciples shall carry said honor.{/cps}"
    crow "{cps=*0.5}Within every biome, there's weakness and wrath{p}Some rise from the flames, and some burn with the ash.{/cps}"

    scene cg_preopeningceremony

    crow "{cps=*0.5}Foretell towards the world, whom will fly in the wind?{p}And who in our walls, will die with the seasons?{/cps}"
    crow "{cps=*.5}Whose mirth magnum opus will soon go ascant?{p}With truth at your tongue{/cps}{cps=*0.1} who is a monster, and who is a man?{/cps}"

    scene bg_nrcmirrorhall

    #fix positioning issues
    show darkmirror at midleft
    show crow neutral at midright

    mir "I searched far and I have searched wide. There is nothing that has escaped my eyes."

    #mirror explains all the upcoming boys and silohettes of them show up as he does so

    jump chapter1
