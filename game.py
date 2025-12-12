import random
from cards import RANKS, SUITS, card_name
from rules import winner_of_trick, card_suit, legal_moves
from strategy import SimpleStrategy  # Strategy class with choose_trump + play_card

NUM_PLAYERS = 4
HAND_SIZE = 5


def log(msg):
    print(f"[CALL_TRUMP] {msg}")


class EuchreGame:
    def __init__(self, players=None, strategies=None):
        self.deck = list(range(24))
        self.players = players or ["North", "East", "South", "West"]

        # strategy objects for each player
        self.strategies = (
            strategies
            if strategies is not None
            else [SimpleStrategy() for _ in range(4)]
        )

        self.hands = [[] for _ in range(NUM_PLAYERS)]
        self.trump = None
        self.upcard = None
        self.scores = [0, 0]  # team 0 = players 0 & 2, team 1 = players 1 & 3
        self.dealer = 0

    # ------------------------------------------------------------
    # SHUFFLE + DEAL
    # ------------------------------------------------------------
    def shuffle_and_deal(self):
        random.shuffle(self.deck)
        self.hands = [
            self.deck[i * HAND_SIZE : (i + 1) * HAND_SIZE] for i in range(NUM_PLAYERS)
        ]
        self.upcard = self.deck[NUM_PLAYERS * HAND_SIZE]

    # ------------------------------------------------------------
    # TRUMP CALLING (each player's strategy decides)
    # ------------------------------------------------------------
    def call_trump(self):
        """
        Correctly rotates starting with the player after the dealer.
        Logs each player's decision.
        """
        print("\n=== CALLING TRUMP PHASE ===")
        print(f"Upcard is {card_name(self.upcard)}\n")

        # FIRST ROUND (ordering up)
        start_player = (self.dealer + 1) % NUM_PLAYERS

        for offset in range(NUM_PLAYERS):
            i = (start_player + offset) % NUM_PLAYERS

            strat = self.strategies[i]
            hand = self.hands[i]
            is_dealer = i == self.dealer
            upcard_visible = self.upcard if is_dealer else None

            log(
                f"{self.players[i]} {'(DEALER)' if is_dealer else ''} hand: "
                + ", ".join(card_name(c) for c in hand)
            )

            # Strategy decision
            trump_choice = strat.choose_trump(
                hand=hand,
                upcard=upcard_visible,
                is_dealer=is_dealer,
            )

            if upcard_visible is not None:
                log(f"{self.players[i]} sees upcard {card_name(self.upcard)}")

            if trump_choice is None:
                log(f"{self.players[i]} passes")
                continue

            # Player calls trump
            log(f"{self.players[i]} CALLS TRUMP → {SUITS[trump_choice]}")
            self.trump = trump_choice
            self.makers = i % 2

            print(
                f"\nTrump set to {SUITS[self.trump]} by {self.players[i]} (Team {self.makers})\n"
            )
            return

        # SECOND ROUND: dealer must choose
        log("Nobody ordered up trump. Dealer must choose in round 2.\n")

        dealer = self.dealer
        dealer_strat = self.strategies[dealer]
        dealer_hand = self.hands[dealer]

        log(
            f"Dealer {self.players[dealer]} second-round choice. Hand: "
            + ", ".join(card_name(c) for c in dealer_hand)
        )

        self.trump = dealer_strat.choose_trump(
            hand=dealer_hand,
            upcard=self.upcard,
            is_dealer=True,
        )

        log(f"Dealer chooses trump: {SUITS[self.trump]}")
        self.makers = dealer % 2

        print(f"\nFinal Trump: {SUITS[self.trump]}")
        print(f"Team {self.makers} are the makers.\n")

    # ------------------------------------------------------------
    # PLAY A TRICK
    # ------------------------------------------------------------
    def play_trick(self, lead_player):
        trick = []

        for offset in range(NUM_PLAYERS):
            p = (lead_player + offset) % NUM_PLAYERS

            hand = self.hands[p]
            strat = self.strategies[p]

            led_card = trick[0] if trick else None
            lm = legal_moves(hand, led_card, self.trump)

            card_to_play = strat.play_card(hand, lm, trick, self.trump)
            hand.remove(card_to_play)
            trick.append(card_to_play)

            print(f"{self.players[p]} plays {card_name(card_to_play)}")

        # winner calculation
        led_suit = card_suit(trick[0])
        winner_offset = winner_of_trick(trick, self.trump, led_suit)
        winner = (lead_player + winner_offset) % NUM_PLAYERS

        print(f"{self.players[winner]} wins the trick\n")
        return winner

    # ------------------------------------------------------------
    # PLAY ONE HAND (5 TRICKS)
    # ------------------------------------------------------------
    def play_hand(self):
        self.shuffle_and_deal()
        self.call_trump()

        print(f"Trump is {SUITS[self.trump]}")

        lead_player = (self.dealer + 1) % NUM_PLAYERS
        tricks_won = [0, 0]  # team 0, team 1

        for _ in range(HAND_SIZE):
            winner = self.play_trick(lead_player)
            tricks_won[winner % 2] += 1
            lead_player = winner

        makers = self.makers
        defenders = 1 - makers
        maker_tricks = tricks_won[makers]

        # scoring logic
        if maker_tricks < 3:
            self.scores[defenders] += 2
            print(f"Team {defenders} euchred the makers! +2")
        elif maker_tricks == 5:
            self.scores[makers] += 2
            print(f"Team {makers} sweeps! +2")
        else:
            self.scores[makers] += 1
            print(f"Team {makers} wins the hand! +1")

        print(f"Score: Team 0 = {self.scores[0]}, Team 1 = {self.scores[1]}\n")

    # ------------------------------------------------------------
    # FULL GAME LOOP
    # ------------------------------------------------------------
    def play_game(self, winning_score=10):
        while max(self.scores) < winning_score:
            print(f"Dealer is {self.players[self.dealer]}")
            self.play_hand()
            self.dealer = (self.dealer + 1) % NUM_PLAYERS

        winner = 0 if self.scores[0] >= winning_score else 1
        print(f"*** Team {winner} wins the game! ***")


# ------------------------------------------------------------
# STANDALONE TEST
# ------------------------------------------------------------
if __name__ == "__main__":
    print("Starting Euchre test game...\n")

    strategies = [SimpleStrategy() for _ in range(4)]
    game = EuchreGame(
        players=["North", "East", "South", "West"],
        strategies=strategies,
    )
    game.play_game(winning_score=10)

    print("\nFinal Score:")
    print(f"Team 0: {game.scores[0]}")
    print(f"Team 1: {game.scores[1]}")
    print("Game complete.")
