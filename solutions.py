1
'''
def funct(n):
    if n == 0:return
    funct(n-1)
    print(n)

n = int(input())
funct(n)
'''
2
"""
def funct(n):
    if n == 0:return
    print(n)
    funct(n-1)

n = int(input())
funct(n)
"""
3
"""
def funct(n):
    if n == 1: return n
    return funct(n-1)+n
n = int(input())
print(funct(n))
"""
4
"""
def funct(n):
    if n == 1: return n
    return funct(n-1)*n
n = int(input())
print(funct(n))
"""
5
"""
def funct(a,b):
    if b == 1: return a
    return a * (funct(a,b-1))

a,b = map(int,input().split())
print(funct(a,b))
"""
6
"""
def funct(n):
    if n == 0: return 0
    return (n % 10) + funct(n // 10)
"""
7
"""
def funct(n):
    if n < 10: return 1
    return 1 + funct(n // 10)
"""
8
"""
def funct(n):
    if n < 10:
        print(n)
        return
    print(n % 10, end="")
    funct(n // 10)
"""
9
"""
def funct(n):
    if n <= 1: return n
    return funct(n - 1) + funct(n - 2)
"""
10
'''
def is_palindrome(s):
    if len(s) <= 1:
        return "Palindrome"
    if s[0] != s[-1]:
        return "Not palindrome"
    return is_palindrome(s[1:-1])

# Примеры:
'''
11
'''
def sum_array(arr):
    if not arr:
        return 0
    return arr[0] + sum_array(arr[1:])
'''
12
'''
def max_element(arr):
    if len(arr) == 1:
        return arr[0]
    rest_max = max_element(arr[1:])
    if arr[0] > rest_max:
        return arr[0]
    else:
        return rest_max
'''
13
'''
def count_occurrences(arr, target):
    if not arr:
        return 0
    match = 1 if arr[0] == target else 0
    return match + count_occurrences(arr[1:], target)
'''
14
'''
def linear_search(arr, target):
    if not arr:
        return "Not found"
    if arr[0] == target:
        return "Found"
    return linear_search(arr[1:], target)
'''
15
'''
def is_sorted(arr):
    if len(arr) <= 1:
        return "Sorted"  
    if arr[0] > arr[1]:
        return "Not sorted" 
    return is_sorted(arr[1:])
'''
16
'''
def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return "Element not found"
    mid = (low + high) // 2
    if arr[mid] == target:
        return f"Element found at index {mid}"
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)
'''