class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted([int(x) for x in set(s) if x.isdigit()], reverse=True)
        return digits[1] if len(digits) >= 2 else -1