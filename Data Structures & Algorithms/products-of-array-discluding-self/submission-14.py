class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
       prefix = postfix = 1
       n = len(nums)
       result = []
       for i in range(n):
        result.append(prefix)
        prefix *= nums[i]
       for i in range(n-1,-1,-1):
        result[i]*= postfix
        postfix *= nums[i]
       return result
