#region daniel is murdered, first branch
label murder_time:

    $ can_skip = False
    $ _skipping = False
    scene corridor
    with fade

    'Dinner ends, but the tension doesn`t.'

    'People stand up one by one, exchanging forced smiles, avoiding eye contact.'

    'No one says it out loud... but everyone feels it.'

    'Something is wrong.'

    scene guest_room
    with fade

    '''
    I step into the guest room Daniel prepared for me.

    It`s nice, carefully arranged - almost too perfect.

    Like a hotel room.

    Not like a home.

    I close the door behind me.

    Silence.

    For the first time tonight... I`m alone.

    ...

    Daniel.

    He hasn`t changed.

    Still controlling everything. Even now.

    Even this dinner felt less like an invitation... and more like a test.

    ...What was he planning?

    I sit on the edge of the bed.

    Something about tonight doesn`t make sense.

    The guests. The condition. The way he looked at everyone...

    Like he already knew how this would end.

    ...
    '''

    '''
    I should probably rest.

    Tomorrow, I can figure this out with a clear head.

    ...
    '''

    stop music fadeout 1

    play sound "audio/loud.mp3"

    scene guest_room 
    with vpunch

    'A sudden sound cuts through the silence.'

    'A scream.'

    'Sharp. Panicked.'

    'Sophie.'

    'My body freezes for a second.'

    'Then—'

    scene corridor
    with fade

    'The silence of the mansion shatters.'

    'Somewhere, doors open.'

    'Footsteps echo through the hallway.'

    'Something happened.'

    'Something bad.'

    'I step into the corridor... and stop.'

    'What should I do?'

    menu:
        'Run to Daniel`s office immediately.':
            jump go_to_office_fast

        'Wait for someone else to go first.':
            $ suspicion_mc += 1
            jump go_to_office_late

        'Try to leave the mansion.':
            jump try_escape

#endregion 

#region go to office fast
label go_to_office_fast:

    $ can_skip = True
    $ _skipping = True

    scene corridor
    with fade

    'I don`t hesitate.'

    'My feet move before I can even think.'

    'The corridor feels longer than before.'

    'Voices. Movement. Panic.'

    'The door is already open.'

    'People are gathering inside.'

    'And then I see it.'

    scene daniel_office_body
    with fade

    show sophie scared at left3

    'Sophie stands near the desk, pale, trembling.'

    'On the floor—'

    'Daniel.'

    'Not moving.'

    'Not breathing.'

    'Something cold settles in my chest.'

    'This isn`t a misunderstanding.'

    'This is real.'

    'Daniel is dead.'

    jump first_group_scene

#endregion 

#region go to office late
label go_to_office_late:

    $ can_skip = True
    $ _skipping = True

    scene corridor
    with fade

    'I hesitate.'

    'Just for a second.'

    '...or maybe longer.'

    'Footsteps rush past me.'

    'Someone else gets there first.'

    'Only then do I move.'

    scene daniel_office_body
    with fade

    'When I enter, several people are already inside.'

    'They all turn to look at me.'

    'That look lingers a little too long.'

    '...Noted.'

    show sophie scared at left3

    show ann shocked at right3

    with fade

    'Sophie is shaking.'

    'Her voice barely works.'

    sophie 'I... I just came in and- '

    sophie 'and he was-'

    'I don`t hear the rest.'

    'Because my eyes lock onto the floor.'

    'Daniel.'

    'Dead.'

    'A strange thought crosses my mind—'

    'If I came earlier... would anything be different?'

    jump first_group_scene

#endregion 

#region go to mini-game "Escape"
label try_escape:
    
    scene hall
    with fade

    $ renpy.notify('If I don`t escape they will suspect me...')

    $ can_skip = False
    $ _skipping = False

    'The scream echoes in my head.'

    'Something inside me twists.'

    'No.'

    'This is wrong.'

    'I shouldn`t be here.'

    'Whatever happened... it has nothing to do with me.'

    'I need to leave.'

    'Now.'

    'I move quickly through the hall, trying to stay quiet.'

    'The front door is right there.'

    'Almost within reach.'

    'If I leave now...'

    'No questions. No involvement.'
    
    'Just walk away.'

    '...'

    'But my hand freezes on the handle.'

    'Why does this feel like a mistake?'

    jump escape_minigame

#endregion 

