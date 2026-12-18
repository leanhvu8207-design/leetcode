# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head
        if curr == None:
            return prev
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev
if __name__ == "__main__":
    head = ListNode(1, ListNode(2, ListNode(3)))
    res = Solution().reverseList(head)
    out = []
    while res:
        out.append(res.val)
        res = res.next
    print(out)