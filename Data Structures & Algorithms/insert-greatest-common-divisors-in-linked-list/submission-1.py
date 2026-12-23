# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy, curr = head, head.next

        while curr:
            gcd = math.gcd(curr.val, dummy.val)
            gcd_node = ListNode(gcd)
            dummy.next = gcd_node
            gcd_node.next = curr
            dummy = curr
            curr = curr.next
        
        return head
