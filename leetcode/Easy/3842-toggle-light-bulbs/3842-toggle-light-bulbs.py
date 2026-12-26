class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bc = Counter(bulbs)
        return sorted([x for x in bc if bc[x] % 2 == 1])