"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""


class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        if not head:
            return None
        curr = head
        while curr:
            new_node = Node(curr.val, curr.next, None)
            curr.next = new_node
            curr = curr.next.next
        
        curr = head
        while curr:
            if curr.next:
                if curr.random:
                    curr.next.random = curr.random.next
                curr = curr.next.next

        l1 = head
        newhead = head.next

        while l1:
            l2 = l1.next
            l1.next = l2.next
            if l2.next:
                l2.next = l2.next.next 
            l1 = l1.next
            
        return newhead
        