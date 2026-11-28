from collections import Counter

class Solution:
    def isNStraightHand(self, hand, groupSize):

        # Check whether cards can be divided equally
        if len(hand) % groupSize != 0:
            return False

        # Count frequency of every card
        count = Counter(hand)

        # Process cards from smallest to largest
        for card in sorted(count):

            # If this card is still available
            if count[card] > 0:

                groups = count[card]

                # Create groups starting from this card
                for value in range(card, card + groupSize):

                    # Not enough consecutive cards
                    if count[value] < groups:
                        return False

                    # Use cards for these groups
                    count[value] -= groups

        return True 