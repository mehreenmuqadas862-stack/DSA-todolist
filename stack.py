

# Urgent Task Stack Program (LIFO)

stack = []   # list used as a stack

def push(task):
    stack.append(task)
    print("Task added:", task)

def remove_task():
    if len(stack) == 0:
        print("No task to remove. Stack is empty.")
    else:
        removed = stack.pop()
        print("Task removed:", removed)

def view_top():
    if len(stack) == 0:
        print("No top task (stack is empty).")
    else:
        print("Top task is:", stack[-1])

def show_tasks():
    if len(stack) == 0:
        print("No tasks right now.")
    else:
        print("All tasks (top → bottom):")
        for t in reversed(stack):
            print(t)


# Testing 
push("Task A")
push("Task B")
push("Task C")

view_top()
remove_task()
show_tasks()
