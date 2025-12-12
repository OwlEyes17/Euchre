from strategy import SimpleStrategy
from rules import play_trick
from cards import Deck

strategies = [SimpleStrategy() for _ in range(4)]

deck = Deck()
deck.shuffle()
hands, upcard = deck.deal()
print(hands)
print(upcard)


# Example: pick trump (just player 0 here)
strategy = strategies[0]
trump = strategy.choose_trump(hands[0], upcard)

winner, trick = play_trick(
    hands, leader_index=0, trump_suit=trump, strategies=strategies
)
