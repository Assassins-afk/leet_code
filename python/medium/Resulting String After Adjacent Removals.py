class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            ci = ord(c) - ord('a')
            if not stack or ((ci + 1) % 26 != stack[-1] and (ci - 1) % 26 != stack[-1]):
                stack.append(ci)
            else:
                stack.pop()

        return "".join(chr(ci + ord('a')) for ci in stack)