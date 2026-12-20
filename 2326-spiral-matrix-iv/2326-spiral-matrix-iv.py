# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def spiralMatrix(self, m: int, n: int, head: ListNode | None) -> list[list[int]]:

        matrix = [[-1] * n for _ in range(m)]

        top = 0
        bottom = m - 1
        left = 0
        right = n - 1

        while head:

            # Left to Right
            for i in range(left, right + 1):
                if not head:
                    return matrix
                matrix[top][i] = head.val
                head = head.next
            top += 1

            # Top to Bottom
            for i in range(top, bottom + 1):
                if not head:
                    return matrix
                matrix[i][right] = head.val
                head = head.next
            right -= 1

            # Right to Left
            for i in range(right, left - 1, -1):
                if not head:
                    return matrix
                matrix[bottom][i] = head.val
                head = head.next
            bottom -= 1

            # Bottom to Top
            for i in range(bottom, top - 1, -1):
                if not head:
                    return matrix
                matrix[i][left] = head.val
                head = head.next
            left += 1

        return matrix
