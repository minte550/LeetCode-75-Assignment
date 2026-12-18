# 2095. Delete the Middle Node of a Linked List

**Difficulty:** Medium  
**Pattern:** Slow / Fast Pointers  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/delete-the-middle-node-of-a-linked-list.png)

## 1. Problem in My Own Words

Delete the middle node (index floor(n / 2), counting from 0) of a singly linked list and return the head.

## 2. Key Idea / Pattern

Fast moves two steps while slow moves one, so when fast reaches the end slow is at the middle. To delete the middle I need slow to stop one node BEFORE it, so fast starts one node ahead.

## 3. Step-by-Step Approach

1. If there is only one node, return None.
2. slow = head, fast = head.next.next.
3. While fast and fast.next: slow = slow.next, fast = fast.next.next.
4. slow.next = slow.next.next.
5. Return head.

## 4. Walkthrough on an Example

**Input:**

```text
head = [1, 3, 4, 7, 1, 2, 6]
```

**Trace:**

```text
slow=1 fast=4
slow=3 fast=1
slow=4 fast=6   (fast.next is None, stop)
delete slow.next (the node 7)
```

**Output:** `[1, 3, 4, 1, 2, 6]`

## 5. Complexity

**Time Complexity: O(n)**

One pass.

**Space Complexity: O(1)**

Pointers only.

## 6. Edge Cases

- One node: result is empty (None).
- Two nodes: the second node is the middle and is removed.
- Odd and even lengths.
- Head is never removed unless it is the only node.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Stopping slow at the middle itself; you then cannot reach the previous node to unlink it.
