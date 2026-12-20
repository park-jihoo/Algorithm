class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n, ans = len(nums), 0
        stack = []
        for r in range(n+1):
            while stack and (r==n or nums[stack[-1]] >= nums[r]):
                m = stack.pop()
                l = -1 if not stack else stack[-1]
                ans -= nums[m] * (m-l)*(r-m)
            stack.append(r)
        stack.clear()
        for r in range(n+1):
            while stack and (r==n or nums[stack[-1]] <= nums[r]):
                m = stack.pop()
                l = -1 if not stack else stack[-1]
                ans += nums[m] * (m-l)*(r-m)
            stack.append(r)
        return ans