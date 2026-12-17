# 2390. Removing Stars From a String

**Difficulty:** Medium  
**Pattern:** Stack  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/removing-stars-from-a-string.png)

## 1. Problem in My Own Words

Each star removes the closest non-star character to its left (and the star itself). Return the string after all stars are removed.

## 2. Key Idea / Pattern

A stack keeps the characters seen so far. A normal character is pushed; a star pops the most recent character, which is exactly the closest non-star to its left.

## 3. Step-by-Step Approach

1. stack = [].
2. For each ch in s: if ch == '*', pop; else push ch.
3. Return ''.join(stack).

## 4. Walkthrough on an Example

**Input:**

```text
s = "leet**cod*e"
```

**Trace:**

```text
l e e t   -> stack l,e,e,t
*  pops t -> l,e,e
*  pops e -> l,e
c o d     -> l,e,c,o,d
*  pops d -> l,e,c,o
e         -> l,e,c,o,e
```

**Output:** `"lecoe"`

## 5. Complexity

**Time Complexity: O(n)**

Each character is pushed and popped at most once.

**Space Complexity: O(n)**

The stack can hold the whole string.

## 6. Edge Cases

- No stars: the string is unchanged.
- All characters removed: empty string.
- Star right after a star: pops the next one on the stack.
- LeetCode guarantees a star always has a character to remove.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using string slicing inside the loop, which makes it O(n^2); use a list as a stack.
