import random
PLAYER_COUNT=2
CARD_COUNT=PLAYER_COUNT+1
CARDS=["melon","apple","cherry","banana"]


def get_decks(CARDS, PLAYER_COUNT, CARD_COUNT):
    decks=[]
    cards=CARDS[0:PLAYER_COUNT]
    cards=cards*CARD_COUNT*PLAYER_COUNT
    for i in range(PLAYER_COUNT):
        deck=[]
        for j in range(CARD_COUNT):
            deck.append(random.choice(cards))
            cards.remove(deck[j])
        decks.append(deck)
    return decks

def round(deck,incoming):
    outgoing=""
    if incoming!="":
        deck.append(incoming)
    print(deck)
    while (outgoing not in deck):
        outgoing=input()#placeholder
    deck.remove(outgoing)
    return outgoing

def check_deck(deck):
    a = deck[0]
    if len(deck)!=CARD_COUNT:
        return False
    for i in deck:
        if i!=a:
            return False
    return True

def loop():
    INCOMING=""
    decks=get_decks(CARDS, PLAYER_COUNT, CARD_COUNT)
    c=0
    while True:
        p = c%PLAYER_COUNT
        print(p)
        #print(f"{PLAYER_COUNT}%{c}={p}")
        if check_deck(decks[p]):
            print(f"player{p} won")
        
        c+=1
        INCOMING=round(decks[p],INCOMING)


if __name__ == "__main__":
    loop()
