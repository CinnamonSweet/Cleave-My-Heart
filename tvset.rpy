label chapter1:
    scene bg_SetHouseExt
    "Neige runs, his pace frantic but his breathing steady. His face is strained and his expression striken with fear and panic."
    "The sound of his footsteps could be heard a mile away on the sidewalk the steady bounds making it seem as though a horse had come trotting down the neighborhood."
    show neige costume concerned at center with moveinright
    nei "Come on! Come on! Not him! Not him!"
    "He came to a sudden stop, scanning the facade for the address."
    "Neige scrambled to jump up the steps of the house's entrance, looking as though there was nothing in his mind but fear."
    "Neige lifts up a hand towards where the door should have been, and starts knocking on the air."
    "He looks down at his hand{w} and then up at the entrance to Vil's home."
    "Vil's door is wide open, not open a crack or even askew to where one might have to check for mice when they get back."
    "No.{p}It's agape as though something was inviting his curiousity to take him further in."
    "He leans his head in a little."
    hide neige
    show neige costume concerned at left with moveinleft
    nei "...Vil... {p}Are you there?"
    hide neige
    "Neige gets nothing but silence in response. It appears as though the house is empty."
    "And yet, for whatever reason he starts to slowly walk in."
    #"The lights are off and that's making it more difficult to see."
    "The lights are off in the room, he squints pawing at the wall closest to the enterance."
    #play flicking audio
    "Flicking the switch, there is a pause in the room. Like the walls themselves are waiting for breath."
    "There was no light."
    show neige costume smile at center
    nei "...well, I guess it can't be helped."
    "Neige tried to laugh as he went to take his phone out of his pocket."
    nei "Maybe..."
    hide neige
    "He turned on the flashlight, and while the room was far easier to see it wasn't like the entire environment was bathed in light."
    "Now that he had any kind of light he was able to get some kind of vision in this situation. Scanning the room he made a little noise of discomfort."
    "The floor up until only a couple paces inside seems to be littered with thousands of shards of broken glass. Anything reflective seems to be shattered into glistening fragments."
    show neige costume thinking
    nei "It looks like a fight broke out in here..."
    "Neige doesn't know how or why else Vil's couch or coffee table would be used as a barracade."
    "Neige sighs, acting as if his heart grew 10lbs heavier."
    "He hasn't heard from Vil, and it's not like Vil would willingly leave his home like this. Neige shivers at the implications."
    "He hesitantly takes a step into Vil's living room. The air is as crisp as an apple, sharp as a blade, and much to thin to breathe in, leaving Neige feeling awfully light-headed."
    "Outside his house, the air was more normal. Heavy with moisture, the night overwhelmed it with dew."
    "The only thing that was crisp out there was the leaves, dried and decrepid, waiting for the winter to inevitabley take them away."
    "Every hair was on it's end from the moment he stepped in. His whole body became one big goose-bump."
    "And now, the feeling is only getting worse. He issn't quite sure how to explain it, but everything around him seems...off. Almost fake, in a sense."
    "The glass he'd found was sharp around the edges, but dull where it counted. The splinters of Vil's table looked both crooked, yet smoothed. "
    "And every additional second in Vil's house made it all the more evident that something was wrong."
    scene bg_SetHouseInt
    "The gears begin turning in Neige's head until suddenly he threw himself backwards a couple steps as he realized the implications."
    show neige costume concerned
    "Neige didn't know why he was shouting really, he didn't know what else he could do either. It felt like this entire place dampened his voice. Muting him as though his voice, and by extension him, were never meant to exist in this space in the first place."
    hide neige
    "Neige needed to find Vil now. But... he didn't know where to check."
    #all will lead to a pop up screamer jumpscare
    menu:
        "Upstairs":
            jump moviestairs
        "Bathroom":
            jump moviebathroom

