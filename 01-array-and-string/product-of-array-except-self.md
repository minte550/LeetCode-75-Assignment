# 238. Product of Array Except Self

**Difficulty:** Medium  
**Pattern:** Prefix / Suffix Product  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/product-of-array-except-self.png)

## 1. Problem in My Own Words

Return an array where answer[i] is the product of every element of nums except nums[i], without using division and in O(n) time.

## 2. Key Idea / Pattern

answer[i] equals (product of everything to the left of i) times (product of everything to the right of i). Compute the left products in one pass and multiply in the right products in a second pass.

## 3. Step-by-Step Approach

1. Create answer = [1] * n and prefix = 1.
2. Left to right: answer[i] = prefix, then prefix *= nums[i].
3. Set suffix = 1.
4. Right to left: answer[i] *= suffix, then suffix *= nums[i].
5. Return answer.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [1, 2, 3, 4]
```

**Trace:**

```text
after left pass : [1, 1, 2, 6]   (prefix products)
right pass      : suffix 1,4,12,24
answer          : [1*24, 1*12, 2*4, 6*1] = [24, 12, 8, 6]
```

**Output:** `[24, 12, 8, 6]`

## 5. Complexity

**Time Complexity: O(n)**

Two simple passes over the array.

**Space Complexity: O(1)**

Extra space only for two variables; the output array does not count.

## 6. Edge Cases

- Contains a zero: the prefix/suffix method handles it without special cases.
- Two zeros: every answer becomes 0.
- Negative numbers: signs are handled by multiplication.
- Length 2: each answer is the other number.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using division fails when the array contains zeros.
