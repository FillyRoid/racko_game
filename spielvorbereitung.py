"""
Created on Jul 8th, 2025

made by FillyRoid
"""


import random as rnd


#Func zum Deckstapel erstellen
def get_deck(player_count):
    deck_list = []
    card_amount = 20 + player_count * 10 + 1

    #Kartenstapel mit "Karten" füllen
    for i in range(1, card_amount):
        deck_list.append(i)

    #Kartenstapel mischen
    rnd.shuffle(deck_list)

    return deck_list, card_amount

#Func zur Verteilung der Karten an Spieler
def card_distribution(player_count: int, deck: list):
    player_list = []

    #die Kartenhände der Spieler erstellen
    for i in range(player_count):
        player_list.append([])

    #alle Spieler ziehen die Karten
    for i in range(player_count * 10):

        #"current player" separat initialisieren, damit die Karten abwechselnd verwteilt werden können
        curr_player = i % player_count
        player_list[curr_player].append(deck.pop())

    return deck, player_list

#Func, die oberste Karte des Decks auf den Ablagestapel legt
def card_drop(deck):
    discardpile_list = []
    discardpile_list.append(deck.pop())

    return deck, discardpile_list





if __name__ == "__main__":
    print("Hello World!")


    liste = ([1,2,3,4,5])
    print(liste.pop())
    print(liste)