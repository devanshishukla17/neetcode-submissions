class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        r, mask = 0, 1 << 15
        while mask > 0:
            r |= mask
            if r > (num // r):
                r ^= mask
            mask >>= 1
        return r * r == num