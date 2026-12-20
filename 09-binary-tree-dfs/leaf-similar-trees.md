# 872. Leaf-Similar Trees

**Difficulty:** Easy  
**Pattern:** Tree DFS  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-1.png)

## 1. Problem in My Own Words

The leaf value sequence of a tree is its leaves read from left to right. Return true if two trees have the same leaf value sequence.

## 2. Key Idea / Pattern

A DFS that visits the left subtree before the right subtree meets leaves in left-to-right order. Collect the leaves of both trees and compare the lists.

## 3. Step-by-Step Approach

1. Write a helper that appends node.val when a node has no children.
2. Otherwise recurse left, then right.
3. Collect leaves of root1 and root2.
4. Return leaves1 == leaves2.

## 4. Walkthrough on an Example

**Input:**

```text
root1 leaves: 6, 7, 4, 9, 8
root2 leaves: 6, 7, 4, 9, 8
```

**Trace:**

```text
DFS on root1 -> [6,7,4,9,8]
DFS on root2 -> [6,7,4,9,8]
lists are equal
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(n + m)**

Both trees are visited once.

**Space Complexity: O(n + m)**

Leaf lists plus recursion stack.

## 6. Edge Cases

- Single-node trees: the node itself is a leaf.
- Different numbers of leaves: false.
- Same leaves but different shape: still true.
- Same values in a different order: false.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Checking only the number of leaves, or visiting right before left.
