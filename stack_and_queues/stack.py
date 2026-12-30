class Stack:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if not self.stack:
            return 'stack is empty'
        else:
            self.stack.pop()

    def peek(self):
        if not self.stack:
            return 'stack is empty'
        else:
            return self.stack[-1]

    def display(self):
        print(self.stack)

s = Stack()

s.push(1)
s.push(2)
s.push(3)
s.push(4)

s.pop()
s.pop()

print(s.peek())

s.display()