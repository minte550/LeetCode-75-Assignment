# 1004. Max Consecutive Ones III

**Difficulty:** Medium  
**Pattern:** Variable Sliding Window  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/max-consecutive-ones-iii.png)

## 1. Problem in My Own Words

Given a binary array and k, return the longest run of 1s you can get if you may flip at most k zeros into ones.

## 2. Key Idea / Pattern

Find the longest window that contains at most k zeros. Grow the right side; when zeros exceed k, shrink from the left until the window is valid again.

## 3. Step-by-Step Approach

1. left = 0, zeros = 0, best = 0.
2. For each right: if nums[right] == 0, zeros += 1.
3. While zeros > k: if nums[left] == 0, zeros -= 1; left += 1.
4. best = max(best, right - left + 1).
5. Return best.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2
```

**Trace:**

```text
window grows to [1,1,1,0,0] (2 zeros), length 5
next 0 makes zeros = 3 -> move left until zeros = 2
best window is nums[5..10] = [0,1,1,1,1,0], length 6
```

**Output:** `6`

## 5. Complexity

**Time Complexity: O(n)**

Each pointer moves right at most n times.

**Space Complexity: O(1)**

Two pointers and a counter.

## 6. Edge Cases

- k = 0: longest run of ones.
- All ones: n.
- All zeros with k >= n: n.
- Single element.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using if instead of while when shrinking; one step may not be enough to fix the window.
