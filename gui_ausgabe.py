"""
created on Jul 26th, 2025

made by FillyRoid
"""

import stddraw as std
from color import Color


#Func, create button
def get_button(pixel_width, pixel_height, x, y, width, height, text):
    border_radius = 4

    # draw border
    border_x = x - pixel_width * border_radius
    border_width = (pixel_width * border_radius * 2) + width

    # for pixel disbalance (by y_axis)
    if border_radius % 2 != 0:
        border_y = y - pixel_height * border_radius - pixel_height
        border_height = (pixel_height * border_radius * 2) + height + pixel_height
    else:
        border_y = y - pixel_height * border_radius
        border_height = (pixel_height * border_radius * 2) + height

    std.setPenColor(std.BLACK)
    std.filledRectangle(border_x, border_y, border_width, border_height)

    # draw inner
    std.setPenColor(Color(155, 193, 170))
    std.filledRectangle(x, y, width, height)

    # set text
    if text:
        std.setPenColor(std.BLACK)
        std.setFontSize(30)
        std.text(x + width / 2, y + height / 2, text)


#Func, check for clicked button (or card)
def button_clicked(x, y, width, height, mouse_x, mouse_y):
    if mouse_x >= x and mouse_x <= x + width and mouse_y >= y and mouse_y <= y + height:
        return True
    else:
        return False



#---------------------------------------------------------------------------
#Game Intro

#Func: Fenster für "max score" Abfrage
def punkteanzahl(pixel_width, pixel_height):
    while True:
        std.clear(Color(135, 125, 200))

        std.setFontSize(40)
        std.text(50, 90, "Racko - The Card Game")

        std.setFontSize(30)
        std.text(50, 75, "Bis zu wie vielen Punkten wollen Sie spielen?")

        get_button(pixel_width, pixel_height, 18, 60, 30, 10, "75")
        get_button(pixel_width, pixel_height, 52, 60, 30, 10, "150")
        get_button(pixel_width, pixel_height, 18, 45, 30, 10, "300")
        get_button(pixel_width, pixel_height, 52, 45, 30, 10, "500")
        get_button(pixel_width, pixel_height, 18, 30, 30, 10, "750")
        get_button(pixel_width, pixel_height, 52, 30, 30, 10, "1000")
        get_button(pixel_width, pixel_height, 75, 5, 20, 10, "Zurück")

        #Maus Tracker
        if std.mousePressed():
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            if button_clicked(18, 60, 30, 10, mouse_x, mouse_y):
                print("Butten pressed: 75 points")
                return 75

            if button_clicked(52, 60, 30, 10, mouse_x, mouse_y):
                print("Butten pressed: 150 points")
                return 150

            if button_clicked(18, 45, 30, 10, mouse_x, mouse_y):
                print("Butten pressed: 300 points")
                return 300

            if button_clicked(52, 45, 30, 10, mouse_x, mouse_y):
                print("Butten pressed: 500 points")
                return 500

            if button_clicked(18, 30, 30, 10, mouse_x, mouse_y):
                print("Butten pressed: 750 points")
                return 750

            if button_clicked(52, 30, 30, 10, mouse_x, mouse_y):
                print("Butten pressed: 1000 points")
                return 1000

            if button_clicked(75, 5, 20, 10, mouse_x, mouse_y):
                return 0


        std.show(10)




#Func: Fenster für "Spieleranzahl" Abfrage
def spieleranzahl(pixel_width, pixel_height):
    while True:
        std.clear(Color(135, 125, 200))

        std.setFontSize(40)
        std.text(50, 90, "Racko - The Card Game")

        std.setFontSize(30)
        std.text(50, 75, "Gegen wie viele KI's wollen Sie spielen?")

        get_button(pixel_width, pixel_height, 35, 60, 30, 10, "1")
        get_button(pixel_width, pixel_height, 35, 45, 30, 10, "2")
        get_button(pixel_width, pixel_height, 35, 30, 30, 10, "3")
        get_button(pixel_width, pixel_height, 75, 5, 20, 10, "Zurück")

        # Maus Tracker
        if std.mousePressed():
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            if button_clicked(35, 60, 30, 10, mouse_x, mouse_y):
                print("Button pressed: 1 AI")
                punkte = punkteanzahl(pixel_width, pixel_height)
                if punkte > 0:
                    return punkte, 2

            if button_clicked(35, 45, 30, 10, mouse_x, mouse_y):
                print("Button pressed: 2 AI")
                punkte = punkteanzahl(pixel_width, pixel_height)
                if punkte > 0:
                    return punkte, 3

            if button_clicked(35, 30, 30, 10, mouse_x, mouse_y):
                print("Button clicked: 3 AI")
                punkte = punkteanzahl(pixel_width, pixel_height)
                if punkte > 0:
                    return punkte, 4

            if button_clicked(75, 5, 20, 10, mouse_x, mouse_y):
                return 0, 0


        std.show(10)


