# 199. Binary Tree Right Side View

**Difficulty:** Medium  
**Pattern:** Tree BFS (Level Order)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/binary-tree-right-side-view.png)

## 1. Problem in My Own Words

Return the values of the nodes you can see when looking at the tree from the right side, from top to bottom.

## 2. Key Idea / Pattern

BFS processes one level at a time. The last node of each level is the one visible from the right.

## 3. Step-by-Step Approach

1. If root is None return [].
2. Queue starts with root.
3. For each level, size = len(queue).
4. Loop size times: pop a node; if it is the last of the level, append its value; push its children.
5. Return the result.

## 4. Walkthrough on an Example

**Input:**

```text
root = [1, 2, 3, null, 5, null, 4]
```

**Trace:**

```text
level 1: [1]    -> 1
level 2: [2,3]  -> 3
level 3: [5,4]  -> 4
```

**Output:** `[1, 3, 4]`

## 5. Complexity

**Time Complexity: O(n)**

Each node enters the queue once.

**Space Complexity: O(w)**

The queue holds the widest level w.

## 6. Edge Cases

- Empty tree: [].
- Left-only tree: every node is visible.
- A left subtree can be visible if it is deeper than the right.
- Single node.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Taking only the right-child chain; a left node can be visible on deeper levels.
