from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d = defaultdict(list)
        for string in strs:
            d[tuple(sorted(tuple(string)))].append(string)
        
        return [l for l in d.values()]

