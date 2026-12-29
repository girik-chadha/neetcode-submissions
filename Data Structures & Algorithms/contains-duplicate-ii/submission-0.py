class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        L=0
        sett=set()

        for R in range(len(nums)):
            if R-L>k:
                sett.remove(nums[L])
                L+=1
            if nums[R] in sett:
                return True
            sett.add(nums[R])
        return False