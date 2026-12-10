class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {val: idx for idx, val in enumerate(nums)}
        for old, new in operations:
            pos[new] = pos[old]
            del pos[old]
        ans = [0]*len(nums)
        for key, val in pos.items():
            ans[val] = key
        return ans