#Func, Fenster für die Spieleranleitung
def spielanleitung(pixel_width, pixel_height):
    std.clear(Color(135, 125, 200))

    text_list = [
    "Racko ist ein Kartenspiel für 2-4 Spieler, bei dem es darum geht, als erster die Karten in aufsteigender Zahlenfolge",
    "auf seiner Hand zu bilden.",
    "Die Spieler ziehen abwechselnd Karten und tauschen diese gegen Karten in ihrer Hand aus, um ihre Kartenfolge zu verbessern.",
    "Die Karten in der Hand haben eine feste Reihenfolge und dürfen untereinander nicht getauscht werden.",
    "",
    "Spielvorbereitung:",
    "Jeder Spieler erhält 10 Karten, die in der gegebenen Reihenfolge in Slots gelegt werden.",
    "Die restlichen Karten werden als Nachziehstapel verdeckt in die Mitte gelegt, die oberste Karte wird aufgedeckt,",
    "auf den Ablagestapel gelegt, um den Ablagestapel zu bilden.",
    "",
    "Spielablauf:",
    "Der aktive Spieler zieht entweder die oberste Karte vom Nachziehstapel oder die oberste Karte vom Ablagestapel.",
    "Entscheidet sich der Spieler für die Karte vom Ablagestapel, kann er diese nur dann gegen eine Karte in seiner Hand tauschen.",
    "Der Spieler muss die neue Karte in den entsprechenden Slot auf die Hand aufnehmen.",
    "Entscheidet sich der Spieler für die Karte vom Nachziehstapel, kann er diese gegen eine beliebige Karte in seiner Hand tauschen.",
    "Die getauschte Karte wird auf den Ablagestapel gelegt.",
    "Hat der Spieler keine passende Karte zum Tauschen, wird die gezogene Karte auf den Ablagestapel gelegt,",
    "und der nächste Spieler ist an der Reihe.",
    "",
    "Spielende:",
    "Das Spiel endet, sobald ein Spieler alle 10 Karten in seiner Hand in aufsteigender Reihenfolge hat.",
    "Dieser Spieler erhält 75 Punkte, während die anderen Spieler Punkte für die Karten in aufsteigender Reihenfolge",
    "in ihren Händen erhalten.",
    "Das Spiel wird über mehrere Runden gespielt, bis ein Spieler eine vorher festgelegte Punktzahl erreicht."]

    std.setFontSize(40)
    std.text(50, 90, "Racko - The Card Game")

    std.setFontSize(20)
    for i in range(len(text_list)):
        std.text(50, 83-i*pixel_width*30, text_list[i])

    get_button(pixel_width, pixel_height, 75, 5, 20, 10, "Zurück")

    #Maus Tracker
    while True:
        if std.mousePressed():
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            if button_clicked(75, 5, 20, 10, mouse_x, mouse_y):
                break


        std.show(10)


#Func, Startseite
def start_seite(pixel_width, pixel_height):
    loop_run = True

    #Maus Tracker
    while loop_run:
        std.clear(Color(135, 125, 200))

        get_button(pixel_width, pixel_height, 25, 50, 50, 10, "Spiel starten")
        get_button(pixel_width, pixel_height, 25, 35, 50, 10, "Spielanleitung")
        get_button(pixel_width, pixel_height, 25, 20, 50, 10, "Spiel beenden")


        std.setFontSize(40)
        std.text(50, 90, "Racko - The Card Game")


        if std.mousePressed():
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            #btn game starts:
            if button_clicked(25, 50, 50, 10, mouse_x, mouse_y):
                punkte, spieler = spieleranzahl(pixel_width, pixel_height)
                if punkte > 0:
                    print("Stats:")
                    print(f"Player Amount: {spieler}")
                    print(f"Max Score: {punkte}")
                    return punkte, spieler

            #btn instruction:
            if button_clicked(25, 35, 50, 10, mouse_x, mouse_y):
                spielanleitung(pixel_width, pixel_height)

            #btn exit:
            if button_clicked(25, 20, 50, 10, mouse_x, mouse_y):
                break

        std.show(10)






