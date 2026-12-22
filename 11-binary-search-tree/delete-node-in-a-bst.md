# 450. Delete Node in a BST

**Difficulty:** Medium  
**Pattern:** BST Recursion  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image.png)

## 1. Problem in My Own Words

Delete the node with the given key from a BST and return the root of the updated tree.

## 2. Key Idea / Pattern

Find the node with BST ordering. With 0 or 1 child, replace it with its child. With 2 children, copy the smallest value of the right subtree (the in-order successor) into it and delete that successor from the right subtree.

## 3. Step-by-Step Approach

1. If root is None return None.
2. key < root.val: recurse left. key > root.val: recurse right.
3. Found: if no left child return right; if no right child return left.
4. Else find the smallest node in the right subtree, copy its value, delete it from the right subtree.
5. Return root.

## 4. Walkthrough on an Example

**Input:**

```text
root = [5, 3, 6, 2, 4, null, 7]
key = 3
```

**Trace:**

```text
3 has two children (2 and 4)
smallest in right subtree = 4
copy 4 into the node, then delete 4 from the right
```

**Output:** `[5, 4, 6, 2, null, null, 7]`

## 5. Complexity

**Time Complexity: O(h)**

Search down one path, then one more path for the successor.

**Space Complexity: O(h)**

Recursion depth.

## 6. Edge Cases

- Key not found: tree unchanged.
- Deleting a leaf.
- Deleting the root.
- Node with a single child.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Not deleting the successor from the right subtree, which leaves a duplicate value.
