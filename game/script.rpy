#region arriving in mansion
label start:
    scene street
    with fade
    $ letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ- '
    $ player = renpy.input('What is your name?', length = 12, allow = letters).strip()
    if player == '':
        $ player = 'Lina'

    'It was about to rain when I arrived at the mansion.'

    scene house 
    with fade

    '''
    The house stood tall in the darkness - beautiful, elegant... and somehow unsettling. The warm lights in the windows didn`t make it feel any less intimidating.

    Daniel.

    We`ve known each other since I was a kid and he was just a broke teenager hanging out at the computer club. We used to sit for hours in front of old monitors, dreaming about the future.

    And now...{w=1} look at him.

    I won`t lie. I`m jealous.

    He invited me to this party, said he wanted me to meet his friends.

    But everyone knows that`s not the real reason we`re here.
    '''

    scene hall
    with fade

    'I step inside.'

    'A soft voice greets me.'

    show sophie normal at center
    with fade

    unknown 'Good evening.'

    player 'Good evening... um, sorry, but you are..?'

    sophie happy 'I`m Sophie. I used to work with Daniel`s wife...'

    extend sad ' before she... you know.'

    player 'Oh... yes. Nice to meet you, Sophie. I`m [player].'

    show sophie normal at left2
    with move
    
    show ann disgust at right2
    with fade   

    'Another voice cuts in.'

    '???' 'One more person. How many does that make now?'

    sophie angry 'Ann, that`s not polite.'

    ann angry 'I don`t care. Everyone knows why we`re here.'

    ann disgust 'The more people there are, the smaller the chances.'

    sophie 'I`d rather not talk about it.'

    '''
    Ann isn`t wrong, though.

    We all came here for the same reason. You just don`t usually say it out loud.

    I was about to ask Ann what Daniel meant to her when-
    '''

    show daniel normal
    show sophie normal at left3
    show ann disgust at right3

    with move

    daniel '[player]! I`m glad you made it. I`m so happy everyone`s here. Let`s not waste time - dinner is ready.'

    menu:
        'Go to dinner.':
            jump dinner
        'I`d rather look around the house first.':
            jump lookaround

#endregion 
