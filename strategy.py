from cards import card_rank, effective_rank, card_suit, is_trump
from rules import legal_moves


class SimpleStrategy:
    """
    A very fast, minimal strategy compatible with rules.play_trick().
    """

    def play_card(self, hand, legal, trick, trump):
        """
        hand: full hand list
        legal: list returned from rules.legal_moves()
        trick: cards played so far (indexed by player seat)
        trump: trump suit int
        """

        # If we are following suit, pick the weakest legal card
        # Strength is based on effective_rank for fast comparison.
        return min(legal, key=lambda c: effective_rank(c, trump))

    # Optional helpers used during bidding
    def choose_trump(self, hand, upcard=None, is_dealer=False):
        """
        Decide whether to call trump.
        Returns suit int 0–3 or None to PASS.
        """

        # ---------- Step 1: Evaluate each suit ----------
        suit_scores = [0, 0, 0, 0]
        suit_counts = [0, 0, 0, 0]

        for c in hand:
            s = card_suit(c)
            r = card_rank(c)

            suit_counts[s] += 1

            # Right bower: Jack of suit
            if r == 2 and card_suit(c) == s:
                suit_scores[s] += 3

            # Left bower: Jack of same color suit
            from cards import LEFT_BOWER_SUIT

            if r == 2 and card_suit(c) == LEFT_BOWER_SUIT[s]:
                suit_scores[s] += 2

            # A / K / Q help evaluate trump potential
            if r == 5:  # Ace
                suit_scores[s] += 1
            elif r == 4:  # King
                suit_scores[s] += 1
            elif r == 3:  # Queen
                suit_scores[s] += 1

        # ---------- Step 2: If an upcard is present ----------
        if upcard is not None:
            up_suit = card_suit(upcard)
            # Ordering up adds value because dealer discards low card
            bonus = 2 if is_dealer else 1
            suit_scores[up_suit] += bonus

        # ---------- Step 3: Choose best suit ----------
        best_suit = max(range(4), key=lambda s: suit_scores[s])
        best_score = suit_scores[best_suit]

        # ---------- Step 4: Decide PASS / CALL ----------
        # Base passing threshold
        threshold = 3

        # The dealer is forced to be more aggressive when ordering up
        if is_dealer and upcard is not None:
            threshold = 2

        if best_score < threshold:
            return None  # PASS

        return best_suit
