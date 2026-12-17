# 1679. Max Number of K-Sum Pairs

**Difficulty:** Medium  
**Pattern:** Sorting + Two Pointers  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/max-number-of-k-sum-pairs.png)

## 1. Problem in My Own Words

In one operation you remove two numbers whose sum is k. Return the maximum number of operations.

## 2. Key Idea / Pattern

Sort the array and use one pointer at each end. If the sum is k, count a pair; if it is too small move the left pointer right; if too large move the right pointer left.

## 3. Step-by-Step Approach

1. Sort nums; left = 0, right = n - 1, count = 0.
2. While left < right compute s = nums[left] + nums[right].
3. s == k: count += 1 and move both pointers.
4. s < k: left += 1. s > k: right -= 1.
5. Return count.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [1, 2, 3, 4]
k = 5
```

**Trace:**

```text
sorted [1,2,3,4]
1+4 = 5 -> count 1
2+3 = 5 -> count 2
```

**Output:** `2`

## 5. Complexity

**Time Complexity: O(n log n)**

Sorting dominates; the scan is O(n).

**Space Complexity: O(1)**

Sorting in place (Python's sort uses small extra memory).

## 6. Edge Cases

- No pairs: 0.
- The same value used twice, like [3,1,3,4,3] with k=6: one pair.
- One element: 0.
- Large numbers: sums still fit in Python integers.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Pairing an element with itself; the pointers must satisfy left < right.
