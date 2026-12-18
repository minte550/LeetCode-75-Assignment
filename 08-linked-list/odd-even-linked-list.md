# 328. Odd Even Linked List

**Difficulty:** Medium  
**Pattern:** Linked List Pointers  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/odd-even-linked-list.png)

## 1. Problem in My Own Words

Group all nodes at odd positions together followed by all nodes at even positions, keeping their relative order. Position, not value, decides the group. Use O(1) extra space.

## 2. Key Idea / Pattern

Build two chains by relinking: an odd chain and an even chain. At the end, attach the even chain after the odd chain.

## 3. Step-by-Step Approach

1. If the list is empty return None.
2. odd = head, even = head.next, even_head = even.
3. While even and even.next: link odd to even.next, move odd; link even to odd.next, move even.
4. odd.next = even_head.
5. Return head.

## 4. Walkthrough on an Example

**Input:**

```text
head = [1, 2, 3, 4, 5]
```

**Trace:**

```text
odd chain : 1 -> 3 -> 5
even chain: 2 -> 4
attach even after odd: 1,3,5,2,4
```

**Output:** `[1, 3, 5, 2, 4]`

## 5. Complexity

**Time Complexity: O(n)**

Every node is visited once.

**Space Complexity: O(1)**

Only pointers are rearranged.

## 6. Edge Cases

- Empty list.
- One node.
- Two nodes: unchanged.
- Odd and even lengths.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Losing the head of the even chain; save it before relinking.
