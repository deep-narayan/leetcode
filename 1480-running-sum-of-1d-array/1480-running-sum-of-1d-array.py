class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        newlist = [0]*len(nums)
        newlist[0] = nums[0]
        for i in range(1,len(nums)):
            newlist[i] = newlist[i-1]+nums[i]

        return newlist
        