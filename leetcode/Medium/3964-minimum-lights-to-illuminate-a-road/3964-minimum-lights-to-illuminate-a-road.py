class Solution:
    def minLights(self, lights: list[int]) -> int:
        a = [v and v + 1 for v in lights]
        for i in range(1, len(a)):
            a[i] = max(a[i], a[i-1] - 1)
            a[~i] = max(a[~i], a[-i] - 1)
        return -sum(
            len(g) // -3
            for k, [*g] in groupby(a, bool)
            if not k
        )