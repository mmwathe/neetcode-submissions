from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freqs = defaultdict(int)
        for num in nums:
            freqs[num]+=1
        
        bucket_freqs = [[] for i in range(len(nums)+1)]

        for x,y in freqs.items():
            bucket_freqs[y].append(x)


        result = []

        for bucket in bucket_freqs[::-1]:
            while len(result) < k and bucket:
                x = bucket.pop()
                result.append(x)
        
        return result
