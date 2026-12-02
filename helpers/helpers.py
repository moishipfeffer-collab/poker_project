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

def get_serious_values(values):
    values_list = []
    for value in values:
        if values.count(value) > 1:
            if value not in values_list:
                values_list.append(value)            
        else:
            values_list.append(value)
    return values_list

def sort_by_freq_and_by_num(values:list,serious_values:list):
    sordet_serious_values = sorted(serious_values,key=lambda v: (values.count(v),v),reverse=True)
    return sordet_serious_values

def split_inputs(inputs:str):
    try:
        splited_nums = inputs.split()
        return splited_nums
    except ValueError:
        return False


def validate_input(splited_nums:list):
    if check_dubble(splited_nums):
        return False
    for num in splited_nums:
        if len(num) > 1:
            return False
        try:
            if int(num) > 5 or int(num) < 1  or len(splited_nums) > 3:
                return False
        except ValueError:
            return False
    return True

def get_sorted_values(value_deck):
    sorted_list = sorted(value_deck,key=lambda c: c)
    return sorted_list

def get_lown_values(value_deck):
    lown_values = [] 
    for value in value_deck:
        if value_deck.count(value) == 1:
            lown_values.append(value)
    return lown_values

def check_dubble(nums:list):
    num_keeper = []
    for num in nums:
        if num in num_keeper:
            return 1
        num_keeper.append(num)
    return 0

def check_empty(input:str):
    if not input:
        return False
    else:
        return True

