"""
created on Jun 26th, 2025

made by FillyRoid


Ich will mich im Voraus dafür entschuldigen, wenn teilweise Kommentare auf deutsch und englisch stehen.
Es liegt daran, dass ich aktiv Code und automatisch dabei Englisch verwende und nur für diese Aufgabe auf Deutsch "umschalte".


Ihr Hauptprogramm sollte in etwa wie folgt ablaufen:
1. Anlegen eines Decks von 60 Karten und eines leeren Ablagestapels
2. Mischen des Decks, Austeilen der Karten und Ablegen der obersten Karte auf den Ablage-
stapel
3. Solange keiner der Spieler ein Racko auf der Hand hat
(a) Zug des Computergegners
(b) Ausgabe der Karten auf der Hand des Spielers
(c) Frage, von welchem Stapel gezogen werden soll
(d) Falls vom Stapel gezogen wurde: Ausgabe der gezogenen Karte und Frage, ob die
gezogene Karte behalten oder weggeworfen werden soll
(e) Falls vom Ablagestapel gezogen wurde oder die gezogene Karte behalten werden soll:
Frage welche Karte abgeworfen werden und durch die neue Karte ersetzt werden soll
(f) Umsetzen der entsprechenden Änderungen
(g) Überprüfen, ob noch Karten im Stapel sind, falls nicht Mischen des Ablagestapels in
den Stapel
"""

import random as rnd                #randomizer

#eigene Module
import spielvorbereitung as sv      #Funktionen für die Spielvorbereitung
import spielablauf as sa            #Funktionen für den Spielablauf
import ki_movement as ki            #KI Movement
import ausgabe as out               #Ausgabe über Console
import gui_ausgabe as gui           #GUI



#----------------------------------------------------
#Func: Check, ob die Spielerhand einen Racko hat
def check_for_racko(pl_hand):
    curr_numb = 0

    for card in pl_hand:
        if card > curr_numb:
            curr_numb = card
        else:
            return False

    return True

#-----------------------------------------------------------------------------------------------------



#Func zur Vorbereitung des Spiels
def einfuehrung(anzahl_spieler):
    #------ Spielvorbereitung -------------------
    #ein Deck erstellen und mischen
    deck_list, card_amount = sv.get_deck(anzahl_spieler)

    #Karten an Spieler austeilen
    deck_list, players_hand_list =  sv.card_distribution(anzahl_spieler, deck_list)

    #eine Karte vom Deck auf ein Ablagestapel legen
    deck_list, discardpile_list = sv.card_drop(deck_list)

    #Startspieler bestimmen
    start_player = rnd.randint(0, anzahl_spieler-1)

    score_list = []
    for i in range(anzahl_spieler):
        score_list.append([0])

    return deck_list, discardpile_list, players_hand_list, start_player, score_list, card_amount

def new_round(anzahl_spieler):
    #ein Deck erstellen und mischen
    deck_list, card_amount = sv.get_deck(anzahl_spieler)

    #Karten an Spieler austeilen
    deck_list, players_hand_list =  sv.card_distribution(anzahl_spieler, deck_list)

    #eine Karte vom Deck auf ein Ablagestapel legen
    deck_list, discardpile_list = sv.card_drop(deck_list)

    return deck_list, discardpile_list, players_hand_list


#---------------------------------------------------------------------------------------------------
#Console Round Play


