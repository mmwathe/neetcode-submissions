class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        prefix, postfix = [1] * (len(nums)), [1] * (len(nums))


        for i in range(1, n):
            prefix[i] = prefix[i-1]*nums[i-1]
        
        for i in range(n-2, -1, -1):
            postfix[i] = postfix[i+1]*nums[i+1]
        

        return [x*y for x,y in zip(prefix, postfix)]
        
        