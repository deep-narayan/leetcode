class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        l = 0
        m = 0
        h = len(nums)-1

        while(m<=h):
            if nums[m]%2==0:
                nums[l],nums[m]=nums[m],nums[l]
                l+=1
                m+=1
            elif nums[m]%2!=0:
                nums[m],nums[h]=nums[h],nums[m]
                h-=1
            elif nums==0:
                m+=1
        
        return nums
        