"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        mapping = {}
        while curr:
            mapping[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        while curr:
            copy = mapping[curr]
            copy.next = mapping.get(curr.next)
            copy.random = mapping.get(curr.random)
            copy = copy.next
            curr = curr.next
        
        return mapping.get(head)