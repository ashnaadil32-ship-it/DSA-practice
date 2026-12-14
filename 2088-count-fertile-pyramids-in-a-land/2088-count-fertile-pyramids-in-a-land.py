from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_upright(mat: List[List[int]]) -> int:
            rows, cols = len(mat), len(mat[0])
            dp = [[0] * cols for _ in range(rows)]
            total = 0

            for r in range(rows - 1, -1, -1):
                for c in range(cols):
                    if mat[r][c] == 0:
                        continue
                    if r + 1 < rows and c - 1 >= 0 and c + 1 < cols:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1],
                        )
                    else:
                        dp[r][c] = 1

                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        return count_upright(grid) + count_upright(grid[::-1])