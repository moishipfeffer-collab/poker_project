from cards import gen_deck,shufle_deck,deal_cards,show_players_hand,get_want_to_replace,change_cards,create_hands
from cards import take_cards_back,return_cards,get_3_lowest
from checks import check_flush
def run_game():
    deck = gen_deck()
    count = 0
    while count < 10:
        shufle_deck(deck)
        player,computer = create_hands()
        deal_cards(deck,[player["hand"],computer["hand"]])
        show_players_hand(player["hand"])
        choise = get_want_to_replace()
        if choise:
            change_cards(choise,player["hand"],deck)
        if not check_flush(computer["hand"]):
            chosen_indexes = get_3_lowest(computer["hand"])
            change_cards(chosen_indexes,computer["hand"],deck)
        cards = take_cards_back([player["hand"],computer["hand"]])
        return_cards(cards,deck)
        count += 1
run_game()