class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        startend = dict()
        for i in range(len(s)):
            if s[i] not in startend:
                startend[s[i]] = [i,i]
            else:
                startend[s[i]] = [startend[s[i]][0],i]
        intervals = list(startend.values())
        intervals.sort()
        intervals = self.merge(intervals)
        ans = []
        for interval in intervals:
            ans.append(interval[1]-interval[0]+1)
        return ans

    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        def intersect(intervalA: List[int], intervalB: List[int]) -> bool:
            return max(intervalA[0], intervalB[0])<=min(intervalA[1], intervalB[1])
        def merge(intervalA: List[int], intervalB: List[int]) -> List[int]:
            if not intersect(intervalA, intervalB):
                raise Exception(f"cannot merge {intervalA} and {intervalB}")
            return [min(intervalA[0], intervalB[0]), max(intervalA[1], intervalB[1])]
        ans = []
        intervals.sort()
        prev = None
        for interval in intervals:
            if prev is None:
                prev = interval[:]
                continue
            if intersect(prev, interval):
                prev = merge(prev,interval)
            else:
                ans.append(prev[:])
                prev = interval[:]
        if prev is not None:
            ans.append(prev[:])
        return ans

        
        