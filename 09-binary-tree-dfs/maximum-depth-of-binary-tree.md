# 104. Maximum Depth of Binary Tree

**Difficulty:** Easy  
**Pattern:** Tree DFS (Recursion)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/maximum-depth-of-binary-tree.png)

## 1. Problem in My Own Words

Return the number of nodes on the longest path from the root down to a leaf.

## 2. Key Idea / Pattern

The depth of a tree is 1 (the root) plus the larger depth of its left and right subtrees. An empty tree has depth 0, which is the base case.

## 3. Step-by-Step Approach

1. If root is None, return 0.
2. Compute the depth of the left subtree.
3. Compute the depth of the right subtree.
4. Return 1 + max(left, right).

## 4. Walkthrough on an Example

**Input:**

```text
root = [3, 9, 20, null, null, 15, 7]
```

**Trace:**

```text
depth(9) = 1, depth(15) = 1, depth(7) = 1
depth(20) = 1 + max(1,1) = 2
depth(3)  = 1 + max(1,2) = 3
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

Each node is visited once.

**Space Complexity: O(h)**

The recursion stack is as deep as the tree height h.

## 6. Edge Cases

- Empty tree: 0.
- Single node: 1.
- Skewed tree: depth equals n.
- Balanced tree: about log n.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Returning the number of edges instead of the number of nodes.
