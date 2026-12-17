# 643. Maximum Average Subarray I

**Difficulty:** Easy  
**Pattern:** Fixed Sliding Window  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/maximum-average-subarray-i.png)

## 1. Problem in My Own Words

Find the contiguous subarray of length k with the largest average and return that average.

## 2. Key Idea / Pattern

The largest average is the largest sum divided by k. Compute the first window sum, then slide: add the entering number and subtract the leaving number instead of re-summing.

## 3. Step-by-Step Approach

1. current_sum = sum(nums[:k]); max_sum = current_sum.
2. For i from k to the end: current_sum += nums[i] - nums[i - k].
3. Update max_sum.
4. Return max_sum / k.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [1, 12, -5, -6, 50, 3]
k = 4
```

**Trace:**

```text
window [1,12,-5,-6] = 2
slide to [12,-5,-6,50] = 51  best
slide to [-5,-6,50,3] = 42
51 / 4 = 12.75
```

**Output:** `12.75`

## 5. Complexity

**Time Complexity: O(n)**

Each element enters and leaves the window once.

**Space Complexity: O(1)**

A few numbers.

## 6. Edge Cases

- k equals the array length: one window.
- All negative numbers: max_sum starts from the first window, not 0.
- k = 1: the answer is the maximum element.
- Single element.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Initializing max_sum to 0, which breaks arrays with only negative numbers.
