class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        dp = [[-1 for _ in range(len(grid[0]))] for _ in range(len(grid))]
        dp[0][0]=grid[0][0]
        def helper(x,y):
            if x<0 or y<0:
                return 100000000
            if dp[x][y]!=-1:
                return dp[x][y]
            dp[x][y] = grid[x][y]+min(helper(x-1,y), helper(x,y-1))
            return dp[x][y]
        return helper(len(grid)-1, len(grid[0])-1)