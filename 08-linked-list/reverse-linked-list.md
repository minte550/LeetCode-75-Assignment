# 206. Reverse Linked List

**Difficulty:** Easy  
**Pattern:** Linked List / Iteration  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-3.png)

## 1. Problem in My Own Words

Reverse a singly linked list and return the new head.

## 2. Key Idea / Pattern

Walk through the list and flip each next pointer to point to the previous node. Save the next node first or the rest of the list is lost.

## 3. Step-by-Step Approach

1. prev = None, cur = head.
2. While cur: nxt = cur.next.
3. cur.next = prev.
4. prev = cur, cur = nxt.
5. Return prev.

## 4. Walkthrough on an Example

**Input:**

```text
head = [1, 2, 3]
```

**Trace:**

```text
cur=1: 1.next=None   prev=1
cur=2: 2.next=1      prev=2
cur=3: 3.next=2      prev=3
return 3 -> 2 -> 1
```

**Output:** `[3, 2, 1]`

## 5. Complexity

**Time Complexity: O(n)**

One pass.

**Space Complexity: O(1)**

Only three pointers.

## 6. Edge Cases

- Empty list: returns None.
- One node: returned as is.
- Two nodes.
- Long lists work because the solution is iterative.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Overwriting cur.next before saving it.