# Func zum Ablauf der Handlung des Spielers
def console_players_round_play(deck_list, discardpile_list, players_hand_list, curr_player):
    openeded_hand = True        #Boolvar, was erlaubt die Karten von der Hand offenzulegen

    #--- Output (Aufgabe c)
    players_choice = bool(out.choice_deck_or_discardpile(deck_list,
                                                         discardpile_list,
                                                         players_hand_list[curr_player],
                                                         False,
                                                         openeded_hand,
                                                         False,
                                                         0)-1)


    if players_choice:
        #Karte vom Ablagestapel ziehen
        # --- Output (Verkuenden)
        out.choice_announcement("Karte vom Ablagestapel ziehen", curr_player)

        #--- Output (Abfrage: Position auf der Hand bestimmen) (Aufgabe e + f)
        position = out.choice_pos_hand(deck_list,
                                       discardpile_list,
                                       players_hand_list[curr_player],
                                       True,
                                       openeded_hand,
                                       False,
                                       0)-1

        #Func: Variablen umschreiben
        discardpile_list, players_hand_list = sa.take_discardpile_card(discardpile_list, players_hand_list, curr_player, position)

        #--- Output (End Round)
        out.end_round(deck_list,
                      discardpile_list,
                      players_hand_list[curr_player],
                      False,
                      openeded_hand,
                      True,
                      position)
    else:
        # Karte vom Nachziehstapel ziehen
        # --- Output
        out.choice_announcement("Karte vom Nachziehstapel ziehen", curr_player)

        #--- Output (Aufgabe d)
        players_choice = bool(out.choice_deck_card(deck_list,
                                                   discardpile_list,
                                                   players_hand_list[curr_player],
                                                   True,
                                                   openeded_hand,
                                                   False,
                                                   0) - 1)

        if players_choice:
            # Karte vom Nachziehstapel auf Ablagestapel legen
            # --- Output (Verkuenden)
            out.choice_announcement("Karte vom Nachziehstapel auf Ablagestapel legen", curr_player)

            # Func zum Ablegen
            deck_list, discardpile_list = sa.drop_deck_card(deck_list, discardpile_list)

            # --- Output (End Round)
            out.end_round(deck_list,
                          discardpile_list,
                          players_hand_list[curr_player],
                          False,
                          openeded_hand,
                          False,
                          0)

        else:
            # Karte vom Nachziehstabel auf die Hand aufnehmen
            #--- Output (Verkuenden)
            out.choice_announcement("Karte vom Nachziehstabel auf die Hand aufnehmen", curr_player)

            #--- Output (Aufgabe d + f)
            position = out.choice_pos_hand(deck_list,
                                           discardpile_list,
                                           players_hand_list[curr_player],
                                           True,
                                           openeded_hand,
                                           False,
                                           0)-1      #Position auf der Hand bestimmen

            #Func zur Karte vom Deck auf die Hand aufnehmen
            deck_list, discardpile_list, players_hand_list = sa.take_deck_card(deck_list, discardpile_list, players_hand_list, curr_player, position)

            # --- Output (End Round)
            out.end_round(deck_list,
                          discardpile_list,
                          players_hand_list[curr_player],
                          False,
                          openeded_hand,
                          True,
                          position)


    return deck_list, discardpile_list, players_hand_list





def console_ki_round_play(deck_list, discardpile_list, players_hand_list, curr_player, card_amount, debug):
    #debug variable erlaubt alle Karten vom KI sich anzuschauen im Laufe des normalen Spiels
    #True = Spielekarten sichtbar
    #False = Spielekarten verdeckt

    if debug:
        #Func: Uebersicht des Spielfeldes
        out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)

    #Func, zum Bestimmen, wie groß mit aktueller Hand die längste Reihe ist
    better_sol, curr_max_row = ki.check_curr_hand(0, players_hand_list[curr_player])



    #Func, zum Bestimmen, falls die Karte vom Ablagestapel die Situation verbessern würde
    players_choice, index = ki.ki_process(discardpile_list[-1], curr_max_row, players_hand_list[curr_player], card_amount)


    if players_choice:
        #Karte vom Ablagestapel ziehen
        # --- Output (Verkuenden)
        out.choice_announcement("Karte vom Ablagestapel auf die Hand aufnehmen", curr_player)

        #Func: Aufnahme von Ablagekarte
        discardpile_list, players_hand_list = sa.take_discardpile_card(discardpile_list, players_hand_list, curr_player, index)


        #--- Output (View Playground)
        if debug:
            out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)
        else:
            out.end_round(deck_list,
                          discardpile_list,
                          players_hand_list[curr_player],
                          False,
                          False,
                          True,
                          index)




    else:
        # Karte vom Nachziehstapel ziehen
        # Func, zum Bestimmen, falls die Karte vom Ablagestapel die Situation verbessern würde
        players_choice, index = ki.ki_process(deck_list[-1], curr_max_row, players_hand_list[curr_player], card_amount)

        if players_choice:
            # Karte vom Nachziehstabel auf die Hand aufnehmen
            #--- Output (Verkuenden)
            out.choice_announcement("Karte vom Nachziehstabel auf die Hand aufnehmen", curr_player)

            #Func: Aufnahme von Nachziehstapel
            deck_list, discardpile_list, players_hand_list = sa.take_deck_card(deck_list, discardpile_list, players_hand_list, curr_player, index)

            # --- Output (View Playground)
            if debug:
                out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)
            else:
                out.end_round(deck_list,
                          discardpile_list,
                          players_hand_list[curr_player],
                          False,
                          False,
                          True,
                          index)

        else:
            # Karte vom Nachziehstapel auf Ablagestapel legen
            # --- Output (Verkuenden)
            out.choice_announcement("Karte vom Nachziehstabel auf den Ablagestapel legen", curr_player)

            #Func: Nachziehstapelkarte abwerfen
            deck_list, discardpile_list = sa.drop_deck_card(deck_list, discardpile_list)

            # --- Output (View Playground)
            if debug:
                out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)
            else:
                out.end_round(deck_list,
                          discardpile_list,
                          players_hand_list[curr_player],
                          False,
                          False,
                          False,
                          0)



    return deck_list, discardpile_list, players_hand_list

