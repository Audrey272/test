from deck import deck
first_deck = deck()
first_deck.shuffle()
player1 = []
player2 = []
for x in range(0,26):
    player1.append(first_deck.draw())
    player2.append(first_deck.draw())
while len(player1) > 0 and len(player2) > 0:
    print(player1[0])
    print(player2[0])
    if player1[0].value() > player2[0].value():
        print("Player 1 has a higher card!")
        player1.append(player1.pop(0))
        player1.append(player2.pop(0))
    elif player2[0].value() > player1[0].value():
        print("Player 2 has a higher card!")
        player2.append(player2.pop(0))
        player2.append(player1.pop(0))
    elif player1[0].value() == player2[0].value():
        print("War!")
        p1war = []
        p2war = []
        while len(player1) > 4 and len(player2) > 4:
            for x in range(3):
                p1war.append(player1.pop(0))
                p2war.append(player2.pop(0))
            if player1[0].value() > player2[0].value():
                print("Player 1 wins the war!")
                for x in range(len(p1war)):
                    player1.append(p1war.pop(0))
                    player1.append(p2war.pop(0))
                break
            elif player2[0].value() > player1[0].value():
                print("Player 2 wins the war!")
                for x in range(len(p1war)):
                    player2.append(p2war.pop(0))
                    player2.append(p1war.pop(0))
                break
            elif player1[0].value() == player2[0].value():
                print("It's a tie!")
                p1war.append(player1.pop(0))
                p2war.append(player2.pop(0))
if len(player1) == 0:
    print("Player two wins!")
elif len(player2) == 0:
    print('PLayer one wins!')