class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        slow = 0
        fast = 0

        for i in range(len(nums)):
            if nums[fast] == 0:
                fast+=1
            else:
                nums[fast],nums[slow]=nums[slow],nums[fast]
                fast+=1
                slow+=1
                        
            




            

            
        