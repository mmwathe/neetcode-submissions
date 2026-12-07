from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d = defaultdict(list)
        for string in strs:
            freq_list = [0] * 26
            for c in string:
                freq_list[ord(c)-ord('a')]+=1
            
            d[tuple(freq_list)].append(string)
        
        return [l for l in d.values()]