#----------------------------------------------------------------------------------------------------
#GUI Round play

def gui_player_round_play(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, debug):

    #--- Console
    print("-------------------------------------------")
    print(f"Turn of Player {curr_player+1}")

    #--- Console
    out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)

    #--- GUI: Choice of Deck or Discardpile
    players_choice = gui.choice_deck_or_discard(window_stats,
                                                deck_list,
                                                discardpile_list,
                                                players_hand_list,
                                                curr_player,
                                                anzahl_spieler,
                                                [
                                                    f"Spieler {curr_player+1} ist dran!",
                                                    "Entscheiden Sie sich, ob Sie eine Karte vom Deck öffnen wollen",
                                                    "oder die Karte vom Ablagestapel nehmen wollen"],
                                                debug
                                                )

    if players_choice:
        #Karte vom Ablagestapel ziehen
        # --- Console
        print("Player took Card from Discardpile")


        #--- GUI (Position auf der Hand bestimmen)
        position = gui.choice_pos_hand(window_stats,
                                       deck_list,
                                       discardpile_list,
                                       players_hand_list,
                                       curr_player,
                                       anzahl_spieler,
                                       [
                                           f"Spieler {curr_player+1} entschied die Karte vom Ablagestapel zu ziehen!",
                                           "Wählen Sie eine Karte von Ihrer Hand aus, die dann mit der neuen Karte getauscht wird"],
                                       debug)

        # --- GUI: Animation (Karte vom Ablagestapel aufnehmen)
        gui.animation_take_card_from_discardpile(window_stats, deck_list, discardpile_list, players_hand_list,
                                                 curr_player, anzahl_spieler, position, [], debug)

        #Func: Karte vom Ablagestapel aufnehmen
        discardpile_list, players_hand_list = sa.take_discardpile_card(discardpile_list, players_hand_list, curr_player, position)

    else:
        # Karte vom Nachziehstapel ziehen
        # --- Console
        print(f"Player {curr_player+1} took the deck card")

        #--- GUI: Animation (Karte aufdecken)
        gui.animation_open_deck_card(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, [], debug)


        #--- GUI: (Aufgabe d) Falls vom Stapel gezogen wurde: Ausgabe der gezogenen Karte und Frage, ob die gezogene Karte behalten oder weggeworfen werden soll
        players_choice = gui.choice_deck_card(window_stats,
                                              deck_list,
                                              discardpile_list,
                                              players_hand_list,
                                              curr_player,
                                              anzahl_spieler,
                                              [
                                                  f"Spieler {curr_player+1} entschied sich die oberste Karte vom Nachziehstapel aufzudecken",
                                                  "Wählen Sie eine Karte in ihrer Hand aus, die Sie dann abwerfen wollen, um die neue Karte aufzunehmen",
                                                  "oder werfen Sie die Karte auf den Ablagestapel ab."],
                                              debug)

        if players_choice == -1:
            # Karte vom Nachziehstapel auf Ablagestapel legen
            # --- Console
            print(f"Player {curr_player+1} dropped the card on a discardpile")

            #--- GUI: Animation (Karte abwerfen)
            gui.animation_drop_card_from_deck_to_discardpile(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler,[], debug)

            # Func zum Ablegen
            deck_list, discardpile_list = sa.drop_deck_card(deck_list, discardpile_list)


        else:
            # Karte vom Nachziehstabel auf die Hand aufnehmen
            #--- Console
            print(f"Player {curr_player+1} took the card into their hand")

            #--- GUI: Animation (Karte auf die Hand aufnehmen)
            gui.animation_take_card_from_deck(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, players_choice, [], debug)

            #Func zur Aufnahme von der Karte vom Nachziehstapel
            deck_list, discardpile_list, players_hand_list = sa.take_deck_card(deck_list, discardpile_list, players_hand_list, curr_player, players_choice)


    return deck_list, discardpile_list, players_hand_list





