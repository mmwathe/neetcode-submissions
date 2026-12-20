from collections import defaultdict
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result =[]
        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i-1]:
                continue

            target = -num
            if i < len(nums)-2:
                j = i+1
                k = len(nums)-1
                print(i, j, k)
                while(j < k):
                    curr_sum = nums[j]+nums[k]
                    if target == curr_sum:
                        result.append([num, nums[j], nums[k]])               
                        k-=1
                        while(k >= 0 and nums[k] == nums[k+1]):
                            k-=1
                        j+=1
                        while(j < len(nums) and nums[j] == nums[j-1]):
                            j+=1
                    elif target < curr_sum:
                        k-=1
                    else:
                        j+=1


        return result