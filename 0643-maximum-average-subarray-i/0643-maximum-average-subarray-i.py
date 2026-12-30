class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        win = sum(nums[:k])
        maxi = win

        print(win)

        for i in range(k,len(nums)):
            win = win - nums[i-k] + nums[i] 
            
            maxi = max(maxi,win)
            

        return maxi/k


        