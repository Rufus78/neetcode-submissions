"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head):
        old_to_new = {}

        # Step 1: Create a copy of every node
        current = head

        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        # Step 2: Connect next and random pointers
        current = head

        while current:
            copy_node = old_to_new[current]

            if current.next:
                copy_node.next = old_to_new[current.next]

            if current.random:
                copy_node.random = old_to_new[current.random]

            current = current.next

        return old_to_new[head] if head else None
        