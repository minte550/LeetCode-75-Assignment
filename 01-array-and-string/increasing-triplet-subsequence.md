# 334. Increasing Triplet Subsequence

**Difficulty:** Medium  
**Pattern:** Greedy  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/increasing-triplet-subsequence.png)

## 1. Problem in My Own Words

Return true if there are indices i < j < k with nums[i] < nums[j] < nums[k], otherwise false.

## 2. Key Idea / Pattern

Keep the smallest value seen so far (first) and the smallest value that has something smaller before it (second). If any number is bigger than second, an increasing triplet exists.

## 3. Step-by-Step Approach

1. Set first = second = infinity.
2. For each x: if x <= first, first = x.
3. Else if x <= second, second = x.
4. Else x is bigger than both, so return True.
5. Return False after the loop.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [2, 1, 5, 0, 4, 6]
```

**Trace:**

```text
x  first second
2  2     inf
1  1     inf
5  1     5
0  0     5
4  0     4
6  6 > second(4) -> return True
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(n)**

One pass.

**Space Complexity: O(1)**

Two variables.

## 6. Edge Cases

- Strictly decreasing array: never true.
- Duplicates like [1,1,1]: the <= comparisons avoid counting equal values.
- Fewer than three elements: false.
- first may be replaced later while second still proves a valid pair existed.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Thinking first must always come before second in the array after updates; it only has to have existed before second.
