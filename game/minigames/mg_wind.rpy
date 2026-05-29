default victor_emotion = 0
default wind_round = 0

screen mg_wind_intro():

    modal True

    timer 5.0 action Return()

    frame:

        xalign 0.5
        yalign 0.5

        background "#000000cc"

        padding (50, 40)

        vbox:

            spacing 25

            text "Wind of Lies":
                size 50
                color "#fff"
                xalign 0.5

            text "Talk to Victor and carefully control the direction of the conversation.\n\nHis reactions may reveal contradictions.":
                size 28
                color "#ddd"

                text_align 0.5
                xalign 0.5

            text "The conversation will begin shortly...":
                size 24
                color "#999"

                xalign 0.5

screen mg_wind_ui():

    frame:

        xpos 30
        ypos 30

        background "#00000088"

        padding (20, 15)

        vbox:

            spacing 10

            text "Victor's Emotional State":
                size 28
                color "#fff"

            bar:
                value AnimatedValue(value=victor_emotion, range=5, delay=0.2)

                xmaximum 400
                ymaximum 25

label mg_wind:

    scene balcony
    with fade

    show victor normal

    show screen mg_wind_ui

    $ victor_emotion = 0
    $ wind_round = 0

    call screen mg_wind_intro


    while victor_emotion < 5 and wind_round < 4:

        $ wind_round += 1

        if wind_round == 1:

            victor 'I already told everyone what I saw.'

            menu:

                'Stay calm.':
                    $ victor_emotion += 1

                    player 'I know. I just want to understand the timeline.'

                    victor '...Fine.'

                'Pressure him.':
                    $ victor_emotion += 2

                    player 'Your story keeps changing.'

                    victor 'That`s not true.'

                'Avoid the topic.':
                    player 'This storm is getting worse.'

                    victor '...What?'


        elif wind_round == 2:

            victor 'Why are you focusing on me so much?'

            menu:

                'Stay calm.':
                    $ victor_emotion += 1

                    player 'Because you were nearby.'

                    victor 'That doesn`t prove anything.'

                'Pressure him.':
                    $ victor_emotion += 2

                    player 'You looked nervous from the beginning.'

                    victor 'Maybe because someone just died.'

                'Avoid the topic.':
                    player 'Did you know Daniel long?'

                    victor 'Long enough.'


        elif wind_round == 3:

            victor 'You think I`m hiding something.'

            menu:

                'Stay calm.':
                    $ victor_emotion += 1

                    player 'I think everyone is.'

                    victor '...Fair.'

                'Pressure him.':
                    $ victor_emotion += 2

                    player 'You heard the scream earlier than the others.'

                    victor 'No, I didn`t.'

                    'His answer comes too quickly.'

                'Avoid the topic.':
                    player 'This mansion feels strange at night.'

                    victor 'You`re changing the subject.'


        elif wind_round == 4:

            victor 'This conversation is pointless.'

            menu:

                'Stay calm.':
                    $ victor_emotion += 1

                    player 'Then prove me wrong.'

                    victor '...'

                'Pressure him.':
                    $ victor_emotion += 2

                    player 'You`re scared because you slipped up.'

                    victor disgust 'I didn`t kill him!'

                    '...'

                    'Silence.'

                'Avoid the topic.':
                    player 'Maybe we should stop for now.'

                    victor 'Maybe.'

    if victor_emotion >= 5:

        'Victor`s composure finally cracks.'

        'His reactions stopped matching his words.'

        'Too many contradictions.'

        'Too much emotion.'

        'He`s hiding something.'

        $ suspicion_victor += 2

        'Victor became more suspicious.'

    else:

        'I couldn`t push him far enough.'

        'Victor stayed careful.'

        'And now I look more suspicious for pressing too hard.'

        $ suspicion_mc += 1

        'Your suspicion increased.'

    hide screen mg_wind_ui

    return