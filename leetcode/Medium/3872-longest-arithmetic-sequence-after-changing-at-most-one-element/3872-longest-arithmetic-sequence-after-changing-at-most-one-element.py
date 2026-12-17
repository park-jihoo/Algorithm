class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        d = [nan, *(b - a for a, b in pairwise(nums)), nan]  # sentinels
        m = len(d)

        left, right = [1] * m, [1] * m
        for j in range(1, m):
            if d[j] == d[j - 1]:
                left[j] = left[j - 1] + 1
        for j in range(m - 2, -1, -1):
            if d[j] == d[j + 1]:
                right[j] = right[j + 1] + 1

        ans = max(left) + 1  # a run and one free difference
        for j in range(1, m - 2):
            s = d[j] + d[j + 1]  # j replaced: both difs become s / 2
            l = left[j - 1] if 2 * d[j - 1] == s else 0
            r = right[j + 2] if 2 * d[j + 2] == s else 0
            ans = max(ans, l + 2 + r)

        return min(ans, len(nums) - 1) + 1