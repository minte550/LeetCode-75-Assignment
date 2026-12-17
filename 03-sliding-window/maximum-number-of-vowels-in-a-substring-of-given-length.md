# 1456. Maximum Number of Vowels in a Substring of Given Length

**Difficulty:** Medium  
**Pattern:** Fixed Sliding Window  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/maximum-number-of-vowels-in-a-substring-of-given-length.png)

## 1. Problem in My Own Words

Return the maximum number of vowel letters in any substring of s that has length k.

## 2. Key Idea / Pattern

Keep a count of vowels inside a window of size k. When the window moves right, add one if the new letter is a vowel and subtract one if the letter that left was a vowel.

## 3. Step-by-Step Approach

1. Count vowels in the first k letters.
2. maximum = that count.
3. For i from k to the end: add 1 if s[i] is a vowel, subtract 1 if s[i - k] is a vowel.
4. Update maximum and return it.

## 4. Walkthrough on an Example

**Input:**

```text
s = "abciiidef"
k = 3
```

**Trace:**

```text
window  vowels
abc     1
bci     1
cii     2
iii     3   <- maximum
iid     2
ide     2
def     1
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

One pass; each letter enters and leaves once.

**Space Complexity: O(1)**

Only a counter and a short vowels string.

## 6. Edge Cases

- No vowels: 0.
- All vowels: k.
- k equals the string length.
- k = 1: 1 if any vowel exists.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Recounting the vowels of every window from scratch, which becomes O(n * k).
