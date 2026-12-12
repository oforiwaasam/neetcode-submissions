# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        curr, arr = head, []

        while curr:
            arr.append(curr)
            curr = curr.next

        l, r = 0, len(arr) - 1

        new_head, cur = arr[0], ListNode()

        while l <= r:
            left_node, right_node = arr[l], arr[r]
            if l != r:
                cur.next = left_node
                left_node.next = right_node
                cur = right_node
            else:
                cur.next = left_node
                cur = left_node
            l += 1
            r -= 1
        cur.next = None

        head = new_head
