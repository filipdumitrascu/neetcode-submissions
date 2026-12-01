"""Abordari:

- DFS din orice celula pamant nevizitata (nemarcata in alta insula)

- BFS din orice celula pamant nevizitata (nemarcata in alta insula)

- Consider orice celula pamant ca fiind insula si fasc DSU
pentru a uni celulele vecine in aceeasi insula
"""


import collections


class DSU:
    def __init__(self, n: int) -> None:
        self.parent = [i for i in range(n + 1)]
        self.size = [1] * (n + 1)

    def find(self, node: int) -> int:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, u: int, v: int) -> bool:
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return False

        if self.size[pu] >= self.size[pv]:
            self.size[pu] += self.size[pv]
            self.parent[pv] = pu
        else:
            self.size[pv] += self.size[pu]
            self.parent[pu] = pv
        return True

    def get_size(self, node: int) -> int:
        parent = self.find(node)
        return self.size[parent]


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
        # rows = len(grid)
        # cols = len(grid[0])
        # directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        # def bfs(r: int, c: int) -> int:
        #     q = collections.deque([(r, c)])
        #     grid[r][c] = 0
        #     area = 1

        #     while q:
        #         row, col = q.popleft()
        #         for dr, dc in directions:
        #             new_row, new_col = row + dr, col + dc

        #             if (new_row < 0 or new_col < 0 or
        #                 new_row >= rows or new_col >= cols or
        #                 grid[new_row][new_col] == 0
        #             ):
        #                 continue

        #             q.append((new_row, new_col))
        #             grid[new_row][new_col] = 0
        #             area += 1

        #     return area

        # max_area = 0
        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 1:
        #             area = bfs(r, c)
        #             max_area = max(max_area, area)

        # return max_area


        """DSU

        T = O(rows * cols), S = O(rows * cols)
        """
        rows = len(grid)
        cols = len(grid[0])
        dsu = DSU(rows * cols)

        def node_index(r: int, c: int) -> int:
            return r * cols + c

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        max_area = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    continue

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (nr < 0 or nr >= rows or nc < 0 or
                        nc >= cols or grid[nr][nc] == 0
                    ):
                        continue

                    dsu.union(node_index(r, c), node_index(nr, nc))

                max_area = max(max_area, dsu.get_size(node_index(r, c)))

        return max_area
