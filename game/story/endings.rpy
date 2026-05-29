#region after 2 mini-games
label final_decision:

    stop music fadeout 1
    play music main_theme

    scene daniel_office
    with fade

    'Silence fills the mansion.'

    'Everyone is waiting for an answer.'

    'For someone to blame.'

    if suspicion_mc >= 5:
        jump ending_mc_secret

    if suspicion_sophie >= 4:
        jump ending_sophie

    if suspicion_ann >= 4:
        jump ending_ann

    if suspicion_victor >= 4:
        jump ending_victor

    jump ending_mc_choice

#endregion 

#region ending2
label ending_ann:

    scene daniel_office
    with fade

    show ann disgust

    player 'Ann.'

    player 'You were hiding something from the start.'

    ann angry '...'

    'The room falls silent.'

    'She slowly looks away.'

    ann 'You think you understand what happened here?'

    player 'Enough to know you lied.'

    'The perfume.'

    'The amulet.'

    'The traces she tried to leave behind.'

    'One by one, the pieces connect.'

    'And eventually... Ann stops arguing.'

    'The police take her away before sunrise.'

    'But even then...'

    play music ending

    nar "Ann never fully admitted guilt."

    nar "Even during interrogation, she continued speaking in riddles."

    nar "Some investigators believed she manipulated the entire night from the shadows."

    nar "No one ever discovered how much of her story was true."

    $ persistent.ending2 = True

    window hide

    scene black
    with fade

    pause 3.0

    return
#endregion 

#region ending3
label ending_sophie:

    scene kitchen
    with fade

    show sophie normal

    player 'Sophie...'

    player 'Too many things lead back to you.'

    sophie scared 'No...'

    sophie 'I didn`t want this to happen.'

    'Her voice trembles.'

    'But she never truly denies it.'

    'The kitchen.'

    'The contradictions.'

    'The fear in her eyes.'

    'It all fits together too well.'

    'When the police arrive, Sophie quietly gives up.'

    'No resistance.'

    'No final excuses.'

    'Just silence.'

    '...'

    'Maybe the truth was there from the beginning.'

    play music ending

    nar "Sophie confessed shortly after the investigation ended."

    nar "According to the police report, the argument with Daniel escalated unexpectedly."

    nar "The mansion was eventually abandoned."

    nar "Years later, locals still avoided the estate during rainy nights."

    $ persistent.ending3 = True

    window hide

    scene black
    with fade

    pause 3.0

    return
#endregion 

#region ending4
label ending_victor:

    scene balcony
    with fade

    show victor scared

    player 'Victor.'

    player 'You slipped too many times.'

    victor '...'

    'His composure finally breaks.'

    victor disgust 'You have no proof.'

    player 'Maybe.'

    player 'But your reactions said enough.'

    'The pressure.'

    'The contradictions.'

    'The panic in his voice.'

    'By the time the police question him, Victor can barely stay calm.'

    'And eventually...'

    'He confesses.'

    'Or maybe he simply gives up resisting.'

    play music ending

    nar "Victor broke down during questioning."

    nar "The contradictions in his testimony eventually became impossible to ignore."

    nar "The case was officially closed within a week."

    nar "But rumors about Daniel`s inheritance continued spreading long after Victor disappeared from public view."

    $ persistent.ending4 = True

    window hide

    scene black
    with fade

    pause 3.0

    return
#endregion 

#region ending5
label ending_mc_secret:

    scene house
    with fade

    'The investigation ends without answers.'

    'No one is arrested.'

    'No one truly understands what happened that night.'

    'But maybe...'

    'That was always the point.'

    '...'

    'I stand outside the mansion.'

    'The rain hasn`t stopped.'

    'Funny.'

    'Everyone spent the entire night looking for a monster.'

    'A liar.'

    'A killer.'

    'Without realizing they were standing right beside one.'

    '...'

    player 'They`ll never know.'

    'And somehow...'

    'That feels worse than prison.'

    play music ending

    nar "The case officially remained unsolved."

    nar "No arrests were ever made."

    nar "The guests slowly returned to their ordinary lives."

    nar "And I carried the truth alone."

    nar "A truth no one else would ever know."

    $ persistent.ending7 = True

    window hide

    scene black
    with fade

    pause 3.0

    return
#endregion 

#region ending6 and 7
label ending_mc_choice:

    scene daniel_office
    with fade

    'The room feels suffocating.'

    'Their eyes slowly turn toward me.'

    'Suspicion is shifting.'

    'And if I stay silent...'

    'I already know what happens next.'

    menu:

        'Blame Miles.':

            jump ending_miles


        'Say nothing.':

            jump ending_mc_arrest

label ending_miles:

    scene living_room
    with fade

    show miles angry

    player 'It was Miles.'

    'The words leave my mouth before I can stop them.'

    'Or maybe...'

    'I wanted to say them.'

    miles scared 'What?!'

    miles 'Are you insane?!'

    'But doubt spreads quickly.'

    'Too quickly.'

    'Nobody trusts anyone anymore.'

    'And in the middle of fear...'

    'People believe the easiest answer.'

    'Miles keeps denying everything.'

    'Until the police take him away.'

    '...'

    'I watch silently.'

    'Knowing the truth.'

    'And choosing to bury it.'

    play music ending

    nar "Miles insisted he was innocent until the very end."

    nar "But fear and paranoia had already poisoned everyone`s judgment."

    nar "The police accepted the story presented to them."

    nar "And the real truth remained buried inside the mansion walls."

    $ persistent.ending5 = True

    window hide

    scene black
    with fade

    pause 3.0

    return

label ending_mc_arrest:

    scene daniel_office
    with fade

    'I stay silent.'

    'Too silent.'

    'The contradictions.'

    'My behavior.'

    'The way I kept pushing everyone else.'

    'Piece by piece...'

    'Suspicion circles back to me.'

    player '...'

    'No matter what I say now, it`s already too late.'

    'When the police arrive, nobody tries to defend me.'

    'Not even Sophie.'

    'The mansion doors close behind me.'

    'And somewhere in the distance...'

    'Thunder echoes through the night.'

    play music ending

    nar "The evidence against me was incomplete."

    nar "But suspicion was enough."

    nar "Nobody tried to stop the arrest."

    nar "In the end, the mansion claimed one final victim."

    $ persistent.ending6 = True

    window hide

    scene black
    with fade

    pause 3.0

    return
#endregion 