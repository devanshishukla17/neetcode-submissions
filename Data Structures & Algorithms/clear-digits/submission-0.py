class Solution:
    def clearDigits(self, s: str) -> str:
        chars = list(s)
        w = 0
        for r in range(len(chars)):
            if chars[r].isdigit():
                w -= 1
            else:
                chars[w] = chars[r]
                w += 1
        return "".join(chars[:w])