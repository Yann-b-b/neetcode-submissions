import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        highest = max(piles)
        biggest = highest
        lowest = 1
        out =highest
        while biggest >=lowest:
            mid = lowest + (biggest -lowest)//2
            
            piles_2 = [math.ceil(val /mid) for val in piles]
            tot = sum(piles_2)
            if tot > h:
                lowest = mid +1
            else:
                biggest = mid -1
                out = min(mid,out)

        return out









