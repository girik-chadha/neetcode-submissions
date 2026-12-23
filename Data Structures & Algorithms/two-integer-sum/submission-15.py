class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i, j = 0, len(nums)-1
        while i<j:
            temp = target - nums[i]
            if temp in nums[i+1:len(nums)]:
                return [i, nums.index(temp, i+1)]
            else:
                i+=1