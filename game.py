from cards import gen_deck,shufle_deck,deal_cards,show_players_hand,check_want_to_replace,check_empty,change_cards,create_hands
from cards import take_cards_back,return_cards
def run_game():
    deck = gen_deck()
    count = 0
    while count < 10:
        shufle_deck(deck)
        player,computer = create_hands()
        deal_cards(deck,[player["hand"],computer["hand"]])
        show_players_hand(player["hand"])
        choise = check_want_to_replace()
        if choise:
            change_cards(choise,player["hand"],deck)
        cards = take_cards_back([player["hand"],computer["hand"]])
        return_cards(cards,deck)
        count += 1
run_game()