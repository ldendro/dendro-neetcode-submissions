# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = head
        dummy.next = curr
        while curr.next:
            newNode = ListNode(math.gcd(curr.val, curr.next.val))
            nxt = curr.next
            curr.next = newNode
            newNode.next = nxt
            curr = nxt
        return dummy.next