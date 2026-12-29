class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        nodes = [(1 << v, pre[v], score[v]) for v in range(n)]
        f = [-1] * (1 << n)
        f[0] = 0
        for s, profit in enumerate(f):
            if profit == -1:
                continue
            pos = s.bit_count() + 1
            for bit, need, val in nodes:
                if s & bit or s & need != need:
                    continue
                t = s | bit
                candidate = profit + pos * val
                if candidate > f[t]:
                    f[t] = candidate
        return f[-1]