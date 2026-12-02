from cards.cards import gen_deck,shufle_deck,deal_cards,change_cards,create_hands
from cards.cards import take_cards_back,return_cards,get_comp_chosen_indexes
from checks.checks import check_flush,check_strong_hand,check_scoers
from logs.logs import show_players_hand,get_want_to_replace,show_turn_begining,show_card_replays
from logs.logs import show_final_hand,show_winner,add_and_show_score,show_end_winner,show_game_opning
def run_game():
    show_game_opning()
    deck = gen_deck()
    count = 0
    player_score = 0
    comp_score = 0
    while count < 10:
        shufle_deck(deck)
        player,computer = create_hands()
        deal_cards(deck,[player["hand"],computer["hand"]])
        show_turn_begining(count,player_score,comp_score)
        show_players_hand(player["hand"])
        choise = get_want_to_replace()
        if choise:
            change_cards(choise,player["hand"],deck)
        if not check_flush(computer["hand"]):
            chosen_indexes = get_comp_chosen_indexes(computer["hand"])
            change_cards(chosen_indexes,computer["hand"],deck)
        show_card_replays(len(choise),len(chosen_indexes))
        show_final_hand(player["hand"],"player")
        show_final_hand(computer["hand"],"comp")
        winner = check_strong_hand(computer["hand"],player["hand"])
        show_winner(winner)
        player_score,comp_score = add_and_show_score(winner,player_score,comp_score)
        win = check_scoers(comp_score,player_score)
        if win:
            show_end_winner(win)
            break
        cards = take_cards_back([player["hand"],computer["hand"]])
        return_cards(cards,deck)
        count += 1
