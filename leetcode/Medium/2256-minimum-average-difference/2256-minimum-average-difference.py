class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n, total = len(nums), sum(nums)
        left, best, ans = 0, inf, 0
        for i, x in enumerate(nums):
            left += x
            diff = abs(left // (i + 1) - (total - left) // max(n - i - 1, 1))  # nothing on the right: 0 // 1 = 0
            if diff < best:
                best, ans = diff, i
        return ans