class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if len(s) < 2:
            return len(s)

        l, r = 0, 1
        max_len = 1
        seen = set()
        seen.add(s[l])

        while(r < len(s) and l <= r):
            while s[r] in seen: 
                seen.remove(s[l])
                l+=1
                
            seen.add(s[r])
            max_len = max(max_len, r-l+1)
            r+=1
        
        return max_len
                
