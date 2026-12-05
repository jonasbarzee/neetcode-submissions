class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if k >= len(s) - 1:
            return len(s)

        l = 0
        best = 0
        maxfreq = 0
        counts = {}
        for r in range(len(s)):   
            counts[s[r]] = 1 + counts.get(s[r], 0)
            maxfreq = max(maxfreq, counts[s[r]])

            while ((r - l + 1) - maxfreq) > k:
                counts[s[l]] -= 1
                l += 1
            best = max(best, (r - l + 1))
        return best