class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        if len(arr)==1 and arr[0]>=threshold:
            return 1
        elif len(arr)==1 and arr[0]<threshold:
            return 0
        output=0
        L,R=0,k-1
        list1=arr[L:R+1]
        tot=sum(list1)
        while R<len(arr):
            if (tot/k)>=threshold:
                output+=1
                tot-=arr[L]
                L+=1
                R+=1
                if R==len(arr):
                    return output
                tot+=arr[R]
            else:
                tot-=arr[L]
                L+=1
                R+=1
                if R==len(arr):
                    return output
                tot+=arr[R]
        return output
