# DSA - 20 patterns to master

Important: this is NOT the reel's exact list. I checked the reel by Manu Agrawal (@manuagrawal.ai), https://www.instagram.com/reel/DgLXskKz_7o/ - it says "DSA - 20 patterns to master" but it does not name the 20 patterns in the text I can read. Do not present this list as his list.

This is the standard 20-pattern list that matches that heading, built from what Bamise has already done in 100-days-of-python and in tech-dsa-devops, and from his Tech plan: DSA and Python first, then Git and Linux, Docker, AWS, Kubernetes, ML engineering.

## Done - solidified 3 Dec 2026

1. Arrays and Hashing - Two Sum, in tech-dsa-devops/arrays/two_sum.py, 3 methods: brute force O(n squared), hash map O(n), sort and two pointers O(n log n). All 4 tests pass.
2. Two Pointers - Two Sum method 3, sort and two pointers, with original indices kept as (value, index) pairs.
3. Hash Map / Set - Two Sum method 2, dictionary value to index, O(n) time, O(n) memory.
4. Binary Search - already in 100-days-of-python/regular_practice/binarysearch.py, 18 Nov 2026.
5. Stack - already in 100-days-of-python/regular_practice/valid_parentheses.py, 18 Nov 2026.
6. Arrays and Hashing, continued - Contains Duplicate, in tech-dsa-devops/arrays/contains_duplicate.py, 3 methods done 3 Dec 2026: set O(n), brute force O(n squared), sort O(n log n). All tests pass.
7. Sliding Window - Best Time to Buy and Sell Stock, in tech-dsa-devops/arrays/best_time_to_buy_and_sell_stock.py, 3 methods done 3 Dec 2026: brute force O(n squared), one pass O(n), two pointers O(n). All 7 tests pass.

## Already started in 100-days-of-python, to solidify
8. Sorting - used in Two Sum method 3, Timsort O(n log n). To solidify with sorting_linear_scan.py, already in regular_practice, 18 Nov 2026.
9. Prefix Sum - related to max_subarray.py, already in regular_practice, 18 Nov 2026.
10. Recursion - used in OOP and in DSandOOP/analyze_tags. To solidify with a named recursion problem.

## To do next, in order

11. Linked List - reverse a linked list, detect a cycle.
12. Trees - depth-first search and breadth-first search, binary tree traversal.
13. Graphs - depth-first search and breadth-first search, number of islands.
14. Heap / Priority Queue - top K frequent elements, builds on most_frequent.py.
15. Trie - prefix tree, implement a trie.
16. Backtracking - generate combinations, permutations.
17. Dynamic Programming, 1D - climbing stairs, house robber.
18. Dynamic Programming, 2D - unique paths, longest common subsequence.
19. Greedy - activity selection, jump game.
20. Intervals - merge intervals, insert interval.
21. Bit Manipulation - single number, counting bits. (Extra, often listed as the 20th instead of one above - pick 20 from this list and keep the other as a bonus.)

Note: different lists count 20 slightly differently. The point is not the exact count, it is the pattern: learn the pattern, do one problem from memory, test it, explain time and memory, commit it.

## How to use this list

- One pattern at a time, in the Tech block 00:00-02:00.
- For each pattern: one problem, from memory, in tech-dsa-devops, with the instruction in the file, no solution given first.
- For each problem: brute force first, then the smart method, with time and memory written in the file, like Two Sum.
- Commit and push each problem, so GitHub shows the work.
- Small version that still counts: 1 DSA problem.

## Source

- Reel: Manu Agrawal, 25 Nov 2026, "MASTER THESE", Git 20 commands, System Design 20 concepts, DSA 20 patterns, AI 20 concepts, Linux 20 commands, AWS 15 services. It does not name the DSA patterns in the readable summary.
- Bamise's 100-days-of-python: regular_practice 21 files, oop_course 12 files, started 17 Nov 2026.
- Bamise's tech-dsa-devops: created 3 Dec 2026, public, README and Python .gitignore, arrays/two_sum.py and COMPLEXITY.md added on his Mac.
