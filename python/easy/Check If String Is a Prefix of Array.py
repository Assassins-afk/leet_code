class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        curr = []
        lc = 0
        for w in words:
            curr += [w]
            lc += len(w)
            if lc == n:
                if ''.join(curr) == s: return True
                return False
        return False