# 1768. Merge Strings Alternately

**Difficulty:** Easy  
**Pattern:** Two Pointers / String  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/merge-strings-alternately.png)

## 1. Problem in My Own Words

Given two strings word1 and word2, merge them by taking letters alternately, starting with word1. If one string is longer, append its remaining letters at the end. Return the merged string.

## 2. Key Idea / Pattern

Two index pointers i and j walk through both words together. A while loop fits because the words can have different lengths, so the loop must stop as soon as one of them runs out.

## 3. Step-by-Step Approach

1. Create i = 0, j = 0 and an empty list res.
2. While i < len(word1) and j < len(word2): append word1[i], then word2[j], then increase both.
3. Append the leftovers word1[i:] and word2[j:] (one of them is empty).
4. Return ''.join(res).

## 4. Walkthrough on an Example

**Input:**

```text
word1 = "abc"
word2 = "pqr"
```

**Trace:**

```text
i  j  res
0  0  []
1  1  ['a', 'p']
2  2  ['a', 'p', 'b', 'q']
3  3  ['a', 'p', 'b', 'q', 'c', 'r']   (loop ends, leftovers are empty)
```

**Output:** `"apbqcr"`

## 5. Complexity

**Time Complexity: O(n + m)**

Each character of both strings is visited at most once.

**Space Complexity: O(n + m)**

The result list stores every character of both strings.

## 6. Edge Cases

- One string is empty: the loop never runs and the leftover append returns the other string.
- Different lengths: the longer string's tail is added at the end.
- Equal lengths: leftovers are empty.
- Both strings have one character.

## 7. Attempts and Mistakes

I first used a for loop, but a while loop is the right choice here because the two strings can have different lengths and I must stop when either one ends.

**Common pitfall to watch for:** Looping over only one string breaks when lengths differ; use a while loop with both bounds.
