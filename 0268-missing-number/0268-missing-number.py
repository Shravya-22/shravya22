class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        total_sum = n*(n+1)//2
        actual_sum = sum(nums)
        missing = total_sum-actual_sum
        return missing
        """
        :type nums: List[int]
        :rtype: int
        """
        