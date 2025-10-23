"""
created on jul 19th, 2025

made by FillyRoid


Die KI besteht aus 2 Prüfungsbereichen:
Teil 1: Prüfung nach direkten Abläufen an den Enden
Teil 2: Suche und Erweiterung der längsten Kette auf der Hand

Teil 1:
Prüft die potentielle Karte (vom Nachziehstapel bzw. Ablagestapel) auf den vorderen und hinteren Enden.
Beispiel: Falls auf dem Ablagestapel eine 1 oder 2 liegen würde, würde die KI diese an die erste Stelle auf die Hand aufnehmen.
Analog erfolgt das Szenario auch ganz hinten auf der Hand machen (mit den letzten beiden Karten)
Ziel: Möglichst an den Spitzen eng bei einander liegende Karten zu sammeln (in der richtigen Reihenfolge),
damit im Innenbereich mehr Spielraum für andere Kartenkombinationen übrig bleibt.


Teil 2:
Prüft nach, welche Karten auf der Hand die größte Kette bildet und diese Kette wird verlängert.
Heißt, falls eine Karte von Nachziehstapel oder Ablagestapel zur Verfügung steht,
tauscht die Funktion jede einzelne Karte auf der Hand mit der potentiellen Karte aus und überprüft,
ob die neue Karte unseren aktuellen "max row" verlängern würde.
"""






#Func zur Überprüfung, was die längste Reihenfolge ist
def check_curr_hand(curr_max_row, hand_list):
    #"max row" wird bestimmt, indem das Attribut uebergeben wird
    max_row = curr_max_row
    curr_row = 0

    #die Karten werden durchgeschaut
    for i in range(1, len(hand_list)):
        if hand_list[i-1] < hand_list[i]:
            #Kette wird gezählt
            curr_row += 1
        else:
            #Check, ob die gezählte Kette größer als gespeicherte "max Kette ist"
            if curr_row >= max_row:
                max_row = curr_row

            curr_row = 0

    #Extra check wie oben (Check trifft ein, wenn der Loop durchgelaufen ist
    if curr_row >= max_row:
        max_row = curr_row

    #check, ob das neue max_row größer ist, als das die schon abgespeicherte Version
    if curr_max_row > max_row:
        return False, curr_max_row
    else:
        return True, max_row


#Func, Prüfung von Max Ketten mit den potentiellen Karten
def check_with_curr_card(quest_card, best_row, players_hand):
    #Übergabe
    max_row = best_row
    best_index = -1         #Index wird deklariert

    #durch die Verschachtelung wird jedes mal neue Hand mit der potentiellen Karte an verschieden Stellen gebildet...
    for i in range(len(players_hand)):         #index pos for new card
        check_hand_list = []

        for j in range(len(players_hand)):     #index for hand
            if i == j:
                check_hand_list.append(quest_card)
            else:
                check_hand_list.append(players_hand[j])

        #... und an die Func darüber zur Prüfung übergeben
        better_sol, row = check_curr_hand(best_row, check_hand_list)

        #Check, ob es die bessere Lösung ausgibt
        if better_sol and row > max_row:
            max_row = row
            best_index = i

    #Return
    if best_index > -1:
        return True, best_index
    else:
        return False, 0


#Func, zur überprüfung von direkten Reihenfolgen von Karten
def check_for_direct_line(forward, players_hand, card_amount, curr_check_pos, quest_card, search_cards):
    if forward:         #Überprüfung von vordersten bis hintersten Karte
        if curr_check_pos < len(players_hand):                  #ob aktuell untersuchte Pos nicht "out-of-range" ist
            if players_hand[curr_check_pos] in search_cards:    #check, ob auf der aktuellen Pos nicht schon eine Karte ordnungsgemäß liegt
                search_cards = [] + [players_hand[curr_check_pos] + i for i in range(1, 3)]
                curr_check_pos += 1
                return check_for_direct_line(True, players_hand, card_amount, curr_check_pos, quest_card, search_cards)

            elif quest_card in search_cards:  #ob vorgegebene Karte in unserem Suchbereich ist
                return True, curr_check_pos



            else:
                return False, 0

        else:
            return False, 0
    else:           #Ueberpruefung von der hintersten bis zur vordersten Karte
        if curr_check_pos >= 0:
            if players_hand[curr_check_pos] in search_cards:  # befindet sich auf der Hand an entsprechenden Pos schon eine 1 oder 2
                search_cards = [] + [players_hand[curr_check_pos] - i for i in range(1, 3)]
                curr_check_pos -= 1
                return check_for_direct_line(False, players_hand, card_amount, curr_check_pos, quest_card, search_cards)

            elif quest_card in search_cards:  # ob unsere Karte
                return True, curr_check_pos

            else:
                return False, 0
        else:
            return False, 0





def ki_process(quest_card, best_row, players_hand, card_amount):
    # Teil 1: Quest-Karte untersuchen lassen, ob diese einen flüssigere Reihenfolge ermöglicht
    # Untersuchung mit der Reihenfolge von vorne nach hinten
    bool_card_useful, pos = check_for_direct_line(True, players_hand, card_amount, 0, quest_card, [1, 2])
    if bool_card_useful:
        return bool_card_useful, pos

    #Untersuchung mit der Reihenfolge von hinten nach vorne
    bool_card_useful, pos = check_for_direct_line(False, players_hand, card_amount, 9, quest_card, [card_amount-1, card_amount])
    if bool_card_useful:
        return bool_card_useful, pos

    #Teil 2:
    bool_card_useful, pos = check_with_curr_card(quest_card, best_row, players_hand)
    return bool_card_useful, pos















if __name__ == "__main__":
    """check_bool, row  = check_curr_hand(0, [23, 20, 39, 16, 10, 28, 34, 38, 27, 35])
    print(f"Check Bool: {check_bool}")
    print(f"Curr Max Row: {row}")"""

    bool_test, pos = check_for_direct_line(False, [1, 3, 39, 16, 10, 28, 34, 38, 39, 40], 40, 9, 37, [39,40])
    print(f"{bool_test}, {pos}")