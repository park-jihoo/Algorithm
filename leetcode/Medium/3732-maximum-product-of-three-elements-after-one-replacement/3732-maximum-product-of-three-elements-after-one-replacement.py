class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a1, a2 = heapq.nlargest(2, map(abs, nums))
        return abs(a1 * a2) * (10**5)