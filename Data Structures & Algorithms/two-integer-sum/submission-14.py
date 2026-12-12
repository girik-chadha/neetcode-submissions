class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dn = dict()
        for i in range(len(nums)-1):
            temp = target-nums[i]
            ans = nums[i+1:]
            if temp in ans:
                return [i, ans.index(temp)+i+1]
            