class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        place = defaultdict(int)  # place[c]: where c stands in sub, as bits
        for j, c in enumerate(sub):
            place[c] |= 1 << j
        fits = place.copy()  # fits[ch]: the places of sub where ch is accepted
        for old, new in mappings:
            fits[new] |= place[old]

        state, last = 0, 1 << len(sub) - 1
        for ch in s:
            state = (state << 1 | 1) & fits[ch]  # bit j: the last j + 1 characters of s fit the first j + 1 of sub
            if state & last:
                return True
        return False