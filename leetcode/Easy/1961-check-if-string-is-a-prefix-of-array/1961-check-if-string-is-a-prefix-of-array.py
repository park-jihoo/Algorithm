class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        cur = ""
        for word in words:
            cur += word
            if s == cur:
                return True
        return False