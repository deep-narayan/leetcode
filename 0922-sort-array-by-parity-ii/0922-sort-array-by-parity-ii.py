class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        l = len(nums)
        num = [0]*l
        s = 0
        f = 1

        for i in nums:
            if i%2==0:
                num[s]=i
                s+=2
            else:
                num[f]=i
                f+=2
        
        return num


        