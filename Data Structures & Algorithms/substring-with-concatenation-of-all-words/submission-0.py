class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        wordLen = len(words[0])
        need = Counter(words)
        res = []
        for offset in range(wordLen):
            left = offset
            seen = defaultdict(int)
            count = 0
            for right in range(offset, len(s) - wordLen + 1, wordLen):
                word = s[right : right + wordLen]
                if word not in need:
                    seen.clear()
                    count = 0
                    left = right + wordLen
                    continue
                seen[word] += 1
                count += 1
                while seen[word] > need[word]:
                    seen[s[left : left + wordLen]] -= 1
                    count -= 1
                    left += wordLen
                if count == len(words):
                    res.append(left)
                    seen[s[left : left + wordLen]] -= 1
                    count -= 1
                    left += wordLen
        return res
