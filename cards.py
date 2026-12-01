from checks import check_dubble,check_empty
import random 

def gen_deck():
    deck = []
    types = ["♠︎","♥︎","♦︎","♣︎"]
    values = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
    for value in values:
        for t in types:
            deck.append(f"{value}{t}")
    return deck

def shufle_deck(deck):
    count = 0
    while count < 1000:
        index_1 = random.randint(0,51)
        index_2 = random.randint(0,51)
        if index_1 != index_2:
            keeper = deck[index_1]
            deck[index_1] = deck[index_2]
            deck[index_2] = keeper
            count += 1 

def add_cards_to_hand(hand:list,cards:list,num):
    for i in range(num):
        hand.append(cards.pop(0))


def deal_cards(deck:list,hands:list[list]):
    for hand in hands:
        add_cards_to_hand(hand,deck,5)



def split_inputs(inputs:str):
    try:
        splited_nums = inputs.split()
        return splited_nums
    except ValueError:
        return False


def validate_input(splited_nums:list):
    if not check_dubble(splited_nums):
        return False
    for num in splited_nums:
        try:
            if int(num) > 5 or int(num) < 1  or len(splited_nums) > 3:
                return False
        except ValueError:
            return False
    return True


def get_cards_by_index(chosen_indexes:list,hand:list):
    chosen_cards = []
    for i in range(len(hand)):
        if str(i+1) in chosen_indexes:
            chosen_cards.append(hand[i])
    return chosen_cards

def change_cards_index(chosen_cards:list,hand:list,deck):
    for i in range(len(hand)):
        if hand[i] in chosen_cards:
            hand[i] = deck.pop(0)

def change_cards(chosen_indexes:list,hand:list,deck):
    chosen_cards = get_cards_by_index(chosen_indexes,hand)
    change_cards_index(chosen_cards,hand,deck)
    return_cards(chosen_cards,deck)

def create_hands():
    player = {"name":"player","hand":[]}
    computer = {"name":"comuter","hand":[]}
    return player,computer

def take_cards_back(hands:list[list]):
    cards = []
    for hand in hands:
        for card in hand:
            cards.append(card)
    return cards

def return_cards(cards:list,deck:list):
    for card in cards:
        deck.append(card)

def gen_value_cards(cards:list):
    value_deck = []
    value_dict = {"J":11,"Q":12,"K":13,"A":14}
    for card in cards:
        if card[0] in ["J","Q","K","A"]:
            value_deck.append(value_dict[card[0]])
        elif card[1] == "0":
            value_deck.append(10)
        else:
            value_deck.append(int(card[0]))
    return value_deck

def get_sorted_values(value_deck):
    sorted_list = sorted(value_deck,key=lambda c: c)
    return sorted_list

def get_lown_values(value_deck):
    lown_values = [] 
    for value in value_deck:
        if value_deck.count(value) == 1:
            lown_values.append(value)
    return lown_values

def get_lowest_indexes(lown_values,value_deck):
    indexes = []
    sorted_list = get_sorted_values(lown_values)
    three_values = sorted_list[:3]
    for i in range(len(three_values)):
        indexes.append(str(value_deck.index(three_values[i])+1))
    return indexes       


def get_comp_chosen_indexes(comp_hand:list):
    value_deck = gen_value_cards(comp_hand)
    lown_values = get_lown_values(value_deck)
    indexes = get_lowest_indexes(lown_values,value_deck)
    return indexes


