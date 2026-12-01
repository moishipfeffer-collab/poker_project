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