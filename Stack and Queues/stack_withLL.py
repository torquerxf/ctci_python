class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self._size = 0
    
    def push(self, item):
        """Adds an item to the top of the stack."""
        node = Node(item)
        if self.top:
            node.next = self.top
        self.top = node
        self._size += 1

    def pop(self):
        """Removes and returns the item from the top of the stack."""
        if self.is_empty():
            return 'empty stack'
        popped_data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return popped_data
    
    def peek(self):
        """Returns the item at the top of the stack without removing it."""
        if self.is_empty():
            return 'empty stack'
        return self.top.data

    def is_empty(self):
        """Checks if the stack is empty."""
        return self.top is None
    
    def size(self):
        """Returns the number of items in the stack."""
        return self._size
    
# Example Usage:
my_linked_stack = Stack()
my_linked_stack.push('A')
my_linked_stack.push('B')
print(f"Stack size: {my_linked_stack.size()}")  # Output: Stack size: 2
print(f"Top element: {my_linked_stack.peek()}") # Output: Top element: B
print(f"Popped element: {my_linked_stack.pop()}") # Output: Popped element: B