label moviestairs:
    "Upstairs... he didn't know why but that sounded like the best possible option at the moment."
    "He took a deep breath and turned to look towards the stairs.{p} When he looked up he couldn't help but feel that sense of unease deepen further."
    "There was something off with what was upstairs. The air seemed to still, and the fine particulate matter that constantly floats in the air seemed to never cross that threshold. The air up there untouched by the dregs down below."
    "He couldn't fully make out what was up there all he was certain of was that whatever it was did not seem to work on the same reality as him."
    "if it was then the dust in the air shouldn't seem like it just bounces off the empty space, like there was a ceiling there."
    show neige costume hesitant at center
    nei "Well... I don't want to do this but Vil needs me!"
    "Neige shut his eyes as hard as he could so that he could and took as many hesitant steps over as he could."
    "It felt excruciating to do, but not doing it could spell out who knows what horrible fate for Vil..."
    nei "{size=*0.5}It'll be fine... I'm sure it'll allllll be fine..."
    "And yet, Neige felt like there was more and more to fear. But he continued to just keep stepping and stepping until his heavy heart would stop beating so fast."
    scene bg_housestairs
    "By the time all of his anxities were quelled he realized that he had already gotten upstairs."
    "The house itself seemed to be normal, but at the top of the stairs he again found another shattered mirror."
    show neige costume scared
    nei "Oh..."
    extend "I never realized... how many mirrors you've had until now..."
    "Neige let out a hesitant laugh."
    hide neige
    "Neige slowly creeped through the hallway trying to find some form of life. And yet, it seemed like the only signs he would get would be the same we'd get on Mars."
    "All he could find were worn aware traces, as though Vil had his encounter with whatever he was fighting in his home... not today, not yesterday... but far before with only the lack of dust giving the truth away."
    scene bg_househallway
    menu:
        "The air is cold and stale":
            "It didn't make much sense but the air felt stale, as though there was no circulation between the upper and lower floors."
            "It was like there was some kind of invisible barrier between the two. Like a magnetic field with how consistent and permanent the lack of flow seemed."
            "No, scratch that, stronger than a magnetic field; a magnetic field would have left some minor amount of flow between the two."
            "He stood in place at the threshold of the change for a bit of time."
            "Just... {w}marveling at the odd shift in environment."
    "Downstairs he had already thought it felt like a place outside of normal time, but up here it felt like he had stepped into a pocket dimension that was in no time at all."
    "He continued forth... going down the hallway as it seemed to stretch on further and further than it reasonably should."
    #cue Nightmare creature behind Neige talking to him and trying to touch him and get him to look at it
    mysteryman "{cps=*0.33}..."
    "Neige felt light breathing down his neck, it wasn't like he could hear it but he could {i}something{/i} that resembled breath but cold tickle his neck."

label moviebathroom:
    "Of course! The bathroom! Why didn't he think of it sooner?"
    "If Vil were to hide out anywhere on the first floor it would {b}have{/b} to be the bathroom!"
    "It was the only room on the first floor of Vil's house that actually had locks."
    "Neige decided he had to try and make pace as quickly as possible to Vil's bathroom."
    scene bg_housebathroom
    "He threw himself against the door, pounding against it's wooden surface with all the force he could muster."
    play sound knockknock
    nei "Vil! Are you in there?!"
    "Hopefully if he could find him he'd finally explain to him what was going on!"
    play sound knockknock
    nei "Vil! Are you in there?!"
    "Hopefully if he could find him he'd finally explain to him what was going on!"
    nei "Vil please! Please let me-"
    "He'd explain the entire thing to him and then everything would be fine because they'd be able to talk this out."
    play sound knockknock
    "The door opened lazily. He had pounded the door until he had thought it was going to leave splinters in him... {p}and it opened as though he had gently pushed it with the tip of his finger."
    nei "Vil... are you in here?"
    "The deafening silence welcomed him."
    "Vil wasn't in the bathroom."
    menu:
        nei "What should I do..."
        "Inspect the room":
            nei "Something seems wrong in here..."
            "Neige forced his attention to the mirror that hung above the sink. It was an elegant thing much like all else Vil kept in his life."
            "It was smashed through."
            "He thinks he sees something in the corner of the mirror."
            "In fact, he thinks th-"
            show screen jumpscare("")#remember to add jumpscare location marker
            #play audio screamer
        "Leave and check another room":
            "Neige decided that he didn't want to linger in the room. He grimaced, which looked wrong on his angelic face and decided he'd have to check some place else."
            "Neige took a hesitant step outside and-"
            show screen jumpscare("")#2nd jumpscare marker
            #play audio screamer

