class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        d1 = {}
        a = []

        for i in nums:
            if i in d1:
                d1[i] += 1
            else:
                d1[i] = 1
            
        
        no = len(nums)/3



        for j in d1:
            
            if d1[j] > no:
                a.append(j)
        
        return a

        