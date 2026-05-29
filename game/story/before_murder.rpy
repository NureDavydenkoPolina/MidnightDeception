#region going through rooms
label lookaround:
    scene living_room
    with fade

    'I slip away while the others head toward the dining room.'

    'The living room is enormous - high ceilings, antique furniture, paintings that seem to follow you with their eyes.'

    scene daniel_office_door
    with fade

    'A cabinet catches my attention.'

    'It is locked.'

    scene balcony_door
    with fade

    play music rain_thunder
    
    'The balcony doors are slightly open.'

    'Two men are standing there.'

    'One looks nervous, constantly checking his phone.'

    'The other seems irritated - jaw tight, arms crossed.'

    menu:
        'Eavesdrop.':
            jump eavesdrop
        
        'Join the conversation.':
            jump conversation

        'Leave quietly.':
            jump dinner

#endregion 

#region eavesdrop miles and victor
label eavesdrop:
    scene balcony with fade

    'I stop just before stepping fully onto the balcony.'

    'The rain muffles their voices, but not enough.'

    show miles sil at right2
    with dissolve 

    voice1 'So he really invited all of us?'

    show victor sil at left2
    with dissolve 

    voice2 'Looks like it.'

    voice1 'That doesn`t make sense.'

    voice2 'Nothing about tonight makes sense.'

    'A pause.'

    play sound "audio/lighter_click.mp3"

    'I hear a lighter click.'

    voice1 'You think he`s going to choose?'

    voice2 'That`s what everyone assumes.'

    voice1 'I didn`t come here to lose.'

    voice2 'You`re talking like this is a competition.'

    voice1 'Isn`t it?'

    'Silence.'

    voice2 'Just... don`t do anything stupid.'

    voice1 'Depends on what he announces.'

    'The balcony door creaks slightly under my hand.'

    voice2 'Did you hear that?'

    'I quickly step back.'

    jump dinner

#endregion 

#region join conversation between miles and victor
label conversation:
    scene balcony

    'I step onto the balcony.'

    show miles angry at right2
    show victor normal at left2

    with dissolve 
    
    '''
    Both men look at me.

    Victor and Miles are standing there.

    Daniel mentioned them earlier after I arrived at the mansion.

    Miles had known Daniel for years. 

    Their relationship was complicated, but despite frequent disagreements, they stayed close.

    Victor worked with Daniel for a long time.

    Daniel often supported him in his career, and Victor clearly respected him for that.
    '''

    player 'Am I interrupting something?'

    victor happy 'Not at all.'

    miles disgust 'Just discussing the weather.'

    victor 'Right. Stormy night for a reunion.'

    miles 'Or a decision.'

    player 'Decision?'

    'The man on the right studies me carefully.'

    miles angry 'You don`t think Daniel brought us all here just for dinner, do you?'


    'Before I can answer-'

    'The balcony door opens.'

    show miles disgust at right3
    show victor normal at left3
    show daniel normal

    with move

    daniel 'There you are. Hiding from the others already?'

    'He smiles - warm, confident, but his eyes quickly scan our faces...'

    'Like he`s measuring something.'

    daniel 'Come inside. We shouldnt keep everyone waiting.'

    jump dinner

#endregion 

#region dinner with everyone
label dinner:
    stop music fadeout 1
    play music main_theme
    
    scene dining_room
    with fade
    show daniel normal

    'Daniel looks... calm. Too calm.'

    'After dinner, he stands up, raising his glass.'

    daniel 'As you all know, I don`t have a son or daughter to leave my fortune to.'

    daniel 'Of course, I could choose one of you.'

    daniel 'But then I would have invited only that person.'

    daniel quest 'I have a better idea.'

    daniel 'After my death, most of my wealth will be donated to charity.'

    daniel 'Each of you will receive a generous amount.'

    daniel '...but it must be spent only on charity.'
    
    daniel normal '...perhaps you`ll become better people.'

    'Silence.'

    show sophie normal at left3

    'Even Sophie looks stunned, though she quickly hides it.'

    sophie happy 'That`s... such a wonderful idea.'

    show miles angry at right3

    show sophie angry

    miles disgust 'Are you serious? If you want to donate, just write it in your will.'

    daniel 'I believe doing good changes you spiritually. But no one is forced. If you refuse, I understand.'

    show ann normal at right4

    ann 'I`m fine with donating. But I want to choose the foundation.'

    sophie 'Guys, please... it`s not your money-'

    show victor normal at left4

    victor 'I agree with Sophie. If it`s Daniel`s will, we should respect it.'

    'Daniel turns to me.'

    'His eyes linger a little longer than they should.'

    daniel 'What about you, [player]?'
    
    menu:
        'Agree with Sophie and Victor.':

            player 'I think Victor is right. If it`s Daniel`s will, we should respect it. It`s his decision.'

            show sophie happy

            show victor happy

            show ann disgust

            show miles angry

            sophie 'That`s very mature of you.'

            victor 'At least someone here understands loyalty.'

            miles 'Loyalty? That`s a strong word when money is involved.'

            ann 'Easy for you to say.'

            daniel 'I`m glad to hear that, [player]. I knew I could count on you.'

            'That sentence feels heavier than it should.'

            sophie normal 'Maybe we should open some wine?'

            'Sophie quickly changes the subject. The tension lowers - slightly.'

        'Agree with Ann and Miles.':

            player 'I think Ann has a point. If we`re the ones donating, we should decide where the money goes.'

            show sophie angry

            show victor disgust

            show ann normal

            show miles disgust

            sophie 'But that wasn`t the idea...'

            victor 'It sounds like you`re already dividing something that isn`t yours.'

            miles 'Finally. Someone honest.'

            ann 'At least [player] isn`t pretending this is some moral test.'

            daniel 'Interesting. I didn`t expect that answer from you.'

            victor 'People show their true colors when they see an opportunity.'

            miles 'Or when they`re tired of being manipulated.'
            
            daniel 'Enough. This isn`t a battlefield. We`re guests here. Let`s not ruin the evening.'

    jump murder_time

#endregion 