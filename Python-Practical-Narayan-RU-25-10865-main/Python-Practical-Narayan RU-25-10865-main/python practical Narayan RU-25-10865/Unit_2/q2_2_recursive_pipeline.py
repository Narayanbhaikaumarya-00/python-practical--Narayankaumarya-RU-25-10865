# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 2 | Question: 2.2
ops_count = 0

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)

def rec_sum(arr):
    return 0 if not arr else arr[0] + rec_sum(arr[1:])

def bin_search(arr, target, lo, hi):
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    return bin_search(arr, target, lo, mid - 1) if target < arr[mid] else bin_search(arr, target, mid + 1, hi)

def greet_op(name="User", op="calculation"):
    global ops_count
    ops_count += 1
    print(f"Hello {name}, running {op} (Total ops: {ops_count})")

while True:
    print("\n1.Fibonacci 2.Factorial 3.Recursive Sum 4.Binary Search 5.Lambda Pipeline 6.Exit")
    ch = input("Choice: ")
    if ch == "6":
        break
    elif ch == "1":
        n = int(input("Terms: "))
        greet_op(op="Fibonacci")
        print([fib(i) for i in range(n)])
    elif ch == "2":
        n = int(input("Number: "))
        greet_op(op="Factorial")
        print("Factorial:", fact(n))
    elif ch == "3":
        nums = list(map(int, input("Numbers (space separated): ").split()))
        greet_op(op="Recursive Sum")
        print("Sum:", rec_sum(nums))
    elif ch == "4":
        nums = sorted(map(int, input("Numbers (space separated): ").split()))
        t = int(input("Target: "))
        greet_op(op="Binary Search")
        print("Sorted:", nums, "| Index:", bin_search(nums, t, 0, len(nums) - 1))
    elif ch == "5":
        nums = list(map(int, input("Numbers (space separated): ").split()))
        greet_op(name="Student", op="Lambda Pipeline")
        pos = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, pos))
        squared = list(map(lambda x: x * x, evens))
        print("Non-negative:", pos)
        print("Evens:", evens)
        print("Squared:", squared)
