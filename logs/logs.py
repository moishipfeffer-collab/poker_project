from helpers.helpers import check_empty,split_inputs,validate_input

def show_game_opning():
    print("\n========== POKER GAME ===========")

def show_players_hand(hand):
    print("Your hand:",end=" ")
    for i in range(len(hand)):
        if i % (len(hand) - 1) != 0 or i == 0:
            print(f"[{i+1}] {hand[i]}",end=" ")
        else:
            print(f"[{i+1}] {hand[i]}")

def get_want_to_replace():
    while True:
        choise = input("Replace up to 3 cards (Enter to keep all) > ").strip()
        if not check_empty(choise):
            return choise
        splited_nums = split_inputs(choise)
        if splited_nums and validate_input(splited_nums):
            return splited_nums
        print("Invalid choice. Enter up to 3 different positions from 1 to 5.")

def show_turn_begining(count,player_score,comp_score):
    print(f"\n-----------------------------------------------\nHand {count+1} of 10 | Score: You {player_score} - Computer {comp_score}\n")


def show_card_replays(player,comp):
    print(f"\nCards replaced: you {player}, computer {comp}.")

def show_final_hand(hand,player_type):
    if player_type == "player":
        print("Your final hand:",end=" ")
    else:
        print("Computer hand:",end=" ")
    for i in range(len(hand)):
        if (i + 1) % len(hand) != 0 or i == 0:
            print(hand[i],end=" ")
        else:
            print(hand[i])

def show_winner(winner):
    print(f"{winner} win the hand!")

def add_and_show_score(winner,player,comp):
    if winner == "player":
        player += 1
    elif winner == "computer":
        comp += 1
    print(f"Score: You {player} - Computer {comp}")
    return player,comp

def show_end_winner(winner:str):
    print(f"==== {winner.upper()} WINS THE GAME! ==== ")