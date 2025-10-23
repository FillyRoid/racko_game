"""
created on Jul 13th, 2025

made by FillyRoid

Ausgabe über Console.
"""

import os

#Überprüfung des Inputs
def check_answer(min, max, option_list, details, view, *args):
    wrong_answer = True

    #Output der Auswahl (grammatikalische Überprüfung)
    if min+1 == max:
        right_context = f"Bitte geben Sie als Antwort {min} oder {max} an!"
    else:
        right_context = f"Bitte geben Sie eine Zahl zwischen {min} und {max} an!"


    while wrong_answer:
        try:
            answer = int(input())
            #check, ob der Input sich in dem vorgegebenen Bereich befindet (bzw der richtige type())
            if answer > min-1 and answer < max+1:
                return answer
            else:
                os.system("clear")

                #Übersicht des Spieltisches
                field_view(*args) if view else None

                #Error Output
                print(f"Ungültige Antwort! {right_context}\n")
                if details:
                    for i in range(max+1-min):
                        #Output von detailierten Optionen
                        print(f"{i+min}:\t{option_list[i]}")

        except:
            os.system("clear")

            #Übersicht des Spieltisches
            field_view(*args) if view else None

            #Error Output
            print(f"Ungültige Antwort! {right_context}\n")
            if details:
                for i in range(max + 1 - min):
                    # Output von detailierten Optionen
                    print(f"{i + min}:\t{option_list[i]}")


#----------------------------------------------------------------


#Func, für Output des Intros
def intro():
    #Liste mit möglichen Optionen für den Spieler
    option_list = ["2 Spieler", "3 Spieler", "4 Spieler"]

    print("Willkommen bei dem Spiel Racko!")
    print()
    print("Mit wie vielen Spielern wollen Sie spielen?\n")
    for i in range(0,3):
        print(f"{i+2}.\t{option_list[i]}")

    #Spieleranzahl Abfrage
    answer1 = check_answer(2,4, option_list, True, False)

    os.system("clear")

    print("Bis wie viel Punkten wollen Sie spielen?\n")
    #Punkteanzahl Abfrage (bei der Console kann man individuell Entscheiden, bis wie viel Punkten man spielen will)
    answer2 = check_answer(1, 9999,  [], False, False)

    os.system("clear")

    return answer1, answer2







#Func: Output "Current Player"
def get_current_player(curr_player):
    print(f"Spieler {curr_player + 1} ist dran!")

#Func: Output "Aktion des Spielers"
def choice_announcement(choice, curr_player):
    print(f"Spieler {curr_player+1} entschied sich für: {choice}")


#Func: Output "Übersicht des Spielfeldes"
def field_view(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos):
    if opened_deck:
        deck_card = "{:02d}".format(deck_list[-1])
    else:
        deck_card = "??"

    #Centrum des Tisches (Nachziehstapel und Ablagestapel)
    print("\n\n")
    print("\t\tDeck\t\t\t\tAblage")
    print()
    print(f"\t\t{"█"*12}\t\t{"█"*12}")
    print((f"\t\t█{" " * 10}█\t\t█{" " * 10}█\n")*2, end="")
    print((f"\t\t█{" " * 4}{deck_card}{" " * 4}█\t\t█{" " * 4}{"{:02d}".format(discardpile_list[-1])}{" " * 4}█"))
    print((f"\t\t█{" " * 10}█\t\t█{" " * 10}█\n")*2, end="")
    print(f"\t\t{"█"*12}\t\t{"█"*12}")
    print("\n\n\n")

    #Hand des Spielers (variiert von dem aktuellen Spieler)
    print("Deine Hand:")
    print("\t", end="")
    for i in range(10):
        print(i+1, end="\t\t")
    print()
    print("\t", end="")
    for i in range(10):
        if opened_hand:
            print("{:02d}".format(curr_player_hand_list[i]), end="\t\t")
        else:
            if took_card and i == card_pos:
                #Blendet den Wert der folgenden Karte ein, die getauscht wurde
                print("{:02d}".format(curr_player_hand_list[i]), end="\t\t")
            else:
                #Blendet die Kartenwerte der anderen Spieler aus
                print("XX", end="\t\t")
    print()
    print("\t", end="")
    for i in range(10):
        if took_card and i == card_pos:
            #Zeigt an, welche Karte ausgetauscht wurde
            print("▲", end="\t\t")
        else:
            print("", end="\t\t")
    print("\n\n")


