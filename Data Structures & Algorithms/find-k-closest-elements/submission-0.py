class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        closestIdx = 0
        for i in range(len(arr)):
            if abs(arr[i]-x)<abs(arr[closestIdx]-x):
                closestIdx = i
        ans = [arr[closestIdx]]
        l = closestIdx-1
        r = closestIdx+1
        while len(ans)<k:
            if l<0:
                ans.append(arr[r])
                r+=1
                continue
            if r>=len(arr):
                ans.append(arr[l])
                l-=1
                continue
            if abs(arr[l]-x)<=abs(arr[r]-x):
                ans.append(arr[l])
                l-=1
            else:
                ans.append(arr[r])
                r+=1
        return sorted(ans)