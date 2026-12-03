# Time and Memory Complexity - Never Miss It Again

## The one idea

Time complexity is: how much slower does my code get when n gets bigger?
Memory complexity is: how much extra storage does my code use when n gets bigger?

n is the size of the input. For Two Sum, n is how many numbers are in the list.

## The four you need to know

### O(1) - Constant
- Time or memory does not grow with n.
- Example: reading nums[0], storing i and j.
- n = 10 or n = 1,000,000, it takes about the same.

### O(n) - Linear
- Time or memory grows in a straight line with n.
- Example: one loop through the list, one dictionary with up to n entries.
- n = 10 takes 10 steps. n = 100 takes 100 steps. n = 1,000,000 takes 1,000,000 steps.

### O(n log n) - Linearithmic
- Time grows a bit faster than linear, because of sorting.
- Example: sorting a list, then one scan through it.
- n = 10 takes about 33 steps. n = 100 takes about 664 steps. n = 1,000,000 takes about 20,000,000 steps.
- Sorting is the expensive part here. The scan after sorting is only O(n).

### O(n squared) - Quadratic
- Time grows with n times n.
- Example: a loop inside a loop, checking every pair.
- n = 10 takes about 100 checks. n = 100 takes about 10,000 checks. n = 1,000 takes about 1,000,000 checks. n = 1,000,000 takes about 1,000,000,000,000 checks. Too slow.

## How to work it out, every time

1. Count the loops. One loop through n is O(n). A loop inside a loop is O(n squared).
2. Ask what the expensive step is. Sorting is O(n log n). A dictionary lookup is about O(1).
3. For memory, ask what you store. Only i and j is O(1). A dictionary or a new list with one entry per input is O(n).
4. Drop the small numbers. n squared over 2 is still O(n squared). 2n is still O(n).

## Two Sum - all three methods, side by side

| Method | Time | Memory | Why |
|---|---|---|---|
| 1. Brute force | O(n squared) | O(1) | Checks every pair, about n x n checks. Stores only i and j. |
| 2. Hash map | O(n) | O(n) | One pass, dictionary lookup is about O(1). Dictionary stores up to n numbers. |
| 3. Sort and two pointers | O(n log n) | O(n) | Sorting takes O(n log n), scan takes O(n). New list of pairs stores n entries. |

## Which is better?

- Fastest time: hash map, O(n).
- Least memory: brute force, O(1).
- In the middle: sort and two pointers, O(n log n) time, O(n) memory.
- In a company, time usually matters more than memory for a large list, so hash map wins for Two Sum.
- If the list is already sorted, sort and two pointers is good, because you skip the sorting cost.
- If the list is tiny, brute force is fine, because n squared is still small.

## The trade off to remember

You often trade memory for time.

Brute force uses no extra memory, but is slow.
Hash map uses extra memory, a dictionary, but is fast.

Ask yourself: what grows faster, time or memory, when n grows?

## Quick test for yourself

For n = 100, 1,000, and 1,000,000, roughly how many steps is:
- O(n)?
- O(n log n)?
- O(n squared)?

If you can answer that without looking, you have got it.
