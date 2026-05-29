default escape_current_key = ""
default escape_active = False

default escape_x = 0.5
default escape_y = 0.5

default escape_time_left = 20.0
default escape_hits = 0
default escape_target = 10

default escape_flash = 0
default escape_feedback = ""

default escape_key_time_left = 1.0

default escape_mistakes = 0
default escape_max_mistakes = 3

init python:
    import random
    import string


    def handle_escape_input(key):
        return key == escape_current_key.lower()


    def generate_escape_key():
        global escape_x
        global escape_y

        key = random.choice(string.ascii_uppercase)

        escape_x = random.uniform(0.1, 0.9)
        escape_y = random.uniform(0.1, 0.9)

        return key

screen escape_intro():
    modal True

    timer 5.0 action Return()

    frame:

        xalign 0.5
        yalign 0.5

        background "#000000cc"

        padding (50, 40)

        vbox:

            spacing 25

            text "Escape":
                size 50
                color "#fff"
                xalign 0.5

            text "Press the correct keys in time to escape the mansion before someone notices you.":
                size 28
                color "#ddd"

                text_align 0.5
                xalign 0.5

            text "The sequence will begin shortly...":
                size 24
                color "#999"

                xalign 0.5


screen escape_game():

    if escape_active:

        fixed at screen_shake:

            add Solid("#00000088")

            text escape_current_key at key_pop:
                size 120
                xalign escape_x
                yalign escape_y
                color "#ffffff"
                outlines [(4, "#000000")]

            frame:
                xpos 30
                ypos 30
                background "#00000088"
                padding (15, 10)

                vbox:
                    spacing 8

                    text "Time: [escape_time_left:.1f]":
                        size 35
                        color "#fff"

                    text "Mistakes: [escape_mistakes]/[escape_max_mistakes]":
                        size 28
                        color "#ff9999"

            if escape_flash > 0:
                text escape_feedback at hit_flash:
                    xpos 0.5
                    ypos 0.3
                    xanchor 0.5
                    size 70
                    if escape_feedback == "GOOD":
                        color "#7dff7d"
                    else:
                        color "#ff5555"
                    outlines [(3, "#000")]

        timer 0.1 repeat True action SetVariable(
            "escape_time_left",
            max(0, escape_time_left - 0.1)
        )

        if escape_flash > 0:
            timer 0.35 action SetVariable("escape_flash", 0)

        timer 0.1 repeat True action If(
            escape_key_time_left > 0,
            true=SetVariable("escape_key_time_left", max(0, escape_key_time_left - 0.1)),
            false=Return("next")
        )

        if escape_time_left <= 0:
            timer 0.01 action Return("timeout")

screen escape_input():

    for letter in "abcdefghijklmnopqrstuvwxyz":

        key "K_" + letter action Return(handle_escape_input(letter))
