def check_flush(hand):
    type_keeper = []
    type_keeper.append(hand[0][1])
    for card in hand:
        if card[1] not in type_keeper:
            return False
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


