class Solution:
    def solve(self,r1,c1,r2,c2,grid,dp):
        n=len(grid)
        if r1==n or r2==n or c1==n or c2==n:
            return float("-inf")
        if (r1==n-1 and c1==n-1) or (r2==n-1 and c2==n-1):
            return grid[n-1][n-1]
        if (grid[r1][c1] == -1) or (grid[r2][c2] == -1):
            return float("-inf")
        if dp[r1][c1][r2][c2]!=-1:
            return  dp[r1][c1][r2][c2]
        cherries=0
        if r1==r2 and c2==c1:
            cherries=grid[r1][c1]
        else:
            cherries=grid[r1][c1]+grid[r2][c2]
        bothdown=self.solve(r1+1, c1, r2+1, c2,grid,dp)
        bothright=self.solve(r1, c1+1, r2, c2+1,grid,dp)
        downright=self.solve(r1+1, c1, r2, c2+1,grid,dp)
        rightdown=self.solve(r1, c1+1, r2+1, c2,grid,dp)
        dp[r1][c1][r2][c2]=cherries+max(bothdown,bothright,downright,rightdown)
        return cherries+max(bothdown,bothright,downright,rightdown)
       
        
    def cherryPickup(self, grid: list[list[int]]) -> int:
        n=len(grid)
        if grid[0][0]==-1 or grid[n-1][n-1]==-1:
            return 0
        prev=[None]*n
        for i in range(n):
            curr=[None]*n
            for j in range(n):
                if i==0 and j==0 :
                    curr[j]=True
                elif grid[i][j]==-1:
                    curr[j]=False
                else: 
                    up=False
                    left=False
                    if i>0:
                        up= prev[j]
                    if j>0:
                        left=curr[j-1]
                    curr[j]=up or left
            prev=curr
        if not prev[n-1]:
            return 0
        dp=[[[[-1]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]    
        return max(0,self.solve(0,0,0,0,grid,dp))
        

        