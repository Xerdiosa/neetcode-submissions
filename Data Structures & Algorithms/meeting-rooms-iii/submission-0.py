class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        import heapq
        roomCounter = [0 for i in range(n)]
        availrooms = []
        for i in range(n):
            heapq.heappush(availrooms, (0, i))
        
        meetingsTransformed = []
        for meeting in meetings:
            meetingsTransformed.append((meeting[0], meeting[1]-meeting[0]))
        meetingsTransformed.sort()
        for meeting in meetingsTransformed:
            while availrooms[0][0]<meeting[0]:
                availroom = heapq.heappop(availrooms)
                heapq.heappush(availrooms, (meeting[0], availroom[1]))
            availroom = heapq.heappop(availrooms)
            heapq.heappush(availrooms, (availroom[0]+meeting[1],availroom[1]))
            roomCounter[availroom[1]]+=1
        ansIdx = 0
        ansMax = roomCounter[0]
        for i, counter in enumerate(roomCounter[1:]):
            if counter > ansMax:
                ansMax = counter
                ansIdx = i+1
        return ansIdx