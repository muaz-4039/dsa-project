class Solution(object):
    def equalPairs(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n = len(grid)
        rows = {}

        for row in grid:
            key = tuple(row)
            rows[key] = rows.get(key, 0) + 1

        count = 0
        for c in range(n):
            column = []
            for r in range(n):
                column.append(grid[r][c])
            count += rows.get(tuple(column), 0)

        return count