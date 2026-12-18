# 724. Find Pivot Index

**Difficulty:** Easy  
**Pattern:** Prefix Sum  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image.png)

## 1. Problem in My Own Words

Return the leftmost index where the sum of the numbers to its left equals the sum of the numbers to its right. Return -1 if there is none.

## 2. Key Idea / Pattern

Know the total sum. At index i, the right sum is total - left - nums[i]. If left equals that value, i is the pivot; otherwise add nums[i] to left and continue.

## 3. Step-by-Step Approach

1. total = sum(nums), left = 0.
2. For each index i: if left == total - left - nums[i], return i.
3. left += nums[i].
4. Return -1.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [1, 7, 3, 6, 5, 6]
```

**Trace:**

```text
total = 28
i=0 left=0  right=27 no
i=1 left=1  right=20 no
i=2 left=8  right=17 no
i=3 left=11 right=11 yes -> return 3
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

Two passes (sum, then scan).

**Space Complexity: O(1)**

Constant variables.

## 6. Edge Cases

- Pivot at index 0: left sum is 0.
- Pivot at the last index: right sum is 0.
- No pivot: -1.
- Negative numbers are fine.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Comparing left with total - left, which includes nums[i] on the right side.