label endoffilming:
    ("Director") "That's a wrap!"
    show director at left
    ("Director")"Neige, that was beautiful! I could almost think you were going to die if it wasn't for Fred sticking that camera in your face!"
    show neige costume happy at midright
    nei "Oh! Really? That's such a nice thing to say. But, I think that Vil was the real star here."
    nei "I don't think I could have performed nearly as well if he didn't do such a good job with his role."
    "Vil walked out of the hall of mirrors and all of its shards of movie glass. If he didn't get this fake blood off his face now he might actually kill someone."
    vi "I'll be in my trailer."
    "That was all the warning he needed to give for his behavior before he started walking."
    "He had some makeup wipes in there and they should be useful for trying to get the fake blood off his face before he went over to crafty to get lunch."
    nei "Oh! Vivi, wait! I need to head over to my trailer anyways, so why don't we go together?"
    "Vil looked at Neige a bit annoyed. He, oh so conveniently, needed to also go to his trailer? As though he wasn't in the middle of a conversation with the director before Vil had announced his departure."
    "But Vil thinks it's at least better to have safety in numbers. Sure nothing had happened before with this shoot, but you can never be fully certain."
    "So, he chose to let Neige just come along even if it was a little grating how flippantly he ended his conversation with the director. Over something as little as walking him to his trailer."
    "He continued to walk without a word. If Neige really wanted to come along, he'd have to chase him. Vil wasn't going to wait for him."
    hide neige
    hide director
    scene bg_backlot
    "And chase he sure did."
    "Vil soon found himself with a little annoyance behind him that he couldn't shake. He had thought that he'd made himself clear but it seems like he'd have to be downright rude in order for Neige to leave him alone!"
    show vil costume thinking
    vi "Does he not have anything better to do!?"
    hide vil
    show vil costume annoyed
    #figure out how to make him sound less like he's angry with Neige for existing
    vi "Neige is there anything that you think you could be doing right now?"
    hide vil
    show vil costume annoyed at midleft
    show neige costume neu at midright
    nei "Oh! I have a lot less to do to get out of my costume I guess. My costume's honestly comfortable enough I could wear it off set if I wanted to."
    "Neige let out a giggle as he looked at Vil."
    nei "Is that an issue?"
    vi "No."
    hide vil
    hide neige
    "An awkward silence overtook the two as they continued walking. Vil continued to his dressing room."
    show neige costume sweet at center
    nei "You know...{p} I really like working with you Vil..."
    menu:
        "Thank You.":
            if (NeigeUnlocked):
                $NeigeLove =+ 10
            hide neige
            show neige costume happy at midright
            show vil costume fakenice at midleft
            vi "Oh, thank you. It's quite the experience working with you as well."
            "Vil smiled a fake smile dripping with poison, while Neige got a smaller more natural and sweet smile on his face."
            "Neige continued to trot behind him and Vil tried to ignore how it seemed to just make Neige choose to get closer."
            jump prologuefinal
        "I don't like working with you.":
            show neige costume sad at midright
            show vil costume upset at midleft
            vi "I tolerate working with you."
            nei "Oh... that's not what I would've expected..."
            "Vil rolled his eyes, ignoring Neige, as Neige stopped tossing what he had heard around in his head."
            hide neige
            hide vil

            jump prologuefinal
        "Placeholdertext":
            jump prologuefinal
label prologuefinal:
    hide neige
    hide vil
    "Vil grimaced as he went into his trailer. He didn't know why Neige chose to follow him about... or well he did, but he didn't like it."
    show neige silohettes at center
    "Neige had been a stubborn problem for him and no matter what he did Neige"
    jump openingceremony