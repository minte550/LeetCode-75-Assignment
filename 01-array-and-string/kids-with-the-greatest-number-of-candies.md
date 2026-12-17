# 1431. Kids With the Greatest Number of Candies

**Difficulty:** Easy  
**Pattern:** Array / Iteration / Maximum Value  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/kids-with-the-greatest-number-of-candies.png)

## 1. Problem in My Own Words

The input is an array of integers representing the number of candies each child has, and an integer representing the extra candies. I need to return a Boolean array indicating whether each child would have the greatest number of candies after receiving all the extra candies.

## 2. Key Idea / Pattern

I used Python's `max()` function to find the current maximum number of candies and a `for` loop to check each child.

This approach works because I only need to compare each child's candies after adding the extra candies with the original maximum.

## 3. Step-by-Step Approach

1. Find the maximum number of candies in the original array using `max()`.
2. Initialize an empty list called `result` to store the Boolean answers.
3. Iterate through each child's candies using a `for` loop.
4. Add the extra candies to the current child's candies.
5. Compare the new total with the original maximum.
6. Append `True` if the child can have the greatest number of candies; otherwise, append `False`.
7. Return the result list.

## 4. Walkthrough on an Example

**Input:**

```python
candies = [2, 3, 5, 1, 3]
extraCandies = 3
```

Original maximum = 5

| Child | Candies | After Extra | ≥ 5? | Result |
|---|---:|---:|---|---|
| 1 |       2 |        5 |         True | True |
| 2 |       3 |        6 |         True | True |
| 3 |       5 |        8 |         True | True |
| 4 |       1 |        4 |        False | False |
| 5 |       3 |        6 |         True | True |

**Output:**
[True, True, True, False, True]


## 5. Complexity

**Time Complexity: O(n)**

Finding the maximum takes O(n), and checking each child also takes O(n). Therefore, the total time complexity is O(n).

**Space Complexity: O(n)**

The result list stores one Boolean value for each child, so it requires O(n) space.

## 6. Edge Cases

- **Single child:** The child will always have the greatest number of candies after receiving the extra candies.
- **Duplicate maximum values:** Multiple children can have the greatest number of candies.
- **All children have equal candies:** Every child will be able to have the greatest number after receiving extra candies.
- **Extra candies = 0:** Only children who already have the maximum number of candies will return `True`.
- **Empty array:** The original problem guarantees at least one child, so an empty array is outside the given constraints.

## 7. Attempts and Mistakes

In my first attempt, I used the candy value as an array index instead of iterating correctly through the elements. I also compared each child's candies with their own original value instead of the maximum number of candies.

I initially returned `"true"` and `"false"` as strings and used `return` inside the loop, which stopped the function before checking every child.

I corrected these mistakes by finding the maximum first, storing Boolean results in a list, and returning the list after completing the loop.
