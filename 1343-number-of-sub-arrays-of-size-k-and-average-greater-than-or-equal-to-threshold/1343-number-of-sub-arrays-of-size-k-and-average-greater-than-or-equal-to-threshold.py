class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        win = sum(arr[:k])
        count = 0 
        if win/k >= threshold:
            count += 1 

        for i in range(k, len(arr)):

            win = win - arr[i-k] + arr[i]
            if win/k >= threshold:
                count += 1
            
        return count 



            


        