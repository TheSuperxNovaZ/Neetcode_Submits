class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = sorted(set(nums))
        max_count = count = 1
        n = len(nums)-1
        for i in range(n):
            if nums[i]+1 == nums[i+1]:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 1
        return max_count


