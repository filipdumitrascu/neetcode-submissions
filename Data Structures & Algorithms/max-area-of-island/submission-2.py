"""Abordari:

- DFS din orice celula pamant nevizitata (nemarcata in alta insula)

- BFS din orice celula pamant nevizitata (nemarcata in alta insula)

- Consider orice celula pamant ca fiind insula si fasc DSU
pentru a uni celulele vecine in aceeasi insula
"""


import collections


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        """DFS

        T = O(rows * cols), S = O(rows * cols)
        """
        # rows = len(grid)
        # cols = len(grid[0])
        # directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        # def dfs(r: int, c: int) -> int:
        #     if (r < 0 or r >= rows or c < 0 or
        #         c >= cols or grid[r][c] == 0):
        #         return 0

        #     area = 1
        #     grid[r][c] = 0
        #     for dr, dc in directions:
        #         area += dfs(r + dr, c + dc)

        #     return area

        # max_area = 0
        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 1:
        #             area = dfs(r, c)
        #             max_area = max(max_area, area)

        # return max_area


        """BFS

        T = O(rows * cols), S = O(rows * cols)
        """
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        def bfs(r: int, c: int) -> int:
            q = collections.deque([(r, c)])
            grid[r][c] = 0
            area = 1

            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc

                    if (new_row < 0 or new_col < 0 or
                        new_row >= rows or new_col >= cols or
                        grid[new_row][new_col] == 0
                    ):
                        continue

                    q.append((new_row, new_col))
                    grid[new_row][new_col] = 0
                    area += 1

            return area

        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = bfs(r, c)
                    max_area = max(max_area, area)

        return max_area