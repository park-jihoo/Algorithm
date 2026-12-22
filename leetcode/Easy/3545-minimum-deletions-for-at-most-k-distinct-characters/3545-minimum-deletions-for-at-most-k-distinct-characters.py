class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        return len(s) - sum(x[1] for x in c.most_common(k))