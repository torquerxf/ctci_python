# How would you design a stack which, which in addition to push and pop, has a function min which returns the minimum element? Push, pop and min should all operate in O(1) time.
class Stack:
    def __init__(self):
        self.items = []
        self._min = 1001
        self.prev_min = 1001
    
    def push(self, item):
        """Adds item to the top of the stack."""
        self.items.append(item)
        if item < self.peek():
            self.prev_min = self._min
            self._min = item
    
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