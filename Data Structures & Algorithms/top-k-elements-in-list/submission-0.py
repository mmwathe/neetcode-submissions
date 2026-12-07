from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        num_freqs = defaultdict(int)
        for num in nums:
            num_freqs[num]+=1
        

        num_freqs = [(x,y) for x,y in num_freqs.items()]
        num_freqs.sort(key=lambda x:x[1], reverse=True)

        num_freqs = num_freqs[:k]

        return [x[0] for x in num_freqs]