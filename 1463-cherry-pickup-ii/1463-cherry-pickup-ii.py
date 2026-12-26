class Solution:
    
    def cherryPickup(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        dp=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i==j:
                    dp[i][j]=grid[m-1][i]
                else:
                    dp[i][j]=grid[m-1][i]+grid[m-1][j]
        
        for r in range(m-2,-1,-1):
            curr=[[0]*n for _ in range(n)]
            for c1 in range(n):
                for c2 in range(n):
                    maxi=0
                    for i in range(-1,2):
                        for j in range(-1,2):
                            value=0
                            if c1==c2:
                                value=grid[r][c1]
                            else:
                                value=grid[r][c1]+grid[r][c2]
                            if c1+i>=0 and c2+j>=0 and c1+i<n and c2+j<n:
                                value+=dp[c1+i][c2+j]
                            else:
                                value+=float("-inf")
                            maxi=max(maxi,value)
                    curr[c1][c2]=maxi
            dp=curr
        return dp[0][n-1]

        