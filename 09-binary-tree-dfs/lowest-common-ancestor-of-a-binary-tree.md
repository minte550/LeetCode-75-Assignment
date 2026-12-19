# 236. Lowest Common Ancestor of a Binary Tree

**Difficulty:** Medium  
**Pattern:** Tree DFS (post-order)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/lowest-common-ancestor-of-a-binary-tree.png)

## 1. Problem in My Own Words

Given two nodes p and q in a binary tree, return their lowest common ancestor: the deepest node that has both as descendants (a node can be its own descendant).

## 2. Key Idea / Pattern

Search both subtrees. If the current node is p or q return it. If the left and right searches both find something, the current node is where the paths meet. Otherwise pass up whichever side found a node.

## 3. Step-by-Step Approach

1. If node is None or equals p or q, return node.
2. left = search(left), right = search(right).
3. If both are not None, return node.
4. Return left if left else right.

## 4. Walkthrough on an Example

**Input:**

```text
root = [3,5,1,6,2,0,8,null,null,7,4]
p = 5, q = 1
```

**Trace:**

```text
search(5) returns 5
search(1) returns 1
at node 3 both sides returned a node -> answer 3
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

Worst case every node is visited.

**Space Complexity: O(h)**

Recursion depth.

## 6. Edge Cases

- p is an ancestor of q: the answer is p.
- p and q are siblings: the parent.
- Root is the answer.
- Nodes are guaranteed to exist.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Comparing values instead of node objects, or forgetting a node can be its own ancestor.
