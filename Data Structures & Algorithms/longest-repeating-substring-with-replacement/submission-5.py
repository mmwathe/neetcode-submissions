from collections import defaultdict 
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        length = l = max_f = 0
        count = defaultdict(int)
        
        for r in range(len(s)):
            count[s[r]]+=1
            max_f = max(max_f, count[s[r]])

            while(r-l+1)-max_f > k:
                count[s[l]]-=1
                l+=1
            
            length = max(length, r-l+1)

        
        return length    
            

          