def gui_ki_round_play(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, card_amount, anzahl_spieler, debug):


    #--- Console: Uebersicht von allen Karten
    out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)

    #Func, zum Bestimmen, wie groß mit aktueller Hand die längste Reihe ist
    better_sol, curr_max_row = ki.check_curr_hand(0, players_hand_list[curr_player])

    #-- GUI: Übersicht
    gui.spielfeld_uebersicht(window_stats, deck_list, discardpile_list, players_hand_list, anzahl_spieler, curr_player, False, debug, 0, False, [], [f"Spieler {curr_player+1} ist dran!"])
    gui.hold_a_second(2000)

    #Func, zum Bestimmen, falls die Karte vom Ablagestapel die Situation verbessern würde
    players_choice, index = ki.ki_process(discardpile_list[-1], curr_max_row, players_hand_list[curr_player], card_amount)


    if players_choice:
        #Karte vom Ablagestapel ziehen
        # --- Output
        print(f"Player {curr_player+1} took the card from discardpile")

        #--- GUI: Animation (Karte vom Ablagestapel ziehen)
        gui.animation_take_card_from_discardpile(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, index, [], debug)

        # Func: Karte vom Ablagestapel aufnehmen
        discardpile_list, players_hand_list = sa.take_discardpile_card(discardpile_list, players_hand_list, curr_player, index)

        #--- GUI (View Playground)
        gui.spielfeld_uebersicht(window_stats,
                                 deck_list,
                                 discardpile_list,
                                 players_hand_list,
                                 anzahl_spieler,
                                 curr_player,
                                 False,
                                 debug,
                                 index,
                                 False,
                                 [],
                                 [f"Spieler {curr_player + 1} hat eine Karte vom Ablagestapel aufgenommen."])
        gui.hold_a_second(2000)

        #--- Console
        out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)





    else:
        # Karte vom Nachziehstapel ziehen
        # Func, zum Bestimmen, falls die Karte vom Ablagestapel die Situation verbessern würde
        players_choice, index = ki.ki_process(deck_list[-1], curr_max_row, players_hand_list[curr_player], card_amount)

        #--- GUI: Animation (Deckkarte aufdecken)
        gui.animation_open_deck_card(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, [], debug)
        gui.spielfeld_uebersicht(window_stats,
                                 deck_list,
                                 discardpile_list,
                                 players_hand_list,
                                 anzahl_spieler,
                                 curr_player,
                                 True,
                                 debug,
                                 0,
                                 False,
                                 [],
                                 [f"Spieler {curr_player+1} öffnete die oberste Karte vom Nachziehstapel."])
        gui.hold_a_second(2000)

        if players_choice:
            # Karte vom Nachziehstabel auf die Hand aufnehmen
            #--- Output
            print(f"Player {curr_player+1} took the card into their hand")

            #--- GUI: Animation (Karte vom Deck ziehen)
            gui.animation_take_card_from_deck(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, index, [], debug)

            # Func: Karte vom Nachziehstapel aufnehmen
            deck_list, discardpile_list, players_hand_list = sa.take_deck_card(deck_list, discardpile_list, players_hand_list, curr_player, index)

            #--- GUI
            gui.spielfeld_uebersicht(window_stats,
                                     deck_list,
                                     discardpile_list,
                                     players_hand_list,
                                     anzahl_spieler,
                                     curr_player,
                                     False,
                                     debug,
                                     index,
                                     False,
                                     [],
                                     [f"Spieler {curr_player + 1} nahm die Karte vom Nachziehstapel auf."])
            gui.hold_a_second(2000)


            # --- Console
            out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)

        else:
            # Karte vom Nachziehstapel auf Ablagestapel legen
            # --- Console
            print(f"Player {curr_player + 1} dropped the card on a discardpile")

            #--- GUI: Animation (Deckkarte abwerfen)
            gui.animation_drop_card_from_deck_to_discardpile(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, [], debug)

            #Func: Karte vom Deck abwerfen
            deck_list, discardpile_list = sa.drop_deck_card(deck_list, discardpile_list)

            #--- GUI
            gui.spielfeld_uebersicht(window_stats,
                                     deck_list,
                                     discardpile_list,
                                     players_hand_list,
                                     anzahl_spieler,
                                     curr_player,
                                     False,
                                     debug,
                                     0,
                                     False,
                                     [],
                                     [f"Spieler {curr_player+1} warf die Karte ab."])
            gui.hold_a_second(2000)


            # --- Output
            out.view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list)


    return deck_list, discardpile_list, players_hand_list




