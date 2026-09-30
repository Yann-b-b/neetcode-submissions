import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        out = right

        while left <= right:
            speed = (left + right) // 2
            hours = 0
            for p in piles:
                hours += math.ceil(p / speed)

            if hours <= h:
                out = speed          # feasible — record it, try slower
                right = speed - 1
            else:
                left = speed + 1     # too slow, must eat faster

        return out