from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if k >= len(s) - 1:
            return len(s)

        l = 0
        best = 0
        counts = Counter()
        for r in range(len(s)):   
            # add to our counters
            counts[s[r]] += 1

            # if we have more letters to replace than replacements (k)
            # shrink our window by one
            substr_len = r - l + 1
            if (substr_len - counts.most_common(1)[0][1]) > k:
                counts[s[l]] -= 1
                l += 1
            # else we want to update best
            else:
                best = max(best, substr_len)
        return best