#region mini-game "Escape"
label escape_minigame:

    play music "audio/mg_escape_music.mp3"

    $ escape_active = True
    $ escape_hits = 0
    $ escape_time_left = 20.0
    $ escape_target = 10

    $ escape_flash = 0
    $ escape_feedback = ""
    $ escape_mistakes = 0

    call screen escape_intro

    show screen escape_game
    show screen escape_input

    while True:

        $ escape_current_key = generate_escape_key()
        $ escape_key_time_left = 1.0
        $ result = renpy.call_screen("escape_game")

        if result == True:

            play sound "audio/hit.wav"

            $ escape_hits += 1
            $ escape_feedback = "GOOD"
            $ escape_flash += 1

            if escape_hits >= escape_target:

                $ escape_active = False
                hide screen escape_game
                hide screen escape_input
                jump escape_win

        elif result == False:

            play sound "audio/error.wav"

            $ escape_feedback = "MISS"
            $ escape_flash += 1

            $ escape_mistakes += 1

            if escape_mistakes >= escape_max_mistakes:

                $ escape_active = False

                hide screen escape_game
                hide screen escape_input

                jump escape_lose

        elif result == "next":
            pass

        elif result == "timeout":

            $ escape_active = False
            hide screen escape_game
            hide screen escape_input

            if escape_hits >= escape_target:
                jump escape_win
            else:
                jump escape_lose

#endregion 

#region after mini-game "Escape" - win
label escape_win:
    stop music fadeout 1

    play music main_theme

    'You managed to escape.'

    play sound "audio/door.mp3"

    scene house with fade

    'The rain hits my face the moment I leave the mansion.'

    'I don`t stop running.'

    'Not when the front doors disappear behind me.'

    'Not when the lights vanish into the storm.'

    'I just run.'

    '...'

    'And I never look back.'

    scene police with fade

    play music ending

    nar "The police investigation continued without me."

    nar "Nobody ever fully agreed on what happened inside the mansion that night."

    nar "Some believed the killer was among the guests."

    nar "Others claimed the truth disappeared along with Daniel`s fortune."

    nar "I never returned to the estate."

    nar "And sometimes..."

    nar "I still wonder what really happened after I escaped."

    $ persistent.ending1 = True

    window hide

    scene black
    with fade

    pause 3.0

    return

#endregion 

#region after mini-game "Escape" - lose
label escape_lose:
    
    $ suspicion_mc += 2

    'I press the handle-'
    
    stop music fadeout 1

    play music main_theme

    'Locked.'

    'No-'

    'I try again. Harder.'

    'Nothing.'

    'My hands slip slightly.'

    'Why isn`t it opening?!'

    'The sequence - I messed it up.'

    'Damn it.'

    'Footsteps.'

    'Voices.'

    'They`re getting closer.'

    'Too late.'

    scene hall
    with fade

    show victor disgust at left2
    show ann disgust at right2

    'Someone stops.'

    'They see me.'

    victor '...What are you doing here?'

    'I freeze.'

    'Think.'

    'Say something.'

    menu:
        'I heard the scream and got lost.':
            player 'I- I heard the scream and I was trying to find where it came from.'

            ann 'The exit is the opposite direction.'

            '...Right.'

            'That doesn`t sound convincing.'

        'I just needed some air.':
            player 'I just needed some air. That`s all.'

            victor 'At a time like this?'

            'His voice tightens.'

        'Stay silent.':
            'I say nothing.'

            'That might have been worse.'

            ann '...That`s not suspicious at all.'

    'More footsteps approach.'

    'The others are heading somewhere deeper into the mansion.'

    'The office.'

    'That`s where the scream came from.'

    'No way out now.'

    'I have to go back.'

    jump go_to_office_late

#endregion 

#region scene after murder
label first_group_scene:

    $ can_skip = True
    $ _skipping = True

    scene daniel_office_body
    with fade

    'The room feels smaller than before.'

    'Too many people.'

    'Too much silence.'

    'And one thing no one wants to say out loud.'

    'This wasn`t an accident.'

    show sophie scared at left3
    show ann shocked at right3
    show victor scared at left4
    show miles scared at right4

    sophie 'I didn`t- I just came in and he was already—'

    'Her voice breaks.'

    sophie 'I didn`t touch anything! I swear!'

    miles 'Then why were you the one who found him?'

    sophie 'I heard something! I thought- I thought he needed help!'

    ann disgust 'Or you knew exactly where to go.'

    victor disgust 'That`s enough.'

    'Victor`s voice is quiet, but tense.'

    victor 'Accusing each other won`t help.'

    miles angry 'It might.'

    'Silence.'

    'They all understand the same thing now.'

    'One of us did this.'

    menu:
        'Take control of the situation.':
            jump interrogate_group

        'Try to calm everyone down.':
            jump calm_group

