# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        a1 = ""
        a2 = ""
        l3 = ListNode()
        
        l1v = l1
        l2v = l2
        while l1v:
            a1+=(str(l1v.val))
            l1v = l1v.next

        while l2v:
            a2+=(str(l2v.val))
            l2v = l2v.next

        num1 = int(a1[-1::-1])
        num2 = int(a2[-1::-1])

        su = num1 + num2
        newsu = str(su)[-1::-1]

        l3.val = int(newsu[0])
        current = l3 
        for i in range(1,len(newsu)):
            current.next = ListNode(int(newsu[i]))
            current = current.next
        

        return l3

        


        