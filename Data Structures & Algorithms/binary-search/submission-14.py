class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) -1
        while high>=low:
            #calculate the middle
            mid = low + (high-low)//2
            #if the middle is the value then we are good
            if nums[mid] == target:
                return mid
            #if it's higher, then we can make the high value mid-1
            elif nums[mid] >target:
                high = mid-1
            else:
                low = mid +1

        return -1
