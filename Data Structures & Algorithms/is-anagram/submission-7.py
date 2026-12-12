class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds=dict()
        dt=dict()

        for i in s:
            ds[i] = ds.get(i, 0) + 1
        for j in t:
            dt[j] = dt.get(j, 0)+1
        
        if ds==dt:
            return True
        else:
            return False