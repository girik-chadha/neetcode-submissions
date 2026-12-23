class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicts = {}
        dictt = {}

        for i in s:
            dicts[i] = dicts.get(i,0) + 1
        for j in t:
            dictt[j] = dictt.get(j,0) + 1
        
        if dicts == dictt:
            return True
        else:
            return False