default spoon_found = False
default tea_found = False
default towel_found = False
default boots_found = False
default kettle_found = False

default kitchen_timer = 60
default kitchen_mistakes = 0

default mistake_token = 0
default mistake_text = ""

screen mg_anomaly_intro():

    modal True

    timer 5.0 action Return()

    frame:

        xalign 0.5
        yalign 0.5

        background "#000000cc"

        padding (50, 40)

        vbox:

            spacing 25

            text "Crime Scene Anomalies":
                size 50
                color "#fff"
                xalign 0.5

            text "Inspect the kitchen and identify suspicious anomalies connected to the events of tonight.":
                size 28
                color "#ddd"

                text_align 0.5
                xalign 0.5

            text "The investigation will begin shortly...":
                size 24
                color "#999"

                xalign 0.5
                
screen mg_anomaly():

    modal True

    if kitchen_timer > 0:
        timer 1.0 repeat True action SetVariable(
            "kitchen_timer",
            max(0, kitchen_timer - 1)
        )

    if kitchen_timer <= 0:
        timer 0.1 action Return("fail")

    if kitchen_mistakes >= 5:
        timer 0.1 action Return("fail")

    if spoon_found and tea_found and towel_found and boots_found and kettle_found:
        timer 0.1 action Return("success")

    button:
        background None
        xpos 0
        ypos 0
        xsize 1920
        ysize 1080

        action [
            SetVariable("kitchen_mistakes", kitchen_mistakes + 1),
            SetVariable("mistake_text", "+1 mistake"),
            SetVariable("mistake_token", mistake_token + 1)
        ]

    if mistake_token > 0:
        text mistake_text at mistake_pop:
            xpos 0.5
            ypos 0.35
            xanchor 0.5
            size 50
            color "#ff5555"
            outlines [(2, "#000")]

    if mistake_token > 0:
        timer 0.6 action SetVariable("mistake_token", 0)

    imagebutton:
        if spoon_found:
            idle "images/mg_anomaly/spoon-hover.png"
        else:
            idle "images/mg_anomaly/spoon.png"
            action SetVariable("spoon_found", True)
        focus_mask True

    imagebutton:
        if tea_found:
            idle "images/mg_anomaly/tea-hover.png"
        else:
            idle "images/mg_anomaly/tea.png"
            action SetVariable("tea_found", True)
        focus_mask True

    imagebutton:
        if towel_found:
            idle "images/mg_anomaly/towel-hover.png"
        else:
            idle "images/mg_anomaly/towel.png"
            action SetVariable("towel_found", True)
        focus_mask True

    imagebutton:
        if boots_found:
            idle "images/mg_anomaly/boots-hover.png"
        else:
            idle "images/mg_anomaly/boots.png"
            action SetVariable("boots_found", True)
        focus_mask True

    imagebutton:
        if kettle_found:
            idle "images/mg_anomaly/kettle-hover.png"
        else:
            idle "images/mg_anomaly/kettle.png"
            action SetVariable("kettle_found", True)
        focus_mask True

    frame:
        xpos 30
        ypos 30
        background "#00000088"
        padding (15, 10)

        vbox:
            spacing 8

            text "Time: [kitchen_timer]":
                size 30
                color "#fff"

            text "Mistakes: [kitchen_mistakes]/5":
                size 26
                color "#ff9999"