"""
Two Sum (Return Indices)

Task:
Write a Python function two_sum(nums, target) that finds two distinct
indices (i, j) with i < j such that nums[i] + nums[j] == target,
and returns them.

Rules:
- Do not use the same element twice (i != j).
- Raise a ValueError if no valid pair exists in nums.
- Write your solution from memory, without looking at your old file
  in 100-days-of-python/regular_practice/two_sum.py.

Example test cases:
- two_sum([2, 7, 11, 15], 9) -> (0, 1)
- two_sum([3, 2, 4], 6) -> (1, 2)
- two_sum([3, 3], 6) -> (0, 1)
- two_sum([1, 2, 3], 10) -> raises ValueError

Write your code below this docstring.
"""

#method 1 - brute force 
# Time Complexsity - O(n squared)
# Memory O(1)
# Explanation: it checks every pair, about n x n checks, so time grows
# with the square of n. It stores nothing extra, only i and j, so
# memory stays constant no matter how big n is.

# def two_sum(nums, target):

#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             if nums[i] + nums[j] == target:
#                 return (i, j)
#     raise ValueError("No valid pair exists")


#method 2 - Hashmap
# Time Complexity - O(n)
# Memory O(n)
# Explanation: it goes through the list once, and each dictionary
# lookup is about O(1), so total time is linear in n. It trades
# memory for speed: the dictionary stores up to n numbers seen,
# so memory grows with n.


# def two_sum(nums, target):
#     seen = {}

#     for i in range(len(nums)):
#         complement = target - nums[i]
#         if complement in seen:
#             return (seen[complement], i)
#         else:
#             seen[nums[i]] = i

#     raise ValueError("No valid pair exists")



#method 3 - Sort and two pointers
# Time Complexity - O(n log n)
# Memory - O(n)
# Explanation: sorting takes O(n log n) time, which dominates the
# O(n) two pointer scan after it. It stores a new list of pairs,
# one for each number, so memory is O(n). It is faster than brute
# force, slower than the hash map, and needs the pairs to keep
# the original indices after sorting.
# Task: sort the numbers, then use a left pointer at the start
# and a right pointer at the end. Move them in based on the sum.
# Problem to think about first: sorting changes the order,
# so how will you still return the original indices?
# Write your code for method 3 below, as a new function.

def two_sums(nums, target):
    original = []
    for index, num in enumerate(nums):
        original.append((num, index))

    new = sorted(original, key=lambda x:x[0])

    left = 0
    right = len(new) - 1

    while left < right:
        sum = new[left][0] + new[right][0] 
        if sum == target:
            return (new[left][1], new[right][1])
        elif sum > target:
            right -= 1
        else:
            left += 1

    raise ValueError("No valid pair exists")