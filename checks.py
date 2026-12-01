from cards import gen_value_cards

def check_flush(hand):
    type_keeper = []
    type_keeper.append(hand[0][1])
    for card in hand:
        if card[1] not in type_keeper:
            return False
        type_keeper.append(card[1])
    return True

def check_empty(input:str):
    if not input:
        return False
    else:
        return True

def check_dubble(nums:list):
    num_keeper = []
    for num in nums:
        if num in num_keeper:
            return False
        num_keeper.append(num)
    return True

def check_quartet(values:list):
    for value in value_cards:
        if value_cards.count(value) == 4:
            return True
    return False

def check_full_house(values:list):
    for value in value_cards:
        if value_cards.count(value) < 2:
            return False
        if value_cards.count(value) > 3:
            return True

def check_threesome(values:list):
    for value in value_cards:
        if value_cards.count(value) > 3:
            return True
    return False

def check_tow_dubles(values:list):
    dubbles = 0
    for value in values:
        if values.count(value) == 2:
            dubbles += 1
        if values.count(value) == 2 and dubbles > 1:
            return True
    return False
        
def check_total(values:list):
    return sum(values)

def check_strong_hand(comp_hand,player_hand):
    cheking_functions = [check_quartet,check_full_house,check_flush,check_threesome,check_tow_dubles,check_dubble]
    comp_values = gen_value_cards(comp_hand)
    player_values = gen_value_cards(player_hand)
    if check_quartet(player_values) and not check_quartet(comp_values):
        return ""



    
    
