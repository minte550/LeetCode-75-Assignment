# 1071. Greatest Common Divisor of Strings

**Difficulty:** Easy  
**Pattern:** String / Math (GCD)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/greatest-common-divisor-of-strings.png)

## 1. Problem in My Own Words

Find the longest string x such that x divides both str1 and str2, meaning each string is x repeated some number of times. Return an empty string if there is none.

## 2. Key Idea / Pattern

If a common divisor string exists, then str1 + str2 equals str2 + str1. When that holds, the answer is the prefix whose length is gcd(len(str1), len(str2)).

## 3. Step-by-Step Approach

1. Check str1 + str2 != str2 + str1; if so return an empty string.
2. Compute g = gcd(len(str1), len(str2)).
3. Return str1[:g].

## 4. Walkthrough on an Example

**Input:**

```text
str1 = "ABABAB"
str2 = "ABAB"
```

**Trace:**

```text
str1 + str2 = ABABABABAB
str2 + str1 = ABABABABAB   (equal, so a divisor exists)
gcd(6, 4) = 2
str1[:2] = AB
```

**Output:** `"AB"`

## 5. Complexity

**Time Complexity: O(n + m)**

Building and comparing the concatenations costs linear time.

**Space Complexity: O(n + m)**

The two concatenated strings are created.

## 6. Edge Cases

- No common divisor, for example LEET and CODE: the concatenation check fails and returns an empty string.
- Identical strings: the answer is the whole string.
- One string is a repeat of the other: the shorter one is the answer.
- Single characters.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Forgetting the concatenation check and returning a prefix that does not actually divide both strings.
