from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        result: List[List[int]] = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    # Find bottom-right boundary of this rectangular group
                    end_r = r
                    while end_r + 1 < rows and land[end_r + 1][c] == 1:
                        end_r += 1

                    end_c = c
                    while end_c + 1 < cols and land[r][end_c + 1] == 1:
                        end_c += 1

                    # Mark the entire rectangle as visited
                    for i in range(r, end_r + 1):
                        for j in range(c, end_c + 1):
                            land[i][j] = 0

                    result.append([r, c, end_r, end_c])

        return result