# 1493. Longest Subarray of 1's After Deleting One Element

**Difficulty:** Medium  
**Pattern:** Variable Sliding Window  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/longest-subarray-of-1s-after-deleting-one-element.png)

## 1. Problem in My Own Words

Delete exactly one element from the binary array and return the length of the longest subarray that contains only 1s.

## 2. Key Idea / Pattern

A window with at most one zero becomes all ones after deleting that zero (or any element if there is no zero). Its resulting length is window size minus 1, which is right - left.

## 3. Step-by-Step Approach

1. left = 0, zeros = 0, best = 0.
2. For each right: count zeros.
3. While zeros > 1: move left and fix the zero count.
4. best = max(best, right - left).
5. Return best.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [1, 1, 0, 1]
```

**Trace:**

```text
right=0 window [1]        best 0
right=1 window [1,1]      best 1
right=2 window [1,1,0]    best 2
right=3 window [1,1,0,1]  best 3
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

One pass with two pointers.

**Space Complexity: O(1)**

Constant variables.

## 6. Edge Cases

- All ones: you still must delete one element, so the answer is n - 1.
- All zeros: 0.
- Single element: 0.
- One zero in the middle.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Returning right - left + 1; you must subtract the one deleted element.
