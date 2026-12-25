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