#endregion 

#region interrogate people to know extra info
label interrogate_group:

    $ can_skip = False
    $ _skipping = False

    'I take a step forward.'

    'No one else is going to do this.'

    player 'We need to stop panicking and figure out what happened.'

    'They all look at me.'

    'Good.'

    player 'Everyone. Say where you were before the scream.'

    'A pause.'

    'No one wants to go first.'

    player 'Now.'

    show sophie scared

    sophie 'I was in the kitchen...'

    'Her voice shakes.'

    sophie 'I was making tea. I needed to calm down after dinner.'

    player 'And?'

    sophie sad 'I heard a sound. Something fell. Then I went to check the office... and—'

    'She looks at Daniel`s body and turns away.'

    hide sophie

    show ann normal

    ann 'I was here earlier.'

    'Everyone looks at her.'

    ann disgust 'Not at the moment of the scream.'

    ann 'Before that.'

    ann normal 'I wanted to speak with Daniel privately.'

    player 'About what?'

    ann angry'That`s none of your business.'

    'Tension spikes again.'

    hide ann

    show victor scared

    victor 'I was on the balcony.'

    victor 'I just needed air.'

    victor 'After what he said during dinner...'

    'He hesitates.'

    victor normal 'I did see something, though.'

    player 'What?'

    victor 'A shadow. In the hallway.'

    victor 'Someone moved toward the office.'

    'The room goes still.'

    hide victor

    show miles angry

    player 'And you?'

    miles 'I was in the lounge.'

    miles disgust 'Alone.'

    player 'That`s it?'

    miles angry 'That`s all you need.'

    player 'Or all you`re willing to say?'

    miles disgust 'Careful.'

    'His tone drops.'

    miles 'You`re asking a lot of questions for someone who just got here.'

    hide miles

    '...Not wrong.'

    'All eyes shift to me for a second.'

    $ suspicion_mc += 1

    'Noted.'

    'Still- now I know where everyone claims they were.'

    $ can_skip = True
    $ _skipping = True

    jump choose_suspect

#endregion 

#region calm group - no extra info for player
label calm_group:

    'I raise my hands slightly.'

    player 'Hey. Stop.'

    player 'This isn`t helping.'

    'They hesitate.'

    'Good.'

    player 'We`re all in shock.'

    player 'Accusing each other right now won`t change anything.'

    show sophie scared

    sophie 'I... I didn`t do anything...'

    player 'I know.'

    'She looks at me like she actually believes that.'

    hide sophie

    show victor normal

    victor 'We should just... stay calm.'

    victor 'And think.'

    hide victor

    show ann normal

    ann 'People rarely think clearly when they`re scared.'

    ann disgust 'They reveal more than they intend.'

    'That didn`t sound comforting.'

    hide ann

    show miles disgust

    miles 'So what? We just sit here and pretend nothing happened?'

    player 'No.'

    player 'But we don`t turn on each other either.'

    'Silence.'

    'Heavy. Uncertain.'

    'No one offers details.'

    'No one says where they were.'

    'Everyone is holding something back.'

    'Including me... maybe.'

    '...'

    'This isn`t going anywhere.'

    jump choose_suspect

#endregion 

#region choose
label choose_suspect:

    scene daniel_office_body
    with fade

    'Everyone has a motive.'

    'Everyone is hiding something.'

    'But one thought keeps returning to me.'

    'Who do I actually suspect?'

    menu:

        'Ann.':
            $ suspicion_ann += 2

            'Ann knows more than she admits.'

            'Too many clues lead back to her.'


        'Sophie.':
            $ suspicion_sophie += 2

            'Sophie tries too hard to appear innocent.'

            'And the kitchen story still bothers me.'


        'Victor.':
            $ suspicion_victor += 2

            'Victor lost control too easily.'

            'His reactions felt genuine... maybe too genuine.'


        'Miles.':
            $ suspicion_mc += 2

            'Something about Miles feels suspicious.'

            '...'

            'But deep down, even I`m not fully convinced.'


        'I don`t know anymore.':
            $ suspicion_mc += 1

            'Every theory feels incomplete.'

            'And my hesitation only makes me look worse.'

    jump investigation
#endregion