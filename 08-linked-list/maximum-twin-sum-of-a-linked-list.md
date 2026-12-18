# 2130. Maximum Twin Sum of a Linked List

**Difficulty:** Medium  
**Pattern:** Linked List / Array Copy  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/maximum-twin-sum-of-a-linked-list.png)

## 1. Problem in My Own Words

The list has even length n. The twin of node i is node n - 1 - i. Return the largest sum of a node and its twin.

## 2. Key Idea / Pattern

Copy the values into an array so twins are reachable by index, then check the sums of the first half with their mirrored positions.

## 3. Step-by-Step Approach

1. Walk the list and append each value to vals.
2. n = len(vals).
3. For i in range(n // 2) compute vals[i] + vals[n - 1 - i].
4. Return the maximum.

## 4. Walkthrough on an Example

**Input:**

```text
head = [5, 4, 2, 1]
```

**Trace:**

```text
vals = [5,4,2,1]
i=0: 5+1 = 6
i=1: 4+2 = 6
```

**Output:** `6`

## 5. Complexity

**Time Complexity: O(n)**

One pass to copy, one half-pass to compare.

**Space Complexity: O(n)**

The values array.

## 6. Edge Cases

- Two nodes: one twin pair.
- Negative values: not allowed by constraints (values are positive).
- All equal values.
- Large lists.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using n // 2 incorrectly or going over all n indexes, which only repeats the same pairs.
