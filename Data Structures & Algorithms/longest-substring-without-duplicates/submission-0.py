class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0,0 
        longest = 0
        seen = set()
        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
                longest = max(len(seen), longest)
            else: 
                while s[l] != s[r]:
                    seen.remove(s[l])
                    l += 1
                l += 1
                
            r += 1
        
        return longest


        