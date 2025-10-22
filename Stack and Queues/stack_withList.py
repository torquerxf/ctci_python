class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Adds item to the top of the stack."""
        self.items.append(item)
    
    def pop(self):
        """Removes and returns item from the top."""
        if not self.is_empty():
            return self.items.pop()
        else:
            return 'stack is empty'
    
    def peek(self):
        """Return the top item."""
        if not self.is_empty():
            return self.items[-1]
        else:
            return 'stack is empty'
    
    def is_empty(self):
        """Checks if the stack is empty."""
        return len(self.items) == 0

    def size(self):
        return len(self.items)
    
my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
print(f"Stack size: {my_stack.size()}")  # Output: Stack size: 2
print(f"Top element: {my_stack.peek()}") # Output: Top element: 20
print(f"Popped element: {my_stack.pop()}") # Output: Popped element: 20
print(f"Stack is empty: {my_stack.is_empty()}") # Output: Stack is empty: False