"""
created on Jul 12th, 2025

made by FillyRoid
"""


import random as rnd


#Func falls Deck leer wird und aus Ablage in Deck rein muss
def get_new_deck_cards(deck_list, ablage_list):
    if len(deck_list) == 0:
        for card in ablage_list:
            deck_list.append(card)

        #Die letzte Karte des Ablagestapels soll auf dem Ablagestapel liegen bleiben
        ablage_list = [deck_list.pop()]

        #Kartenstapel mischen
        rnd.shuffle(deck_list)

    return deck_list, ablage_list


#Func, die bei allen Spielern den Score berechnet (ohne 25 Extrapunkten)
def get_round_score(players_hand_list, score_list):
    for j in range(len(score_list)):
        score_list[j].append(score_list[j][-1])
        curr_card = 0

        for card in players_hand_list[j]:
            #check, ob die Karte vom Wert höher ist, als die vorherige Karte
            if curr_card < card:
                score_list[j][-1] += 5
                curr_card = card
            else:
                break

    return score_list


# -----------------------------------
#Funktionen, für die Aktionen des Spielers

#Func: Karte vom Deck auf Ablage legen
def drop_deck_card(deck_list, discardpile_list):
    discardpile_list.append(deck_list.pop())

    return deck_list, discardpile_list


#Func: Karte vom Deck aufnehmen
def take_deck_card(deck_list, discardpile_list, players_hand_list, curr_player, position):
    # Karte von der Hand abwerfen
    discardpile_list.append(players_hand_list[curr_player][position])

    #Karte vom Deck aufnehmen
    players_hand_list[curr_player][position] = deck_list.pop()

    return deck_list, discardpile_list, players_hand_list

#Func: Karte vom Ablagestapel aufnehmen
def take_discardpile_card(discardpile_list, players_hand_list, curr_player, position):
    #Karte vom Ablagestapel "abheben"
    new_card = discardpile_list.pop()

    #Karte von der Hand abwerfen
    discardpile_list.append(players_hand_list[curr_player][position])

    #neue Karte aufnehmen
    players_hand_list[curr_player][position] = new_card

    return discardpile_list, players_hand_list











if __name__ == "__main__":
    """deck_list = []
    discardpile_list = [1,2,3,4,5,6,7,8,9]

    deck_list, discardpile_list = get_new_deck_cards(deck_list, discardpile_list)

    print(deck_list)
    print(discardpile_list)"""

    """
    test_hands = [[1,7,13,19,17,25,33,43,59,63], [1,7,13,19,20,25,33,32,59,63]]
    score_hands = [0,0]
    score_hands = get_round_score(test_hands, score_hands)
    print(score_hands)
    """
    print(drop_deck_card([1,2,3,4,5], [6,7]))