# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define a = Character("Alice", color="#fdc8ff")
define ae = Character("Ace", color="#00ff00")
define spider = Character("Spider", color="#ff0000")
define o = Character("Owl", color="#0000ff")
define c = Character("Cat", color="#345125")
define p = Character("Porcupine", color="#99295b")
define h = Character("Hollow", color="#3a1a3a")
transform fit_screen:
    xysize (1920, 1080)
image forest = "images/bg_forest1.jpg"
image forest_night = "images/bg_forest2.jpg"
image split = "images/splitways.jpg"
image alice ="images/alice.png"
image ace = "images/ace_normal.png"
image porcupine = "images/porcupine_new.png"
image cat = "images/black_cat.png"
image owl = "images/owl.png"
image hand = "images/ace_hand.png"
image ace angry = "images/ace_angry.png"
image ace_confuse = "image/ace_confuse.png"
transform center_character:
    xalign 0.5
    yalign 1.0
transform small_center_character:
    zoom 0.5
    xalign 0.5
    yalign 0.75  
transform small_character:
    zoom 0.6
    xalign 12
    yalign 15
screen main_menu():

    tag menu

    # Image on the right side
    add "images/dead_forest.jpg":
        xpos 420
        ypos 0
        xsize 1500
        ysize 1080

    # White menu panel on the left
    frame:
        xpos 0
        ypos 0
        xsize 420
        ysize 1080
        background "#f7f5f5"

        vbox:
            xpos 58
            yalign 0.5
            spacing 12

            textbutton "Start" action Start()
            textbutton "Load" action ShowMenu("load")
            textbutton "Preferences" action ShowMenu("preferences")
            textbutton "About" action ShowMenu("about")
            textbutton "Help" action ShowMenu("help")
            textbutton "Quit" action Quit(confirm=True)

    # Title on the right
    text "Entanglement Forest":
        xpos 995
        ypos 830
        color "#a00000"
        size 68

    text "1.0":
        xpos 1650
        ypos 910
        color "#a00000"
        size 28

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg_forest.png" or "bg_forest.jpg") to the
    # images directory to show it.

    scene forest at fit_screen
    with fade

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "alice_sad.png" to the images
    # directory.


    show alice at small_character
  
    # These display lines of dialogue.

    a "We're lost."

    hide alice
    show ace at small_character
   

    ae "We are not lost. We are just exploring."

    hide ace
    show alice at small_character

    a "Exploring? We have been walking in circles for hours!"

    hide alice
    show ace at small_character   

    ae "Hours? It has only been a few minutes."
    
    hide ace
    show alice at small_character

    a "Well! I want to go home!"

    hide alice
    show ace at small_character

    ae "Don't worry. Your big brother will handle this."

    hide ace
    show alice at small_character

    a "You are only five minutes older than me! Besides I'm more mature than you!"

    hide alice
    show ace at small_character

    ae "Mature? You are the one who is scared of the dark!"

    hide ace
    show alice at small_character

    a "And you are the one who is scared of spiders!"

    hide alice
    show ace at small_character

    ae "Whatever! It's this way."

    ae "Hurry up! We have to get out of here before it gets dark!"

    hide ace
    show alice at small_character

    a "I don't like the sound of that."

    hide alice
    show ace at small_character

    ae "Then hurry it up! And stop complaining!"

    play sound "leaves_rustling.mp3"

    show alice at small_character

    a "AH! I heard something!"

    hide alice
    show ace at small_character

    ae "What? Where?"
    hide ace
    show alice at small_character

    a "I don't know! It was just a rustle noise!"

    hide alice
    show ace at small_character

    ae "It's probably just a squirrel or something."
    hide ace
    show alice at small_character

    a "Ace I'm scared..."
    hide alice
    show ace at small_character

    ae "It is just a squirrel, Alice." 

    scene forest_night at fit_screen
    with fade
    hide ace
    show alice at small_character

    a "It's getting dark... how long have we been walking?"
    hide alice
    show ace at small_character

    ae "I don't know. I lost track of time."
    hide ace
    show alice at small_character

    a "You have the pocket watch! You should know!"
    hide alice
    show ace at small_character

    ae "I don't know how to read it! I just carry it around!"
    hide ace
    show alice at small_character

    a "Well, we have to find a place to stay for the night."

    play sound "leaves_rustling.mp3"
    hide ace
    show alice at small_character

    a "Ah! I heard that again!"
    hide alice
    show ace at small_character

    ae "We are in a forest! There are a lot of noises here! You have to get used to it!"
    hide ace
    show alice at small_character

    a "I don't want to get used to it! I want to go home!"
    hide alice
    show ace at small_character

    ae "We are almost there!"

    play sound "leaves_rustling.mp3"
    hide alice
    show ace at small_character

    ae "What was that?!"
    hide ace
    show alice at small_character

    a "Told you so!"
    hide alice
    show ace at small_character

    ae "We have to keep moving! We can't stop now!"

    scene split at fit_screen
    with fade

    a "There's two paths! Which one should we take?"

    menu:
        "Take the left path":
            ae "Take the left!"
            jump left_path
    
        "Take the right path":
            ae "Take the right!"
            jump right_path

        "I don't know":
            ae "I DON'T KNOW!"
            jump stay_path
        

label left_path:

    scene forest_night at fit_screen
    show ace at small_character
    ae "The left path is dark."

    hide ace
    show alice at small_character
    a "Aww! Look a porcupine!"    
    show porcupine at small_center_character

    hide porcupine
    hide alice
    show ace at small_character
    ae "Hey! Don't go near."

    hide ace
    show Alice at small_character
    a "Relax~ it's harmless"

    show porcupine at small_center_character
    show Alice at small_character
    "Alice reach for the porcupine but gets pricked."
    
    hide porcupine
    show Alice at small_character
    a "OWWW!"

    hide porcupine
    hide alice
    show ace at small_character
    ae "Told you not to go near it. Here, let me see."
    a "It hurts! I wanna leave!"

    
    


    return


label right_path:

    scene forest at fit_screen
    hide alice
    show ace at small_character
    ae "The right path looks safer."

    hide ace
    show alice at small_character
    a "I don't know. I think we should have taken the left path."

    hide alice
    show ace at small_character
    ae "We are already on the right path. Besides right is the right way to go!"

    return

label stay_path:
    scene forest_night at fit_screen
    with fade
    hide ace
    show alice at small_character
    a "Ace! Behind you!"

    hide alice
    show unfamiliar creature
    show ace at small_character
    ae "What is that?!"
    scene forest_night at fit_screen
    with fade

    hide alice
    hide unfamiliar creature
    show ace at small_character
    ae "Alice? Where are you?!"
    ae "ALICE!"

    hide ace
    show alice at small_character
    a "Ace?"
    a "AAAAACE!"

    menu:
        "Find!":
            a "I have to find him!"
            jump find

        "Stay?":
            a "I'm scared... I want my mom and dad and brother!"
            jump stay

label find:
    scene forest_night at fit_screen
    play sound "owl.mp3"
    show alice at small_character
    a "Ace...? Is... Is that you?"
    play sound "owl.mp3"
    return

label stay:
    scene forest_night at fit_screen
    play sound "owl.mp3"
    show alice at small_character
    a "Ace? Where are you?"
return
    # This ends the game.