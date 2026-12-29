class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        sums = 0
        maxi =nums[0]
        total = 0
        mini = 0
        lsum = 0

        for i in nums:
            lsum += i
            mini = min(mini,lsum)
            if lsum>0:
                lsum = 0
            total += i 
            sums+=i
            maxi = max(sums,maxi)
            if sums<0:
                sums = 0
        

        if(maxi<0):
            return maxi
        else:
            return max(maxi,total-mini)
                   
        
        