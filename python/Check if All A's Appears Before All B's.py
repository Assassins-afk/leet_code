class Solution:
    def checkString(self, s: str) -> bool:
        seend = False

        for c in s:
            if c == 'b': seend = True
            elif c == 'a' and seend: return False

        return True