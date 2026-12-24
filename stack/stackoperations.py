# there are 4 operations in which all operations contain o(1)
# A. Push – Insertion
# Push means inserting an element into the stack.

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

#op – Deletion
# Pop removes the top element.
stack = [10, 20, 30]

stack.pop()

print(stack)
#Important: Calling pop on an empty stack causes an error in Python.


#C. Peek – Access the top element
# Peek returns the top element without removing it.

stack = [10, 20, 30]

print(stack[-1])
print(stack)

#isEmpty – Check whether stack is empty
stack = []

if len(stack) == 0:
    print("Stack is empty")
else:
    print("Stack is not empty")



# Implement Stack Using Python List
# Python does not have a separate built-in Stack class in its basic syntax. We can implement a stack using a list.
stack = []

def push(value):
    stack.append(value)

def pop():
    if len(stack) == 0:
        return "Stack is empty"
    return stack.pop()

def peek():
    if len(stack) == 0:
        return "Stack is empty"
    return stack[-1]

def display():
    print(stack)

push(10)
push(20)
push(30)

display()

print("Removed:", pop())
print("Top:", peek())

display()


#Stack Implementation Using Collections.deque
# Python also provides deque from the collections module.
from collections import deque

stack = deque()

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

stack.pop()

print(stack)
# Why use deque?
# - Efficient insertion and deletion at both ends.
# - Useful when you need queue and stack operations.
# - Stack operations at one end take O(1) time.