# 700. Search in a Binary Search Tree

**Difficulty:** Easy  
**Pattern:** BST Search  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/search-in-a-binary-search-tree.png)

## 1. Problem in My Own Words

Return the subtree rooted at the node whose value equals val, or None if it is not in the tree.

## 2. Key Idea / Pattern

In a BST, smaller values are on the left and larger values on the right, so each comparison discards half of the remaining tree.

## 3. Step-by-Step Approach

1. While root exists and root.val != val:
2. Go left if val < root.val, else go right.
3. Return root (the node or None).

## 4. Walkthrough on an Example

**Input:**

```text
root = [4, 2, 7, 1, 3]
val = 2
```

**Trace:**

```text
4: 2 < 4 go left
2: found
```

**Output:** `[2, 1, 3]`

## 5. Complexity

**Time Complexity: O(h)**

One root-to-node path.

**Space Complexity: O(1)**

Iterative approach.

## 6. Edge Cases

- Empty tree: None.
- Value not present: None.
- Value at the root.
- Skewed tree: O(n).

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Searching both subtrees as if it were an ordinary tree; use the BST ordering.