# ---------------------------------------------------------------------------------------------------------------------
#Die Hauptfunc für den kompletten Ablauf des Spiels

def run(anzahl_spieler, score_max, window_stats, console_game, debug):
    #Spielvorbereitung (Aufgabe 1 und 2)
    deck_list, discardpile_list, players_hand_list, start_player, score_list, card_amount = einfuehrung(anzahl_spieler)

    player_won = False
    player_has_racko = False    #for loop
    curr_player = start_player


    #Spielschleife
    while not player_won:

        #Rundenschleife
        while not player_has_racko:
            #--- Output
            if console_game:
                out.get_current_player(curr_player)

            #Entscheidung eines Spielers
            if curr_player == 0:
                #Normaler Spieler ist dran
                #--- Output (Aufgabe b)
                if console_game:
                    #Console
                    deck_list, discardpile_list, players_hand_list = console_players_round_play(deck_list, discardpile_list, players_hand_list, curr_player)
                else:
                    #GUI
                    gui_player_round_play(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, anzahl_spieler, debug)
            else:
                #KI Spieler ist dran (Aufgabe a)
                if console_game:
                    #Console
                    deck_list, discardpile_list, players_hand_list = console_ki_round_play(deck_list, discardpile_list, players_hand_list, curr_player, card_amount, debug)
                else:
                    #GUI
                    gui_ki_round_play(window_stats, deck_list, discardpile_list, players_hand_list, curr_player, card_amount, anzahl_spieler, debug)

            #Check, ob aktueller Spieler einen Racko auf der Hand hat
            game_over = check_for_racko(players_hand_list[curr_player])

            #debug
            game_over = check_for_racko([1,2,3,4,5,6,7,8,9,10])


            if game_over:
                player_has_racko = True
                if not console_game:
                    #GUI: Verkuenden, dass Spieler einen Racko hat
                    gui.spielfeld_uebersicht(window_stats, deck_list, discardpile_list, players_hand_list, anzahl_spieler, curr_player, False, debug, 0, False, [], [f"Spieler {curr_player+1} hat einen Racko!"])
                    gui.hold_a_second(3000)
            else:
                curr_player += 1
                if curr_player == anzahl_spieler:
                    curr_player = 0



            #Check, ob das Deck noch Karten besitzt (Aufgabe g)
            deck_list, discardpile_list = sa.get_new_deck_cards(deck_list, discardpile_list)


        #Punkte werden an jeden Spieler verteilt
        #(+5 Punkte für jeden Spieler, der die Karten in der richtigen Reihenfolge hat)
        score_list = sa.get_round_score(players_hand_list, score_list)
        score_list[curr_player][-1] += 25           #+25 Punkte für den Sieger



        for i in range(len(score_list)):
            if score_list[i][-1] >= score_max:
                #Console: Verkuenden, das Spieler das Spiel gewonnen hat.
                print(f"Spieler {i+1} hat das Spiel Gewonnen!")
                player_won = True
            else:
                player_has_racko = False

        #Ausgabe (Console + GUI
        if console_game:
            out.round_evaluation(score_list, players_hand_list)
        else:
            gui.score_list(window_stats, score_list, players_hand_list, score_max)

        #Falls keiner gewonnen hat -> Neues Spiel + Neue Kartenverteilung
        if not player_has_racko:
            deck_list, discardpile_list, players_hand_list = new_round(anzahl_spieler)





if __name__ == "__main__":
    #True, wenn das Spiel nur über Console gespielt werden soll
    console_game = False
    debug = False

    #False, wenn das Spiel über eine GUI ablaufen soll (im Laufe des Spiels werden Ausgaben in der Console ausgegeben
    #wenn Sie sich nicht spoilern lassen wollen, blenden Sie die Console aus



    #------ Intro -------------------------------
    #--- Output
    window_stats = {
        "screen_width": 1200,
        "screen_height": 700,
        "x_min": 0,
        "x_max": 100,
        "y_min": 0,
        "y_max": 100,
        "pixel_width": 0,
        "pixel_height": 0}

    if console_game:
        anzahl_spieler, score = out.intro()
    else:
        window_stats["pixel_width"], window_stats["pixel_height"] = gui.draw_window_and_get_pixel_size(
            window_stats["screen_width"],
            window_stats["screen_height"],
            window_stats["x_min"], window_stats["x_max"],
            window_stats["y_min"], window_stats["y_max"])

        score, anzahl_spieler = gui.start_seite(window_stats["pixel_width"], window_stats["pixel_height"])


    run(anzahl_spieler, score, window_stats, console_game, debug)

