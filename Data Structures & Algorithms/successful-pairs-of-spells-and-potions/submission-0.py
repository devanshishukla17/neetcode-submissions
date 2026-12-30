from bisect import bisect_left
class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        n = len(potions)
        return [n - bisect_left(potions, (success + spl - 1) // spl)for spl in spells]