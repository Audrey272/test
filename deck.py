from card import card
import random
class deck:
    def __init__(self):
        self.deck = []
        for x in range(0,4):
            for y in range(2,15):
                if x == 0: # all hearts
                    self.deck.append(card(y,"hearts"))
                elif x == 1:
                    self.deck.append(card(y,"diamonds"))
                elif x == 2:
                    self.deck.append(card(y,"spades"))
                elif x == 3:
                    self.deck.append(card(y,"clubs"))
    def __str__(self):
        return self.deck
    def shuffle(self):
        for x in range(len(self.deck)):
            shuffler = random.randint(0,len(self.deck) - 1)
        #    self.deck[x]:self.deck[shuffler] = self.deck[shuffler]:self.deck[x]
            save = self.deck[x]
            self.deck[x] = self.deck[shuffler]
            self.deck[shuffler] = save
    def draw(self):
        return self.deck.pop()
    def lenght(self):
        return len(self.deck)