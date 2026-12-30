class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) -1
        lowest = 1000
        while high >= low:
            mid = low + (high-low)//2
            #with this now we can check if it's lower or highter than high
            #and low?
            lowest = min(lowest,nums[mid])
            print(nums[mid])
            if nums[mid] > nums[high]:
                print("there")
                low = mid+1
            else:
                print("here")
                high = mid-1
        return lowest