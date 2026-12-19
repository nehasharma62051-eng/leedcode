
# Create Linked List Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def addTwoNumbers(self, l1, l2):

        result = ListNode(0)
        ptr = result
        carry = 0

        while l1 != None or l2 != None or carry != 0:

            total = carry

            if l1 != None:
                total += l1.val
                l1 = l1.next

            if l2 != None:
                total += l2.val
                l2 = l2.next

            carry = total // 10
            digit = total % 10

            ptr.next = ListNode(digit)
            ptr = ptr.next

        return result.next


# Create linked list from Python list
def createList(numbers):
    dummy = ListNode(0)
    current = dummy

    for num in numbers:
        current.next = ListNode(num)
        current = current.next

    return dummy.next


# Print linked list
def printList(head):
    while head != None:
        print(head.val, end=" ")
        head = head.next


# Input
l1 = createList([2, 4, 3])
l2 = createList([5, 6, 4])

# Solution
obj = Solution()
answer = obj.addTwoNumbers(l1, l2)

# Output
print("Answer:")
printList(answer)
