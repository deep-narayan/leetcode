class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        di = list(s)

        
        for i in t:
            if i in di:
                di.remove(i)
            else:
                return False
        
        if len(di)==0:
            return True
