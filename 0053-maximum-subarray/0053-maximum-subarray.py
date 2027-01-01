class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        sums = 0
        maxi = nums[0]

        for i in nums:
            sums += i
            maxi = max(maxi,sums)

            if sums<0:
                sums = 0

        return maxi
        