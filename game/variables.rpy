default suspicion_mc = 0
default suspicion_sophie = 0
default suspicion_ann = 0
default suspicion_victor = 0

default minigames_done = 0
default visited_rooms = []
default office_actions_done = []

default can_skip = True

init python: 
    g = Gallery()

    g.locked_button = "images/bg/gallery/locked.png"

    g.button("ending1")
    g.condition("persistent.ending1")
    g.image("images/bg/police.png")

    g.button("ending2")
    g.condition("persistent.ending2")
    g.image("images/bg/daniel_office.png")

    g.button("ending3")
    g.condition("persistent.ending3")
    g.image("images/bg/kitchen.png")

    g.button("ending4")
    g.condition("persistent.ending4")
    g.image("images/bg/balcony.png")

    g.button("ending5")
    g.condition("persistent.ending5")
    g.image("images/bg/living_room.png")

    g.button("ending6")
    g.condition("persistent.ending6")
    g.image("images/bg/guest_room.png")

    g.button("ending7")
    g.condition("persistent.ending7")
    g.image("images/bg/house.png")