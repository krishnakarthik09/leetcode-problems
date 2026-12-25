class Solution:
    def solve(self,r,c1,c2,grid,dp):
        if c1<0 or c2<0 or c1>=len(grid[0]) or c2>=len(grid[0]):
            return float("-inf")
        if r==len(grid)-1:
            if c1==c2:
                return grid[r][c1]
            else:
                return grid[r][c1]+grid[r][c2]
        if dp[r][c1][c2]!=-1:
            return dp[r][c1][c2]
        maxi=0
        for i in range(-1,2):
            for j in range(-1,2):
                if c1==c2:
                    maxi=max(maxi,grid[r][c1]+self.solve(r+1,c1+i,c2+j,grid,dp))
                else:
                    maxi=max(maxi,grid[r][c1]+grid[r][c2]+self.solve(r+1,c1+i,c2+j,grid,dp))
        dp[r][c1][c2]=maxi
        return maxi
    def cherryPickup(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        dp=[[[-1]*n for _ in range(n)] for _ in range(m)]
        return self.solve(0,0,n-1,grid,dp)
        