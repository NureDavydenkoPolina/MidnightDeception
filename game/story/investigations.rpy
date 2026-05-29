#region choice that leads to 5 mini-games
label investigation:

    stop music fadeout 1
    play music main_theme

    if minigames_done >= 2:
        jump final_decision

    scene daniel_office
    with fade

    'I need to choose my next step carefully.'

    menu:
        'Stay in the office.' if len(office_actions_done) < 2:
            jump location_office

        'Go to the living room.' if "living" not in visited_rooms:
            $ visited_rooms.append("living")
            jump location_livingroom

        'Go to the kitchen.' if "kitchen" not in visited_rooms:
            $ visited_rooms.append("kitchen")
            jump location_kitchen

        'Go to the balcony.' if "balcony" not in visited_rooms:
            $ visited_rooms.append("balcony")
            jump location_balcony

#endregion 

#region stay in office
label location_office:

    scene daniel_office
    with fade

    'This room still holds answers.'

    menu:
        'Search for clues.' if "search" not in office_actions_done:
            $ office_actions_done.append("search")
            jump search_minigame

        'Analyze alibis.' if "match" not in office_actions_done:
            $ office_actions_done.append("match")
            jump match_minigame


label search_minigame:
    play music "audio/mg_escape_music.mp3"

    $ clue1_found = False
    $ clue2_found = False
    $ clue3_found = False
    $ clue4_found = False
    $ clue5_found = False

    $ penalty_token = 0
    $ penalty_text = ""

    $ search_timer = 60

    call screen mg_search_intro
    call screen mg_search

    if clue1_found and clue2_found and clue3_found and clue4_found and clue5_found:

        scene daniel_office
        with fade

        'I step away from the desk.'

        'The pieces finally start connecting.'

        'Too many traces point in the same direction.'

        'Ann was here.'

        'Not just before the scream.'

        'Much closer to the moment Daniel died.'

        'The perfume.'

        'The amulet.'

        'The glass.'

        'None of it proves she killed him.'

        'But it proves something.'

        'She`s hiding more than she admits.'

        $ suspicion_ann += 2

        'Ann became more suspicious.'

        $ minigames_done += 1

        jump investigation

        return

    else:

        scene daniel_office
        with fade

        stop music fadeout 1

        play music main_theme

        'Damn it.'

        'I wasted too much time.'

        'Nothing feels clear anymore.'

        'The others are already starting to notice me wandering around the office.'

        'And without real evidence...'
        
        $ suspicion_mc += 1

        'I only look more suspicious.'

        $ minigames_done += 1

        jump investigation

        return

label match_minigame:
    play music "audio/mg_escape_music.mp3"

    'I try to reconstruct everyone`s story.'

    menu:
        'You figured out contradictions.':

            $ max_susp = max(suspicion_sophie, suspicion_ann, suspicion_victor, suspicion_mc)

            if suspicion_sophie == max_susp:
                $ suspicion_sophie += 3
                'Sophie`s story starts falling apart.'

            elif suspicion_ann == max_susp:
                $ suspicion_ann += 3
                'Ann`s words don`t match the facts.'

            elif suspicion_victor == max_susp:
                $ suspicion_victor += 3
                'Victor`s story doesn`t hold up.'

            elif suspicion_mc == max_susp:
                $ suspicion_mc += 3
                'Miles is clearly hiding something.'

        'You got confused.':
            $ suspicion_mc += 3
            'Something doesn`t add up... or maybe I`m wrong.'

    $ minigames_done += 1
    jump investigation

#endregion 

#region go to living room
label location_livingroom:

    scene living_room
    with fade

    'Voices overlap.'

    play music "audio/mg_escape_music.mp3"

    'Everyone is hiding something.'

    menu:
        'You identified lies.':
            $ max_susp = max(suspicion_sophie, suspicion_ann, suspicion_victor, suspicion_mc)

            if suspicion_sophie == max_susp:
                $ suspicion_sophie += 2
                'Sophie`s story starts falling apart.'

            elif suspicion_ann == max_susp:
                $ suspicion_ann += 2
                'Ann`s words don`t match the facts.'

            elif suspicion_victor == max_susp:
                $ suspicion_victor += 2
                'Victor`s story doesn`t hold up.'

            elif suspicion_mc == max_susp:
                $ suspicion_mc += 2
                'Miles is clearly hiding something.'

        'You couldn`t tell who was lying.':
            $ suspicion_mc += 2
            'I`m not convincing anyone like this.'

    $ minigames_done += 1
    jump investigation

#endregion 

#region go to kitchen
label location_kitchen:

    scene kitchen_game
    with fade

    'Something feels off here.'

    play music "audio/mg_escape_music.mp3"

    window hide

    call screen mg_anomaly_intro

    $ spoon_found = False
    $ tea_found = False
    $ towel_found = False
    $ boots_found = False
    $ kettle_found = False

    $ kitchen_timer = 60
    $ kitchen_mistakes = 0

    $ mistake_token = 0
    $ mistake_text = ""

    $ result = renpy.call_screen("mg_anomaly")

    window show


    if result == "success":

        'The kitchen tells a different story than Sophie did.'

        'Too many details don`t match her version of events.'

        'The tea.'

        'The footprints.'

        'The towel.'

        'Someone was here longer than she claimed.'

        $ suspicion_sophie += 2

        'Sophie became more suspicious.'


    else:

        'I wasted too much time searching.'

        'Nothing feels certain anymore.'

        'And my hesitation is becoming noticeable.'

        $ suspicion_mc += 1

        'I only look more suspicious.'

    $ minigames_done += 1

    jump investigation

#endregion 

#region go to balcony - 1 mini-game
label location_balcony:

    play music "audio/mg_escape_music.mp3"
    call mg_wind from _call_mg_wind

    $ minigames_done += 1

    jump investigation

#endregion