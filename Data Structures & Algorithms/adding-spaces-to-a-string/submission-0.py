class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        ans = []
        j = 0
        for i, ch in enumerate(s):
            if j < len(spaces) and spaces[j] == i:
                ans.append(" ")
                j += 1
            ans.append(ch)
        return "".join(ans)