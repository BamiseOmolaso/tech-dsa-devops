"""
Contains Duplicate

Task:
Write a Python function contains_duplicate(nums) that returns True
if any number appears more than once in nums, and False if every
number is different.

Rules:
- Return a bool, True or False, not the duplicate number.
- Do not use the same element twice to compare it with itself.

Example test cases:
- contains_duplicate([1, 2, 3, 1]) -> True
- contains_duplicate([1, 2, 3, 4]) -> False
- contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) -> True
- contains_duplicate([]) -> False

Write your code below this docstring. Think about which method
from Two Sum helps here: brute force, hash map, or sort?
"""

#method 1 - Set / hash map
# Time Complexity - O(n)
# Memory O(n)
# Explanation: one pass, set lookup is about O(1), set stores up to n numbers.
# def contains_duplicate(nums):
#     seen = set()

#     for num in nums:
#         if num not in seen:
#             seen.add(num)
#         else:
#             return True
#     return False

#method 2 - Brute force
# Time Complexity - O(n squared)
# Memory O(1)
# Explanation: checks every pair, about n x n checks, stores only i and j.
# def contains_duplicate(nums):

#     for i in range(len(nums)):
#         for j in range(i+1, len(nums)):
#             if nums[i] == nums[j]:
#                 return True
#     return False

#method 3 - Sort
# Time Complexity - O(n log n)
# Memory O(n)
# Explanation: sorting takes O(n log n), sorted list stores n numbers,
# duplicates sit next to each other after sorting, so check neighbours.
def contains_duplicate(nums):

    sorted_list = sorted(nums, key=lambda x:x)

    left = 0
    right = len(sorted_list) - 1

    while left < right:
        if sorted_list[left] == sorted_list[left + 1]:
            return True
        else:
            left += 1
    return False

print(contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))