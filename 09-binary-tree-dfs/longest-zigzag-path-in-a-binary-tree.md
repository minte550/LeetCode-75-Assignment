# 1372. Longest ZigZag Path in a Binary Tree

**Difficulty:** Medium  
**Pattern:** Tree DFS (post-order)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/longest-zigzag-path-in-a-binary-tree.png)

## 1. Problem in My Own Words

A zigzag path alternates left and right moves. Return the length (in edges) of the longest zigzag path in the tree.

## 2. Key Idea / Pattern

For each node return two numbers: the longest zigzag that starts by going left, and the one that starts by going right. Going left from a node continues with the left child's go-right value, and vice versa.

## 3. Step-by-Step Approach

1. A missing node returns (-1, -1).
2. For a node get l = dfs(left), r = dfs(right).
3. go_left = l[1] + 1 and go_right = r[0] + 1.
4. Update the global best with both values.
5. Return (go_left, go_right).

## 4. Walkthrough on an Example

**Input:**

```text
root = [1,null,1,1,1,null,null,1,1,null,1]
```

**Trace:**

```text
the best path goes right, left, right: 3 edges
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

Each node is visited once.

**Space Complexity: O(h)**

Recursion depth.

## 6. Edge Cases

- Single node: 0 edges.
- Only left children: 1.
- Perfect alternation.
- Empty child values -1 so a leaf starts at 0.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Counting nodes instead of edges, giving an answer that is 1 too large.
