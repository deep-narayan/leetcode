class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        can = None
        count = 0

        for i in nums:
            if count == 0:
                can = i
            
            if can == i:
                count += 1
            else:
                count -= 1
            
        return can
        