#-----------------------------------------------------------------------------------------------------------------------
#Card functions
def get_card_vertical(x, y, width, height, opened, text):

    if opened:
        #draw card
        std.setPenColor(Color(200, 200, 200))
        std.filledRectangle(x, y, width, height)

        #draw border
        std.setPenColor(std.BLACK)
        std.rectangle(x, y, width, height)

        std.setFontSize(15)
        std.text(x+width*0.8, y + height*0.9, str(text))
        std.text(x+width*0.2, y + height*0.1, str(text))
    else:
        # draw card
        std.setPenColor(Color(72,0,167))
        std.filledRectangle(x, y, width, height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(x, y, width, height)


def get_card_horizontal(x, y, width, height, opened, text):

    if opened:
        #draw card
        std.setPenColor(Color(200, 200, 200))
        std.filledRectangle(x, y, width, height)

        #draw border
        std.setPenColor(std.BLACK)
        std.rectangle(x, y, width, height)

        std.setFontSize(15)
        std.text(x+width*0.15, y + height*0.2, str(text))
        std.text(x+width*0.15, y + height*0.8, str(text))
        std.text(x+width*0.85, y + height*0.8, str(text))
        std.text(x+width*0.85, y + height*0.2, str(text))

    else:
        # draw card
        std.setPenColor(Color(72,0,167))
        std.filledRectangle(x, y, width, height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(x, y, width, height)




#-------------------------------------------------------

#center of the table with deck and discardpile
def get_mid_table(window_stats, deck_list, discardpile_list, opened_deck, animation_active, animation_points):
    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    deck_args = {}
    discard_args = {}

    #field area (parameters)
    field_x = total_width / 2- (total_width * 0.1)
    field_y = total_height / 2 - (total_height * 0.1)
    field_width = total_width * 0.2
    field_height = total_height * 0.2

    #place
    std.setPenColor(Color(139,131,0))
    std.filledRectangle(field_x, field_y, field_width, field_height)
    std.setPenColor(std.BLACK)
    std.rectangle(field_x, field_y, field_width, field_height)


    #stats for deck area (parameters)
    deck_x = field_x + (field_width / 7)
    deck_y = field_y + field_width * 0.1
    deck_width = field_width / 7 * 2
    deck_height = field_height * 0.8

    for i in range(len(deck_list)):
        deck_args = {"x": deck_x + (window_stats["pixel_width"] * 1 * i),
                     "y": deck_y + (window_stats["pixel_height"] * 1 * i),
                     "width": deck_width,
                     "height": deck_height}

        #place
        if opened_deck and i == len(deck_list)-1:           #check, ob oberste Karte vom Deck geöffnet wird
            if animation_active and 5 in animation_points:  #falls, animation stattfindet, wird die oberste Karte erstmal nicht gezeichnet
                pass
            else:
                get_card_vertical(deck_args["x"], deck_args["y"], deck_args["width"], deck_args["height"], True, deck_list[i])
        else:
            get_card_vertical(deck_args["x"], deck_args["y"], deck_args["width"], deck_args["height"], False, "XX")

    #stats for discard area (parameters)
    discard_x = field_x + (field_width / 7 * 4)
    discard_y = field_y + field_width * 0.1
    discard_width = field_width / 7 * 2
    discard_height = field_height * 0.8

    for i in range(len(discardpile_list)):
        discard_args = {"x": discard_x + (window_stats["pixel_width"] * 2 * i),
                        "y": discard_y + (window_stats["pixel_height"] * 2 * i),
                        "width": discard_width,
                        "height": discard_height}

        #place
        if animation_active and 6 in animation_points and i == len(discardpile_list)-1:         #check, ob Animation stattfindet + Animation mit Ablagestapel (6) stattfindet + oberste Karte nur = dann Karte nicht zeichnen
            if 5 in animation_points:                                                           #extra check, ob in Animation auch Deckstapel (5) agiert --> falls ja, dann zeichnen, sonst nicht zeichnen
                get_card_vertical(discard_args["x"], discard_args["y"], discard_args["width"], discard_args["height"],True, discardpile_list[i])
        else:
            get_card_vertical(discard_args["x"], discard_args["y"], discard_args["width"], discard_args["height"], True,discardpile_list[i])

    return deck_args, discard_args



#Func: Information Table
def anzeigetafel(window_stats, text_list):
    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    #Werte Anzeigetafel (Parameters)
    anzeige_x = total_width * 0.2
    anzeige_y = total_height * 0.25
    anzeige_width = total_width * 0.6
    anzeige_height = total_height * 0.1

    #place
    std.setPenColor(std.BLACK)
    std.filledRectangle(anzeige_x, anzeige_y, anzeige_width, anzeige_height)

    std.setPenColor(std.WHITE)
    for i in range(len(text_list)):
        std.text(anzeige_x + anzeige_width * 0.5, anzeige_y + anzeige_height * (0.75-0.25*i), text_list[i])





#Func: players hand (Player 1)
def get_hand_player(window_stats, players_hand, player, curr_player, animation_active, animation_points, pos):
    hand_args = []

    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    #Werte Racko Behaelter
    racko_x = total_width * 0.1
    racko_y = total_height * 0.05
    racko_width = total_width * 0.8
    racko_height = total_height * 0.2

    #draw Racko Behaelter
    std.setPenColor(Color(107, 77, 47))
    std.filledRectangle(racko_x, racko_y, racko_width, racko_height)
    std.setPenColor(std.BLACK)
    std.rectangle(racko_x, racko_y, racko_width, racko_height)

    #stats for card area (start point)
    card_x = racko_x + racko_width / 31
    card_y = racko_y + racko_height * 0.1
    card_width = racko_width / 31 * 2
    card_height = racko_height  * 0.8
    space_between = racko_width / 31

    for i in range(len(players_hand)):
        #check:
        #ob Spieler 1 gerade dran ist (falls Spieler nicht aktuell, dann nimmt der Spieler nicht an Animation teil)
        #ob Animation durchgeführt wird
        #ob Karte i an der Animation teilnimmt
        #ob der Spieler gerade an der Animation teilnimmt
        if curr_player + 1 == player and animation_active and pos == i and player in animation_points:
            hand_args.append({"x": card_x + ((card_width + space_between) * i),
                              "y": card_y,
                              "width": card_width,
                              "height": card_height
                              })
        else:
            hand_args.append({"x": card_x + ((card_width + space_between) * i),
                         "y": card_y,
                         "width": card_width,
                         "height": card_height
            })

            get_card_vertical(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"], True, players_hand[i])

    return hand_args



#Func: left player
def get_hand_left(window_stats, players_hand, player, curr_player, opened_card, pos, animation_active, animation_points):
    hand_args = []

    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    #Werte Racko Behaelter
    racko_x = total_width * 0.05
    racko_y = total_height * 0.35
    racko_width = total_width * 0.05
    racko_height = total_height * 0.6

    #stats for card area (start point)
    card_x = racko_x + racko_width/2
    card_y = racko_y
    card_width = racko_width * 2
    card_height = racko_height / 13 * 2

    for i in range(len(players_hand)):
        #check:
        #ob Spieler gerade dran ist
        #ob Animation durchgeführt wird
        #ob Karte i an der Animation teilnimmt
        #ob der Spieler gerade an der Animation teilnimmt
        if curr_player + 1 == player and animation_active and pos == i and player in animation_points:
            hand_args.append({"x": card_x,
                              "y": card_y + (card_height/2) + (card_height / 2 * i),
                              "width": card_width,
                              "height": card_height
                              })
        else:
            hand_args.append({"x": card_x,
                              "y": card_y + (card_height/2) + (card_height / 2 * i),
                              "width": card_width,
                              "height": card_height
                              })
            if opened_card:
                get_card_horizontal(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"], True, players_hand[i])
            else:
                get_card_horizontal(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"],False, players_hand[i])


    # draw Racko Behaelter
    std.setPenColor(Color(107, 77, 47))
    std.filledRectangle(racko_x, racko_y, racko_width, racko_height)
    std.setPenColor(std.BLACK)
    std.rectangle(racko_x, racko_y, racko_width, racko_height)

    #draw "Pfeil", in welcher Richtung die Reihenfolge verläuft
    std.setPenColor(Color(226,208,4))
    std.filledPolygon(
        [racko_x +window_stats["pixel_width"] * 5, racko_x + racko_width - window_stats["pixel_width"] * 5, racko_x + racko_width / 2],
        [racko_y + window_stats["pixel_height"] * 5, racko_y + window_stats["pixel_height"] * 5, racko_y + racko_height - window_stats["pixel_height"] * 5] )

    #player number
    std.setPenColor(std.BLACK)
    std.setFontSize(20)
    std.text(racko_x + racko_width/2, racko_y + window_stats["pixel_height"] * 20, str(player))

    return hand_args



#Func: right player
def get_hand_right(window_stats, players_hand, player, curr_player, opened_card, pos, animation_active, animation_points):
    hand_args = []

    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    # Werte Racko Behaelter
    racko_width = total_width * 0.05
    racko_height = total_height * 0.6
    racko_x = total_width * 0.95 - racko_width
    racko_y = total_height * 0.35


    # stats for card area (start point)
    card_width = racko_width * 2
    card_height = racko_height / 13 * 2
    card_x = racko_x + racko_width / 2 - card_width
    card_y = racko_y

    for i in range(len(players_hand)):
        #check:
        #ob Spieler 1 gerade dran ist
        #ob Animation durchgeführt wird
        #ob Karte i an der Animation teilnimmt
        #ob der Spieler gerade an der Animation teilnimmt
        if curr_player + 1 == player and animation_active and pos == i and (player in animation_points):
            hand_args.append({"x": card_x,
                              "y": card_y + (card_height / 2) + (card_height / 2 * i),
                              "width": card_width,
                              "height": card_height
                              })
        else:
            hand_args.append({"x": card_x,
                              "y": card_y + (card_height / 2) + (card_height / 2 * i),
                              "width": card_width,
                              "height": card_height
                              })
            if opened_card:
                get_card_horizontal(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"],True, players_hand[i])
            else:
                get_card_horizontal(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"], False, players_hand[i])

    # draw Racko Behaelter
    std.setPenColor(Color(107, 77, 47))
    std.filledRectangle(racko_x, racko_y, racko_width, racko_height)
    std.setPenColor(std.BLACK)
    std.rectangle(racko_x, racko_y, racko_width, racko_height)

    #draw "Pfeil", in welcher Richtung die Reihenfolge verläuft
    std.setPenColor(Color(226,208,4))
    std.filledPolygon(
        [racko_x +window_stats["pixel_width"] * 5, racko_x + racko_width - window_stats["pixel_width"] * 5, racko_x + racko_width / 2],
        [racko_y + window_stats["pixel_height"] * 5, racko_y + window_stats["pixel_height"] * 5, racko_y + racko_height - window_stats["pixel_height"] * 5] )

    #player number
    std.setPenColor(std.BLACK)
    std.setFontSize(20)
    std.text(racko_x + racko_width/2, racko_y + window_stats["pixel_height"] * 20, str(player))

    return hand_args



#Func: top player
def get_hand_top(window_stats, players_hand, player, curr_player, opened_card, pos, animation_active, animation_points):
    hand_args = []

    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    # Werte Racko Behaelter
    racko_x = total_width * 0.3
    racko_y = total_height * 0.85
    racko_width = total_width * 0.4
    racko_height = total_height * 0.1

    # stats for card area (start point)
    card_width = racko_width / 13 * 2
    card_height = racko_height * 2
    card_x = racko_x
    card_y = racko_y + racko_height / 2 - card_height

    for i in range(len(players_hand)):
        #check:
        #ob Spieler 1 gerade dran ist (falls Spieler nicht aktuell, dann nimmt der Spieler nicht an Animation teil)
        #ob Animation durchgeführt wird
        #ob Karte i an der Animation teilnimmt
        #ob der Spieler gerade an der Animation teilnimmt
        #falls aktuell eine Animation durchläuft, soll entsprechende Karte nicht angezeigt werden
        if curr_player+1 == player and animation_active and pos == i and player in animation_points:
            hand_args.append({"x": card_x + (card_width / 2) + (card_width / 2 * i),
                              "y": card_y,
                              "width": card_width,
                              "height": card_height
                              })
        else:
            hand_args.append({"x": card_x + (card_width / 2) + (card_width / 2 * i),
                              "y": card_y,
                              "width": card_width,
                              "height": card_height
                              })
            if opened_card:
                get_card_horizontal(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"],True, players_hand[i])
            else:
                get_card_horizontal(hand_args[i]["x"], hand_args[i]["y"], hand_args[i]["width"], hand_args[i]["height"],False, players_hand[i])

    # draw Racko Behaelter
    std.setPenColor(Color(107, 77, 47))
    std.filledRectangle(racko_x, racko_y, racko_width, racko_height)
    std.setPenColor(std.BLACK)
    std.rectangle(racko_x, racko_y, racko_width, racko_height)

    #draw "Pfeil", in welcher Richtung die Reihenfolge verläuft
    std.setPenColor(Color(226,208,4))
    std.filledPolygon(
        [racko_x + window_stats["pixel_width"] * 5, racko_x + window_stats["pixel_width"] * 5, racko_x + racko_width - window_stats["pixel_width"] * 5],
        [racko_y + window_stats["pixel_height"] * 5, racko_y + racko_height - window_stats["pixel_height"] * 5, racko_y + racko_height / 2])

    #player number
    std.setPenColor(std.BLACK)
    std.setFontSize(20)
    std.text(racko_x + window_stats["pixel_width"] * 20, racko_y + racko_height/2, str(player))

    return hand_args



#Func: draw full playground
def spielfeld_uebersicht(window_stats,
                         deck_list,
                         discardpile_list,
                         player_hand_list,
                         anzahl_spieler,
                         curr_player,
                         opened_deck,
                         opened_card,
                         pos,
                         animation_active,
                         animation_points,
                         text_announcement):



    std.clear(Color(67, 106, 59))
    #Mid table
    deck_args, discard_args = get_mid_table(window_stats, deck_list, discardpile_list, opened_deck, animation_active, animation_points)

    #Anzeigetafel
    anzeigetafel(window_stats, text_announcement)

    #Parameter aller Karten von allen Spielern
    hand_args = {}

    if anzahl_spieler == 2:
        hand_args["player1"] = get_hand_player(window_stats, player_hand_list[0], 1, curr_player, animation_active, animation_points, pos)
        hand_args["player2"] = get_hand_top(window_stats, player_hand_list[1], 2, curr_player, opened_card, pos, animation_active, animation_points)
    elif anzahl_spieler == 3:
        hand_args["player1"] = get_hand_player(window_stats, player_hand_list[0], 1, curr_player, animation_active, animation_points, pos)
        hand_args["player2"] = get_hand_left(window_stats, player_hand_list[1], 2, curr_player, opened_card, pos, animation_active, animation_points)
        hand_args["player3"] = get_hand_right(window_stats, player_hand_list[2], 3, curr_player, opened_card, pos, animation_active, animation_points)
    elif anzahl_spieler == 4:
        hand_args["player1"] = get_hand_player(window_stats, player_hand_list[0], 1, curr_player, animation_active, animation_points, pos)
        hand_args["player2"] = get_hand_left(window_stats, player_hand_list[1], 2, curr_player, opened_card, pos, animation_active, animation_points)
        hand_args["player3"] = get_hand_top(window_stats, player_hand_list[2], 3, curr_player, opened_card, pos, animation_active, animation_points)
        hand_args["player4"] = get_hand_right(window_stats, player_hand_list[3], 4, curr_player, opened_card, pos, animation_active, animation_points)

    return deck_args, discard_args, hand_args
#--------------------------------------------------------
#animation

#animation_list:
#1. First Player
#2. Second Player
#3. Third Player
#4. Fourth Player
#5. Deck
#6. Discardpile

#Func: Animation (Card from Deck to Discardpile)
def animation_drop_card_from_deck_to_discardpile(window_stats,
                                                 deck_list,
                                                 discardpile_list,
                                                 player_hand_list,
                                                 curr_player,
                                                 anzahl_spieler,
                                                 text_announcement,
                                                 opened_card):

    #draw playground
    deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                              deck_list,
                                                              discardpile_list,
                                                              player_hand_list,
                                                              anzahl_spieler,
                                                              curr_player,
                                                              True,
                                                              opened_card,
                                                              0,
                                                              True,
                                                              [5, 6],
                                                              text_announcement,
                                                              )

    # coords for deck to discardpile
    deck_route_width = deck_args["x"] - discard_args["x"]
    deck_route_height = deck_args["y"] - discard_args["y"]
    deck_x = deck_args["x"]
    deck_y = deck_args["y"]
    deck_width = min(deck_args["width"], deck_args["height"])
    deck_height = min(deck_args["width"], deck_args["height"])


    for i in range(20):
        # draw playground
        spielfeld_uebersicht(window_stats,
                             deck_list,
                             discardpile_list,
                             player_hand_list,
                             anzahl_spieler,
                             curr_player,
                             False,
                             opened_card,
                             0,
                             True,
                             [5, 6],
                             text_announcement,
                             )

        # Animation: card from deck to discardpile
        std.setPenColor(Color(72, 0, 167))
        std.filledRectangle(deck_x - (deck_route_width / 20 * i), deck_y - (deck_route_height / 20 * i), deck_width,
                            deck_height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(deck_x - (deck_route_width / 20 * i), deck_y - (deck_route_height / 20 * i), deck_width,
                      deck_height)


        std.show(10)


#Func: Animation (Card from Deck to Discardpile)
def animation_take_card_from_discardpile(window_stats,
                                        deck_list,
                                        discardpile_list,
                                        player_hand_list,
                                        curr_player,
                                        anzahl_spieler,
                                        pos,
                                        text_announcement,
                                         opened_card):

    # draw playground
    deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                              deck_list,
                                                              discardpile_list,
                                                              player_hand_list,
                                                              anzahl_spieler,
                                                              curr_player,
                                                              False,
                                                              opened_card,
                                                              pos,
                                                              True,
                                                              [curr_player + 1, 6],
                                                              text_announcement,
                                                              )

    #coords for deck to hand
    discard_route_width = discard_args["x"] - hand_args[f"player{curr_player+1}"][pos]["x"]
    discard_route_height = discard_args["y"] - hand_args[f"player{curr_player+1}"][pos]["y"]
    discard_x = discard_args["x"]
    discard_y = discard_args["y"]
    discard_width = min(hand_args[f"player{curr_player+1}"][pos]["width"], hand_args[f"player{curr_player+1}"][pos]["height"])
    discard_height = min(hand_args[f"player{curr_player + 1}"][pos]["width"], hand_args[f"player{curr_player + 1}"][pos]["height"])

    for i in range(20):
        # draw playground
        spielfeld_uebersicht(window_stats,
                             deck_list,
                             discardpile_list,
                             player_hand_list,
                             anzahl_spieler,
                             curr_player,
                             False,
                             opened_card,
                             pos,
                             True,
                             [curr_player + 1, 6],
                             text_announcement,
                             )

        # Animation: card from discardpile to hand
        std.setPenColor(Color(72, 0, 167))
        std.filledRectangle(discard_x - (discard_route_width / 20 * i), discard_y - (discard_route_height / 20 * i), discard_width, discard_height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(discard_x - (discard_route_width / 20 * i), discard_y - (discard_route_height / 20 * i), discard_width, discard_height)


        std.show(10)

    for i in range(20):
        # draw playground
        spielfeld_uebersicht(window_stats,
                             deck_list,
                             discardpile_list,
                             player_hand_list,
                             anzahl_spieler,
                             curr_player,
                             False,
                             opened_card,
                             pos,
                             True,
                             [curr_player + 1, 6],
                             text_announcement,
                             )

        # Animation: card from hand to discardpile
        std.setPenColor(Color(72, 0, 167))
        std.filledRectangle(discard_x - discard_route_width + (discard_route_width / 20 * i), discard_y - discard_route_height + (discard_route_height / 20 * i), discard_width, discard_height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(discard_x - discard_route_width + (discard_route_width / 20 * i), discard_y - discard_route_height + (discard_route_height / 20 * i), discard_width, discard_height)

        std.show(10)




#Func: Animation (Card from deck to hand)
def animation_take_card_from_deck(window_stats,
                                  deck_list,
                                  discardpile_list,
                                  player_hand_list,
                                  curr_player,
                                  anzahl_spieler,
                                  pos,
                                  text_announcement,
                                  opened_card):

    #draw playground
    deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                              deck_list,
                                                              discardpile_list,
                                                              player_hand_list,
                                                              anzahl_spieler,
                                                              curr_player,
                                                              True,
                                                              opened_card,
                                                              pos,
                                                              True,
                                                              [curr_player+1, 5],
                                                              text_announcement,
                                                              )

    #coords for deck to hand
    deck_route_width = deck_args["x"] - hand_args[f"player{curr_player+1}"][pos]["x"]
    deck_route_height = deck_args["y"] - hand_args[f"player{curr_player+1}"][pos]["y"]
    deck_x = deck_args["x"]
    deck_y = deck_args["y"]
    deck_width = min(hand_args[f"player{curr_player+1}"][pos]["width"], hand_args[f"player{curr_player+1}"][pos]["height"])
    deck_height = min(hand_args[f"player{curr_player + 1}"][pos]["width"], hand_args[f"player{curr_player + 1}"][pos]["height"])

    #coords for hand to discardpile
    hand_route_width = hand_args[f"player{curr_player+1}"][pos]["x"] - discard_args["x"]
    hand_route_height = hand_args[f"player{curr_player+1}"][pos]["y"] - discard_args["y"]
    hand_x = hand_args[f"player{curr_player+1}"][pos]["x"]
    hand_y = hand_args[f"player{curr_player+1}"][pos]["y"]
    hand_width = min(hand_args[f"player{curr_player + 1}"][pos]["width"], hand_args[f"player{curr_player + 1}"][pos]["height"])
    hand_height = min(hand_args[f"player{curr_player + 1}"][pos]["width"], hand_args[f"player{curr_player + 1}"][pos]["height"])


    for i in range(20):
        # draw playground
        spielfeld_uebersicht(window_stats,
                             deck_list,
                             discardpile_list,
                             player_hand_list,
                             anzahl_spieler,
                             curr_player,
                             True,
                             opened_card,
                             pos,
                             True,
                             [curr_player + 1, 5],
                             text_announcement,
                             )

        # Animation: card from deck to hand
        std.setPenColor(Color(72, 0, 167))
        std.filledRectangle(deck_x - (deck_route_width/20*i), deck_y - (deck_route_height/20*i), deck_width, deck_height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(deck_x - (deck_route_width/20*i), deck_y - (deck_route_height/20*i), deck_width, deck_height)


        # Animation: card from hand to discardpile
        std.setPenColor(Color(72, 0, 167))
        std.filledRectangle(hand_x - (hand_route_width / 20 * i), hand_y - (hand_route_height / 20 * i), hand_width, hand_height)


        std.show(10)






def animation_open_deck_card(window_stats,
                            deck_list,
                            discardpile_list,
                            player_hand_list,
                            curr_player,
                            anzahl_spieler,
                            text_announcement,
                            opened_card):

    #draw playground
    deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                                  deck_list,
                                                                  discardpile_list,
                                                                  player_hand_list,
                                                                  anzahl_spieler,
                                                                  curr_player,
                                                                  True,
                                                                  opened_card,
                                                                  0,
                                                                  True,
                                                                    [5],
                                                                  text_announcement,
                                                                  )

    x = deck_args["x"]
    y = deck_args["y"]
    width = deck_args["width"]
    height = deck_args["height"]

    for i in range(10):
        #draw playground
        spielfeld_uebersicht(window_stats,
                             deck_list,
                             discardpile_list,
                             player_hand_list,
                             anzahl_spieler,
                             curr_player,
                             True,
                             opened_card,
                             0,
                             True,
                             [5],
                             text_announcement)

        # Animation: Open Deck card (background)
        std.setPenColor(Color(72, 0, 167))
        std.filledRectangle(deck_args["x"], y, width - (width / 10 * i), height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(x, y, width - (width / 10 * i), height)

        std.filledCircle(x + width / 2, y + height / 2, (width / 4) - (width / 10 * i))

        std.show(10)

    for i in range(10):
        #draw playground
        spielfeld_uebersicht(window_stats,
                             deck_list,
                             discardpile_list,
                             player_hand_list,
                             anzahl_spieler,
                             curr_player,
                             True,
                             opened_card,
                             0,
                             True,
                             [5],
                             text_announcement,
                             )

        #Animation: Open Deck card (foreground)
        std.setPenColor(Color(200, 200, 200))
        std.filledRectangle(x, y, width - (width / 10 * (10 - i)), height)

        # draw border
        std.setPenColor(std.BLACK)
        std.rectangle(x, y, width - (width / 10 * (10 - i)), height)

        std.show(10)





#---------------------------------------------------------

#Func: View of playground + Mouse Tracker for Hand Cards (Player Func)
def choice_pos_hand(window_stats,
                    deck_list,
                    discardpile_list,
                    player_hand_list,
                    curr_player,
                    anzahl_spieler,
                    text_announcement, opened_card):
    loop = True

    #draw playground
    deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                              deck_list,
                                                              discardpile_list,
                                                              player_hand_list,
                                                              anzahl_spieler,
                                                              curr_player,
                                                              False,
                                                              opened_card,
                                                              0,
                                                              False,
                                                              [0],
                                                              text_announcement)


    while loop:
        #Maus Tracker
        if std.mousePressed():
            print("Clicked")
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            for i in range(len(player_hand_list[curr_player])):
                if button_clicked(hand_args["player1"][i]["x"], hand_args["player1"][i]["y"], hand_args["player1"][i]["width"], hand_args["player1"][i]["height"], mouse_x, mouse_y):
                    return i

        std.show(10)


#Func: View of playground + Mouse Tracker for Player Cards and Discardpile (Player Func)
def choice_deck_card(window_stats,
                     deck_list,
                     discardpile_list,
                     player_hand_list,
                     curr_player,
                     anzahl_spieler,
                     text_announcement,
                     opened_card):

        loop = True

        #draw playground
        deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                                  deck_list,
                                                                  discardpile_list,
                                                                  player_hand_list,
                                                                  anzahl_spieler,
                                                                  curr_player,
                                                                  True,
                                                                  opened_card,
                                                                  0,
                                                                  False,
                                                                  [0],
                                                                  text_announcement)


        while loop:
            #Maus tracker
            if std.mousePressed():
                print("Clicked")
                mouse_x = std.mouseX()
                mouse_y = std.mouseY()

                #Track discardpile
                if button_clicked(discard_args["x"], discard_args["y"], discard_args["width"], discard_args["height"], mouse_x, mouse_y):
                    return -1

                #Track hand cards
                for i in range(len(player_hand_list[curr_player])):
                    if button_clicked(hand_args[f"player1"][i]["x"], hand_args["player1"][i]["y"], hand_args["player1"][i]["width"], hand_args["player1"][i]["height"], mouse_x, mouse_y):
                        return i


            std.show(10)


#Func: View of playground + Mouse Tracker for Deck Card or Discardpile (Player Func)
def choice_deck_or_discard(window_stats,
                           deck_list,
                           discardpile_list,
                           player_hand_list,
                           curr_player,
                           anzahl_spieler,
                           text_announcement,
                           opened_card):


    loop = True

    #draw playground
    deck_args, discard_args, hand_args = spielfeld_uebersicht(window_stats,
                                                              deck_list,
                                                              discardpile_list,
                                                              player_hand_list,
                                                              anzahl_spieler,
                                                              curr_player,
                                                              False,
                                                              opened_card,
                                                              0,
                                                              False,
                                                              [0],
                                                              text_announcement)


    while loop:
        #Maus Tracker
        if std.mousePressed():
            print("Clicked")
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            #deck card was clicked
            if button_clicked(deck_args["x"], deck_args["y"], deck_args["width"], deck_args["height"], mouse_x, mouse_y):
                return False

            #discard was clicked
            elif button_clicked(discard_args["x"], discard_args["y"], discard_args["width"], discard_args["height"], mouse_x, mouse_y):
                return True

        std.show(10)


#holder for ki (almost)
def hold_a_second(ms):
    std.show(ms)

#----------------------------------------------------------------------------------------------------------
#score List

#Func: Score View
def score_list(window_stats, score_list, player_hand_list, score_max):
    total_width = abs(window_stats["x_min"]) + abs(window_stats["x_max"])
    total_height = abs(window_stats["y_min"]) + abs(window_stats["y_max"])

    std.clear(Color(135, 125, 200))

    #Header
    std.setFontSize(40)
    std.text(total_width / 2, total_height * 0.9, "Aktueller Stand")


    #---------------------------------
    #Hand von den Spielern:
    player_hand_area = {
        "x": 0,
        "y": total_height / 30 * 10,
        "width": total_width / 2 / 5 * len(player_hand_list),
        "height": total_height / 30 * 14
        }
    player_hand_area["x"] = total_width / 4 - player_hand_area["width"] / 2

    std.filledRectangle(player_hand_area["x"], player_hand_area["y"], player_hand_area["width"], player_hand_area["height"])
    std.setPenColor(std.WHITE)
    std.setFontSize(20)

    #header of hands
    std.text(player_hand_area["x"] + player_hand_area["width"] / 2,
             player_hand_area["y"] + player_hand_area["height"] / 14 * 13,
             "Handkarten")

    #Player Numbers
    for i in range(len(player_hand_list)):
        x = player_hand_area["x"] + player_hand_area["width"] / len(player_hand_list) / 2 + (player_hand_area["width"] / len(player_hand_list) * i)
        y = player_hand_area["y"] + player_hand_area["height"] / 14 * 12
        std.text(x, y, str(i+1))

    #Trennstrich
    for i in range(len(player_hand_list)):
        x = player_hand_area["x"] + player_hand_area["width"] / len(player_hand_list) / 2 + (player_hand_area["width"] / len(player_hand_list) * i)
        y = player_hand_area["y"] + player_hand_area["height"] / 14 * 11
        std.text(x, y, "____________")

    #Handkarten
    for i in range(len(player_hand_list)):
        for j in range(len(player_hand_list[i])):
            x = player_hand_area["x"] + player_hand_area["width"] / len(player_hand_list) / 2 + (player_hand_area["width"] / len(player_hand_list) * i)
            y = player_hand_area["y"] + player_hand_area["height"] / 14 * 10 - (player_hand_area["height"] / 14 * j)
            std.text(x, y, str(player_hand_list[i][j]))

    #---------------------------------
    #Punktestand
    score_area = {
        "x": 0,
        "y": total_height / 30 * 10,
        "width": total_width / 2 / 5 * len(player_hand_list),
        "height": total_height / 30 * 14
    }
    score_area["x"] = total_width / 4 * 3 - score_area["width"] / 2

    std.filledRectangle(score_area["x"], score_area["y"], score_area["width"], score_area["height"])
    std.setPenColor(std.BLACK)

    # header of hands
    std.text(score_area["x"] + score_area["width"] / 2,
             score_area["y"] + score_area["height"] / 14 * 13,
             "Punktestand")

    # Player Numbers
    for i in range(len(player_hand_list)):
        x = score_area["x"] + score_area["width"] / len(player_hand_list) / 2 + (
                    score_area["width"] / len(player_hand_list) * i)
        y = score_area["y"] + score_area["height"] / 14 * 12
        std.text(x, y, str(i + 1))

    # Trennstrich
    for i in range(len(player_hand_list)):
        x = score_area["x"] + score_area["width"] / len(player_hand_list) / 2 + (
                    score_area["width"] / len(player_hand_list) * i)
        y = score_area["y"] + score_area["height"] / 14 * 11
        std.text(x, y, "____________")

    # Punktestand
    for i in range(len(score_list)):
        for j in range(1, min(11, len(score_list[i]))):
            x = score_area["x"] + score_area["width"] / len(player_hand_list) / 2 + (score_area["width"] / len(player_hand_list) * i)
            y = score_area["y"] + score_area["height"] / 14 * 11 - (score_area["height"] / 14 * j)
            if len(score_list[i]) > 11:
                std.text(x, y, str(score_list[i][j + (len(score_list[i]) - 11)]))
            else:
                std.text(x, y, str(score_list[i][j]))

    #Gewinner verkuenden
    for i in range(len(score_list)):
        if score_list[i][-1] >= score_max:
            std.setFontSize(40)
            std.text(total_width / 2, total_height * 0.2, f"Spieler {i+1} hat gewonnen!")
            break

    get_button(window_stats["pixel_width"], window_stats["pixel_height"], 75, 5, 20, 10, "Weiter")

    while True:
        #Maus Tracker
        if std.mousePressed():
            mouse_x = std.mouseX()
            mouse_y = std.mouseY()

            if button_clicked(75, 5, 20, 10, mouse_x, mouse_y):
                break


        std.show(10)






#-----------------------------------------------------------------------------------------------------------------------

#Func: Draw Window and get Window paras
def draw_window_and_get_pixel_size(screen_width, screen_height, x_min, x_max, y_min, y_max):
    std.setCanvasSize(screen_width, screen_height)
    std.setXscale(x_min, x_max)
    std.setYscale(y_min, y_max)

    pixel_width = (abs(x_min) + abs(x_max)) / screen_width
    pixel_height = (abs(y_min) + abs(y_max)) / screen_height

    return pixel_width, pixel_height



if __name__ == "__main__":
    window_stats = {
        "screen_width": 1200,
        "screen_height": 700,
        "x_min": 0,
        "x_max": 100,
        "y_min": 0,
        "y_max": 100,
        "pixel_width": 0,
        "pixel_height": 0}


    window_stats["pixel_width"], window_stats["pixel_height"] = draw_window_and_get_pixel_size(window_stats["screen_width"], window_stats["screen_height"], window_stats["x_min"], window_stats["x_max"], window_stats["y_min"], window_stats["y_max"])




    """punkte, spieler = start_seite(pixel_width, pixel_height)

    print(f"Punkte: {punkte}")
    print(f"Spieler: {spieler}")"""







