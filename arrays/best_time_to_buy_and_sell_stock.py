"""
Best Time to Buy and Sell Stock

Pattern 7 - Sliding Window / One Pass

Task:
Write a Python function max_profit(prices) that returns the maximum
profit you can make by buying on one day and selling on a later day.
You must buy before you sell.

Rules:
- Return 0 if no profit is possible.
- Return the profit, not the days.

Example test cases:
- max_profit([7, 1, 5, 3, 6, 4]) -> 5
- max_profit([7, 6, 4, 3, 1]) -> 0
- max_profit([1, 2]) -> 1
- max_profit([]) -> 0

Write your code below this docstring. Think about the cheapest
price you have seen so far, and the best profit so far.
"""

#method 2 - One pass, cheapest so far
# Time Complexity - O(n)
# Memory O(1)
# Explanation: one pass, only min_price and best_profit stored.
# min_price is the cheapest price seen so far. best_profit is the best
# profit so far. If today is cheaper, update min_price. Else work out
# today price minus min_price, and update best_profit if it is bigger.
# Empty list returns 0, because best_profit starts at 0 and the loop is skipped.
# def max_profit(nums):
#     best_profit = 0

#     if nums:
#         next = 0
#         min_price = nums[0]

#         while next < len(nums):
#             price = nums[next]
#             if price < min_price:
#                 min_price = price
#             else: 
#                 diff = price - min_price
#                 if best_profit < diff:
#                     best_profit = diff
#             next += 1
        
#     return best_profit

#method 1 - Brute force
# Time Complexity - O(n squared)
# Memory O(1)
# Explanation: checks every buy day and every sell day after it, about n x n checks.
# i is the buy day, j is the sell day after i. new is prices[j] - prices[i].
# Keep the biggest new in max. Slow, but simple and always correct.
# def max_profit(prices):

#     max = 0
#     for i in range(len(prices)):
#         for j in range(i+1, len(prices)):
#             new = prices[j]- prices[i]
#             if new > max:
#                 max = new

#     return max

#method 3 - Two pointers
# Time Complexity - O(n)
# Memory O(1)
# Explanation: left is buy day, right is sell day, one pass, only left, right and best stored.
# If left price is higher than right price, move left to right, because today
# is a cheaper buy. Else work out profit, update best if bigger, and always
# move right forward in the else block, otherwise the loop never ends.
def max_profit(prices):
    left = 0
    right = left + 1
    best = 0

    while right < len(prices):
        if prices[left] > prices[right]:
            left = right
            right += 1
        else:
            new = prices[right] - prices[left]
            if best < new:
                best = new
            right += 1
    return best

print(max_profit([7, 1, 5, 3, 6, 4]))