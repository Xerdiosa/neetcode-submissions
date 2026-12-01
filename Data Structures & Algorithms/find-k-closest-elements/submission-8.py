class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        closestIdx = 0
        for i in range(len(arr)):
            if abs(arr[i]-x)<abs(arr[closestIdx]-x):
                closestIdx = i
                if arr[i]==x:
                    break
        if closestIdx==len(arr)-1:
            return arr[len(arr)-k:]
        if closestIdx==0:
            return arr[:k]
        if k==1:
            return [arr[closestIdx]]
        l = closestIdx
        r = closestIdx
        if abs(arr[closestIdx-1]-x)<=abs(arr[closestIdx+1]-x):
            l-=1
        else:
            r+=1
        print(l,r)
        while r-l+1<k:
            if l<=0:
                r+=1
                continue
            if r>=len(arr)-1:
                l-=1
                continue
            if abs(arr[l-1]-x)<=abs(arr[r+1]-x):
                l-=1
            else:
                r+=1
        print(l,r)
        return arr[l:r+1]