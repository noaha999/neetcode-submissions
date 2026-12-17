from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize != 0:
            return False

        card = Counter(hand)
        hand.sort()
        for c in hand:
            if card[c] > 0:
                for i in range(groupSize): 
                    if card[c+i] > 0: 
                        card[c+i] -= 1
                    else: 
                        return False 
        return True