# -----------------------------------------
#Players Round

#Func für die Entscheindung zwischen Deck und Ablage
def choice_deck_or_discardpile(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos):

    #Spielfeld anzeigen
    field_view(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    #Aktionsliste für den Spieler
    option_list = ["oberste Karte vom Nachziehstapel öffnen", "oberste Karte vom Ablagestapel aufnehmen"]

    #Input Abfrage
    print("Wählen Sie eine Option aus:\n")
    for i in range(2):
        print(f"{i+1}\t{option_list[i]}")

    answer = check_answer(1,2, option_list, True, True, deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    os.system("clear")

    return answer


#Func für die Entscheidung, ob die Karte vom Deck auf die Ablage kommt?
def choice_deck_card(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos):

    #Spielfeld anzeigen
    field_view(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    # Aktionsliste für den Spieler
    option_list = ["Karte aufnehmen", "Karte auf den Ablagestapel legen"]

    #Input Abfrage
    print("Wie entscheiden Sie sich bei der Karte von Nachziehstapel?\n")
    for i in range(2):
        print(f"{i+1}\t{option_list[i]}")

    answer = check_answer(1,2, option_list, True, True, deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    os.system("clear")

    return answer


#Func für die Entscheidung, an welcher Stelle die Karte ausgetauscht werden soll
def choice_pos_hand(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos):

    #Spielfeld anzeigen
    field_view(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    #Input Abfrage
    print("Welche Karte soll ausgetauscht werden (Karte 1 bis 10)?")

    answer = check_answer(1,10, [], False, True, deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    os.system("clear")

    return answer

#Func, um den Ablauf zu stopen (für die Uebersicht)
def end_round(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos):

    #Spielfeld anzeigen
    field_view(deck_list, discardpile_list, curr_player_hand_list, opened_deck, opened_hand, took_card, card_pos)

    print("Druecken Sie auf ENTER, um Fortzufahren!")

    input()

    os.system("clear")



# ------------------------------------------------
#After game

#Func, für die Uebersicht des Aktuellen Standes (Punktestand, Handkarten, Sieger [falls Gewonnen])
def round_evaluation(score_list, players_hand_list):
    for i in range(len(players_hand_list)):
        print(f"Player {i + 1}: {players_hand_list[i]}")
    print("\n\n")

    print("Punktestand:\n")

    print("", end="\t\t")
    for j in range(len(score_list)):
        print(f"Spieler {j+1}", end="\t")
    print()

    print("_"*7, end="")
    for j in range(len(score_list)):
        print("_"*17, end="")
    print()

    for i in range(1, len(score_list[0])):
        print(f"Runde {i}:\t", end="")
        for j in range(len(score_list)):
            print(score_list[j][i], end="\t\t")
        print()

    print()
    print("Um Fortzufahren, klicken sie auf ENTER!")
    input()

    os.system("clear")






# ------------------------------------------------

#Debug Output for Overview (Gameview with all opened cards)
def view_curr_game(curr_player, deck_list, discardpile_list, players_hand_list):
    print(f"Current Player: {curr_player+1}\n")
    print(f"Deck List: {deck_list}")
    print(f"Discardpile List: {discardpile_list}\n")
    for i in range(len(players_hand_list)):
        print(f"Player {i+1}: {players_hand_list[i]}")









if __name__ == "__main__":
    #test = intro()
    #print(test)
    """field_view(
        [4],
        [12],
        [1,2,3,4,5,6,7,8,9,10],
        False,
        False,
        True,
        7)"""
    #view_curr_game(0, [1,3,5,22], [6,4], [[1,2,3], [4,5,6], [7,8,9]], [25,35])
    #curr_score_status([35,45,55])
    #choice_deck_or_discardpile()
    #choice_deck_card()
    #choice_pos_hand()

