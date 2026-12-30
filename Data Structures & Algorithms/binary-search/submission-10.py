class Solution:
    def search(self, nums: List[int], target: int) -> int:
        c = len(nums)
        new_nums=nums
        x = 0
        for i in range(0,len(nums)):
            c= len(new_nums)
            mid = int(c/2)
            print("start")
            print(mid)
            print(new_nums)
            if len(new_nums) == 0:
                return -1
            if new_nums[mid] == target:
                return mid + x
            elif new_nums[mid] < target:
                print("here")
                new_nums = new_nums[mid:]
                print(new_nums)
                x+= mid
            else:
                new_nums = new_nums[:mid]
                print("there")
                print(new_nums)
        return -1
