#Stack using Python List
# Creating an empty stack
stack = []

# PUSH operation - Adding elements
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# PEEK operation - Viewing top element
print("Top element:", stack[-1])

# POP operation - Removing top element
removed = stack.pop()
print("Removed element:", removed)

# Checking stack after pop
print("Stack after pop:", stack)

# Checking whether stack is empty
if len(stack) == 0:
    print("Stack is empty")
else:
    print("Stack is not empty")


#2 using oops
class stack:
    def _init_(self):
        self.stack=[]
        
    def push(self,element):
        self.stack.append(element)
    
    def pop(self):
        if self.isEmpty():
            return "stack is empty"
        return self.stack.pop()
    
    def peek(self):
        if self.isEmpty():
            return "stack is empty"
        return self.stack[-1]
    
    def isEmpty(self):
        return len(self.stack)==0
stk=stack()
stk.push(10)
stk.push(20)
stk.push(30)
print(stk.stack)
stk.pop()
print(stk.stack) 