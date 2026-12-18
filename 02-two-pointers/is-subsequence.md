# 392. Is Subsequence

**Difficulty:** Easy  
**Pattern:** Two Pointers  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-1.png)

## 1. Problem in My Own Words

Return true if s can be formed by deleting some characters of t without changing the order of the rest.

## 2. Key Idea / Pattern

Walk through t once. Each time the current character of t equals the next needed character of s, advance the pointer in s. If the pointer reaches the end of s, all of s was matched in order.

## 3. Step-by-Step Approach

1. i = 0 (pointer in s).
2. For each character ch in t: if i < len(s) and s[i] == ch, i += 1.
3. Return i == len(s).

## 4. Walkthrough on an Example

**Input:**

```text
s = "abc"
t = "ahbgdc"
```

**Trace:**

```text
ch  i
a   1
h   1
b   2
g   2
d   2
c   3  -> i == len(s)
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(m)**

One pass over t (m = len(t)).

**Space Complexity: O(1)**

One pointer.

## 6. Edge Cases

- s is empty: always true.
- t is empty and s is not: false.
- s longer than t: false.
- Repeated characters.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Moving the pointer in s on every step instead of only on a match.
