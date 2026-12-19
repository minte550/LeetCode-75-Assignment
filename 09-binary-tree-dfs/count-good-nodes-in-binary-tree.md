# 1448. Count Good Nodes in Binary Tree

**Difficulty:** Medium  
**Pattern:** Tree DFS with State  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/count-good-nodes-in-binary-tree.png)

## 1. Problem in My Own Words

A node is good if no node on the path from the root to it has a larger value. Return the number of good nodes.

## 2. Key Idea / Pattern

Carry the largest value seen on the path so far down the recursion. A node is good when its value is at least that maximum; then update the maximum for its children.

## 3. Step-by-Step Approach

1. dfs(node, max_so_far) returns 0 for None.
2. good = 1 if node.val >= max_so_far else 0.
3. new_max = max(max_so_far, node.val).
4. Return good + dfs(left, new_max) + dfs(right, new_max).
5. Start with dfs(root, root.val).

## 4. Walkthrough on an Example

**Input:**

```text
root = [3, 1, 4, 3, null, 1, 5]
```

**Trace:**

```text
3 (max 3) good
1 (max 3) not good
3 under 1: 3 >= 3 good
4 good (max becomes 4)
1 under 4: not good
5 good  -> 4 good nodes
```

**Output:** `4`

## 5. Complexity

**Time Complexity: O(n)**

Each node is visited once.

**Space Complexity: O(h)**

Recursion depth.

## 6. Edge Cases

- Single node: the root is good.
- Strictly decreasing path: only the root is good.
- Equal values count as good (>=).
- Negative values.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using > instead of >=; equal values are still good.
