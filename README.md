# Weekly-Challenge-02-Sum-Two-Number-Optimized
A highly efficient Python implementation of the 'Two Sum' problem using a Hash Map (Dictionary). Unlike the Brute Force approach, this script solves the problem in a single pass ($O(n)$) by storing visited numbers and checking for their complement instantly.


## Description
This is the optimized solution for the Two Sum problem.

The previous Brute Force method checked every pair ($O(n^2)$), this implementation uses a Python Dictionary(Hash Map) to track
the numbers we have already seen.

This allows us to solve the problem in a single pass through the list.

## How it works
1. Iterate: We loop through the list only once.
2. Calculate: For each number, we calculate its 'complement' ('Target- Current Number').
3. Lookup: We check if this 'complement' exists in our dictionary 'seen'.
   * If yes: We found the pair! Return Index.
   * If no: Store the current number and its index in the dictionary and continue.

## Complexity Analysis
* Time Complexity: $O(n)$ It's linear time. We traverse the list containing $n$ elements only one. Each look-up in the dictionary costs $O(1)$ on average.
* Space Complexity: $O(n)$ It's linear space. In the worst case, we might need to store nearly all elements in the dictionary.
* Trade-off: We use more RAM to achieve significantly faster execution speed.

## Dependencies
*Python 3.14.2
*Numpy
