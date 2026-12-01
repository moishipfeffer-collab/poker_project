from helpers import gen_value_cards


def check_flush(hand):
    type_keeper = []
    type_keeper.append(hand[0][1])
    for card in hand:
        if card[1] not in type_keeper:
            return 0
        type_keeper.append(card[1])
    return 4

def check_empty(input:str):
    if not input:
        return False
    else:
        return True

def check_dubble(nums:list):
    num_keeper = []
    for num in nums:
        if num in num_keeper:
            return 1
        num_keeper.append(num)
    return 0

def check_quartet(values:list):
    for value in values:
        if values.count(value) == 4:
            return 6
    return 0

def check_full_house(values:list):
    for value in values:
        if values.count(value) < 2:
            return 0
        if values.count(value) >= 3:
            return 5

def check_threesome(values:list):
    for value in values:
        if values.count(value) == 3:
            return 3
    return 0

def check_tow_dubles(values:list):
    dubbles = 0
    for value in values:
        if values.count(value) == 2:
            dubbles += 1
        elif values.count(value) == 2 and dubbles > 0:
            return 2
    return 0
        
def check_total(values:list):
    return sum(values)

def check_normal_strong_hand(comp_hand,player_hand):
    comp_values = gen_value_cards(comp_hand)
    player_values = gen_value_cards(player_hand)
    player = 0
    comp = 0
    cheking_functions = [check_quartet,check_full_house,check_flush,check_threesome,check_tow_dubles,check_dubble]
    for function in cheking_functions:
        if function == check_flush:
            comp += function(comp_hand)            
            player += function(player_hand)
        else:
            comp += function(comp_values)
            player += function(player_values)
    if comp > player:
        return "computer"
    elif player > comp:
        return "player"
    return int(player)

def sort_by_freq_and_by_num(values:list,serious_values:list):
    sordet_serious_values = sorted(serious_values,key=lambda v: (values.count(v),v),reverse=True)
    return sordet_serious_values

def check_strong_hand(comp_hand,player_hand):
    strong_hand = check_normal_strong_hand(comp_hand,player_hand)
    if type(strong_hand) == str:
        return strong_hand
    comp_values = gen_value_cards(comp_hand)
    player_values = gen_value_cards(player_hand)
    comp = get_serious_values(comp_values)
    player = get_serious_values(player_values)
    sorted_comp = sort_by_freq_and_by_num(comp_values,comp)
    sorted_player = sort_by_freq_and_by_num(player_values,player)
    for i in range(len(player)):
        if sorted_comp[i] > sorted_player[i]:
            return "computer"
        elif sorted_comp[i] < sorted_player[i]:
            return "player"
        else:
            "draw!"



def get_serious_values(values):
    values_list = []
    for value in values:
        if values.count(value) > 1:
            if value not in values_list:
                values_list.append(value)            
        else:
            values_list.append(value)
    return values_list

def check_scoers(comp,player):
    if comp >= 6:
        return "computer"
    elif player >= 6:
        return "player"
    return None
