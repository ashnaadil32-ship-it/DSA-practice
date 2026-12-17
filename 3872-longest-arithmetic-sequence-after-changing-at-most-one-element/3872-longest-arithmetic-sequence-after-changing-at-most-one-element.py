from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(max(left), max(right))

        for i in range(n):
            # Extend from left subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Extend from right subarray starting at i + 1
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Bridge i - 1 and i + 1 through a modified nums[i]
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                diff = (nums[i + 1] - nums[i - 1]) // 2
                length = 3

                if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == diff:
                    length += left[i - 1] - 1

                if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                    length += right[i + 1] - 1

                ans = max(ans, length)

        return ans