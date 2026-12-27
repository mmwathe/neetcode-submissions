class Solution:
    def trap(self, height: List[int]) -> int:

        if len(height) < 3:
            return 0
            
        prefix_height = [0]*len(height)
        postfix_height = [0]*len(height)


        for i in range(1, len(height)):
            prefix_height[i] = max(height[i-1], prefix_height[i-1])
        
        for i in range(len(height)-2, -1, -1):
            postfix_height[i] = max(height[i+1], postfix_height[i+1])
        
        min_height = [min(x,y) for x,y in zip(prefix_height, postfix_height)]

        water = 0 

        for i in range(len(height)):
            if height[i] < min_height[i]:
                water += min_height[i] - height[i]
        
        return water 
            