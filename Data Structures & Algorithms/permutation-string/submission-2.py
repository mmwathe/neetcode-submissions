class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_freq = [0]*26

        for c in s1:
            s1_freq[ord(c)-ord('a')]+=1

        l = 0 
        r = len(s1)

        curr_freq = [0]*26

        for i in range(l, r):
            curr_freq[ord(s2[i])-ord('a')]+=1

        while(l < len(s2)-len(s1)):
            if curr_freq == s1_freq:
                return True
            curr_freq[ord(s2[l])-ord('a')]-=1
            l+=1
            curr_freq[ord(s2[r])-ord('a')]+=1
            r+=1

        
        return curr_freq == s1_freq