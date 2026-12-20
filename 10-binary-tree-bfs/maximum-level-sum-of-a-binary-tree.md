# 1161. Maximum Level Sum of a Binary Tree

**Difficulty:** Medium  
**Pattern:** Tree BFS (Level Order)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/maximum-level-sum-of-a-binary-tree.png)

## 1. Problem in My Own Words

Return the smallest level number (root is level 1) whose node values have the largest sum.

## 2. Key Idea / Pattern

Do a BFS, add up each level, and remember the level with the biggest sum. Use a strict > so ties keep the smaller level.

## 3. Step-by-Step Approach

1. best_sum = -infinity, best_level = 1, level = 1.
2. For each level add the values of all nodes in the queue and push their children.
3. If total > best_sum update both best values.
4. level += 1.
5. Return best_level.

## 4. Walkthrough on an Example

**Input:**

```text
root = [1, 7, 0, 7, -8, null, null]
```

**Trace:**

```text
level 1: 1
level 2: 7 + 0 = 7
level 3: 7 + (-8) = -1
best is level 2
```

**Output:** `2`

## 5. Complexity

**Time Complexity: O(n)**

Each node is visited once.

**Space Complexity: O(w)**

Queue width.

## 6. Edge Cases

- Negative sums: start best_sum at negative infinity, not 0.
- Single node: level 1.
- Ties: the smallest level.
- All levels equal.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Initializing best_sum to 0, which fails when all levels have negative sums.
