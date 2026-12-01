"""Abordari:

- DFS din orice celula pamant nevizitata (nemarcata in alta insula)

- BFS din orice celula pamant nevizitata (nemarcata in alta insula)

- Consider orice celula pamant ca fiind insula si fasc DSU
pentru a uni celulele vecine in aceeasi insula
"""


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        """DFS

        T = O(rows * cols), S = O(rows * cols)
        """
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        def dfs(r: int, c: int) -> int:
            if (r < 0 or r >= rows or c < 0 or
                c >= cols or grid[r][c] == 0):
                return 0

            area = 1
            grid[r][c] = 0
            for dr, dc in directions:
                area += dfs(r + dr, c + dc)

            return area

        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = dfs(r, c)
                    max_area = max(max_area, area)

        return max_area
