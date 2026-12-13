class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ""
        for idx, ch in enumerate(s):
            if ch.isdecimal():
                ans += chr(ord(s[idx-1]) + int(ch))
            else:
                ans += ch
        return ans