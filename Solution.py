#we used dfs for this problem
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        print(ROW, COL)
        island = 0
        direction = [(1,0), (0,1), (-1, 0), (0, -1)]

        def dfs(r, c):
            if(r >= ROW or c >= COL or r < 0 or c < 0 or grid[r][c] == "0"):
                return
            grid[r][c] = "0"

            for dr, dc in direction:
                dfs(r + dr, c + dc)



        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == "1":
                    island += 1
                    dfs(r, c)

        return island

'''
Names:
Fuad Rabbi
Mohammed Islam
elham Mahmud
'''


'''


200. Number of Islands
Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

 

Example 1:

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
Example 2:

Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
'''
