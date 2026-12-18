from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        total_cost = prefix_cost[n]
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            best = float("inf")
            k_suffix_cost = k * (total_cost - prefix_cost[i])
            for j in range(i, n):
                sub_cost = prefix_nums[j + 1] * (prefix_cost[j + 1] - prefix_cost[i])
                cand = sub_cost + k_suffix_cost + dp[j + 1]
                if cand < best:
                    best = cand
            dp[i] = best

        return dp[0]