class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.stack:
            print("Stack is empty. Cannot pop.")
            return None
        return self.stack.pop()

    def peek(self,pos=1):
        if len(self.stack)< pos :
            print("Stack is empty.")
            return None
        return self.stack[-pos]

s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s.stack)
print("peek:",s.peek(2)) 
print("pop:",s.pop())
