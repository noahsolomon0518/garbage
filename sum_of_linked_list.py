from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def addTwoNumbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    cur_l1 = l1
    cur_l2 = l2
    
    
    

    initial_node = ListNode()
    cur_sum = initial_node
    carry = 0
    while cur_l1 or cur_l2 :
        if not cur_l1:
            cur_l1 = ListNode()
        if not cur_l2:
            cur_l2 = ListNode()
            
            
            
        s = cur_l1.val + cur_l2.val + carry
        carry = 0
        s_str = str(s)
        if len(s_str) == 2:
            s = int(s_str[1])       # Sum is ones place
            carry = int(s_str[0])   # Carry is tens place
        else:
            s = int(s_str)
            
        

        
        # Only create cur sum next node if there will exist one 
        if(cur_l1.next or cur_l2.next):
            next_sum_node = ListNode()
            cur_sum.next = next_sum_node
            cur_sum = cur_sum.next
            
        # Iterate to next nodes
        cur_l1 = cur_l1.next
        cur_l2 = cur_l2.next

    # Otherwise will break while loop and now check if there is a carry
    if(carry):
        cur_sum.next = ListNode(carry)
    print(initial_node.val, " fsddfgsdf")
        
    return initial_node
            


if __name__ == "__main__":
    l1 = ListNode(5)
    l2 = ListNode(3)
    l2.next = ListNode(8)
    l2.next.next = ListNode(3)
    addTwoNumbers(l1, l2)