class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        n = self.head
        while n.next:
            n = n.next
        n.next = new_node
    
    def display(self):
        n = self.head
        while n:
            print(n.data,'->', end='', sep='')
            n = n.next
        print('\n')
    
    def delete(self, d):
        n = self.head
        if n.data == d:
            self.head = self.head.next
            return
        
        while n.next:
            if n.next.data == d:
                n.next = n.next.next
                return
            n = n.next
        
        return
    
    # Write a code to remove duplicates from an unsorted linked list.
    # FOLLOW UP
    # How would you solve this problem if a temporary buffer is not allowed?
    def remove_dups(self):
        # App. - store count in a dictionary and then iterate through the list and remove those nodes who have more than 1 count
        mydict = {}
        n = self.head
        while n:
            mydict[n.data] = 1 + mydict.get(n.data, 0)
            n = n.next
        
        n = self.head
        while n.next:
            if mydict[n.next.data] > 1:
                if n == self.head:
                    self.head = n.next
                    n = n.next
                    continue
                n.next = n.next.next
            else:
                n = n.next
    
    def k_to_last(self, k):
        # App. - the p2 pointer first goes till kth length and then p1 & p2 go together till p2 reaches end
        # TC - O(n) SC - O(1)
        p1 = p2 = self.head
        count = 0
        while p2.next:
            if count+1 == k:
                p1 = p1.next
                p2 = p2.next
            else:
                count += 1
                p2 = p2.next
        while p1:
            print(p1.data, '->', end='', sep='')
            p1 = p1.next
        print('\n')
    
    # Implement an algorithm to delete a node in the middle (i.e. any node but the first and last node, not necessarily the exact middle) of a singly linkedlist, given only access to that node.
    # EXAMPLE
    # Input: the node c from the linked list a->b->c->d->e->f
    # Result: nothing is returned, but the new linked list looks like a->b->d->e->f
    def delete_mid(self, c):
        # App. - copy the data from the next node to current node and then delete the next node, this approach won't work for the last node!
        if c == None or c.next == None:
            return False
        c.data = c.next.data
        c.next = c.next.next
        return True
    
    # Write a code to partition a linked list around a value x, such that all nodes less than x come before all nodes greater than or equal to x. If x is contained within the list, the values of x only need to be after the elements less than x (see below). The partition element x can appear anywhere in the "right partition"; it does not need to appear between the left and right partitions.
    # EXAMPLE
    # Input: 3->5->8->5->10->2->1 [partition=5]
    # Output: 3->1->2->10->5->5->8
    def partition(self, x):
        less = LinkedList()
        more = LinkedList()
        n = self.head
        while n:
            if n.data < x:
                less.append(n.data)
            else:
                more.append(n.data)
            n = n.next
        
        if less.head == None:
            return more.head

        end = less.head
        while end.next:
            end = end.next
        end.next = more.head
        return less.head
    
    # Given two singly linked list, determine if the two lists intersect. Return the intersecting node. Note that the intersection is defined based on reference, not value. That is, if the kth node of the first linked list is the exact same node (by reference) as the jth node of the second linked list, then they are intersecting.
    def intersection(l1, l2):
        # App. - check every possible (k, j) combination using two loops.
        # TC - O(mn) SC - O(1)
        # m = l1.head
        # while m:
        #     n = l2.head
        #     while n:
        #         if m == n:
        #             return m
        #         n = n.next
        #     m = m.next
        # return None

        # App. - chop off the difference in length of two lls, and traverse together till you find the intersection
        # TC - O(m+n) SC - O(1)
        def length(n):
            count = 0
            while n:
                count += 1
                n = n.next
            return count

        len1, len2 = length(l1), length(l2)
        p1, p2 = l1.head, l2.head

        if len1 > len2:
            for _ in range(len1-len2):
                p1 = p1.head
        else:
            for _ in range(len2-len1):
                p2 = p2.head
        
        while p1 and p2:
            if p1 == p2:
                return p1
            p1, p2 = p1.next, p2.next
        return None
    
    # Give a circular linked list, implement an algorithm that returns the node at the beginning of the loop.
    # DEFINITION
    # Circular linked list: A (corrupt) linked list in which a node's next pointer points to an earlier node, so as to make a loop in the linked list.
    # EXAMPLE
    # Input: A-B-C-D-D-E-C (the same C as earlier)
    # Output: C
    def circular(c):
        # App. - to use a hashmap with keys as the nodes and value as the count, if we reach a node whose count is 1 it means it's a loop
        # TC - O(n) SC - O(n)
        # count = {}
        # n = c.head
        # # assuming we always get a circular linked list
        # while n:
        #     count[n] = 1 + count.get(n, 0)
        #     if count[n] > 1:
        #         # we have the node
        #         return n
        #     n = n.next

        # App. - we can just use a set
        # TC - O(n) SC - O(n)
        # n = c.head
        # visited = set()
        # while n:
        #     if n in visited:
        #         return n
        #     visited.add(n)
        #     n = n.next
        # return None

        # FLOYD'S
        # App. - using two pointers fast and slow, we move one fast pointer 2 nodes at a time and slow 1 node at a time. Let's say that the start of the loop is k nodes from the head. If fast has reached the start that is k from the head, and moves further k nodes away, the slow would be at the start of the loop. They would collide at loopsize - k steps. When they collide we move the slow at the head. Now, both the fast and slow are k nodes away from the start of the loop. We move both the pointer one step at a time. And the pointers collide at the start of the loop.
        fast = slow = c.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        else:
            return None
        
        slow = c.head
        while slow != fast:
            slow = slow.next
            fast = fast.next
        return slow

mylist = LinkedList()
mylist.append(3)
mylist.append(5)
mylist.append(8)
mylist.append(5)
myNode = mylist.head
while myNode.next:
    myNode = myNode.next
mylist.append(10)
mylist.append(2)
mylist.append(1)
tail = mylist.head
while tail.next:
    tail = tail.next
tail.next = myNode
# mylist.display()
# mylist.k_to_last(4)
# head = mylist.partition(5)
# while head:
#     print(head.data, '->', end='', sep='')
#     head = head.next
hello = LinkedList.circular(mylist)
print(hello.data)