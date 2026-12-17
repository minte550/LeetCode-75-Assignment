# 11. Container With Most Water

**Difficulty:** Medium  
**Pattern:** Two Pointers (opposite ends)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/container-with-most-water.png)

## 1. Problem in My Own Words

Each number is the height of a vertical line. Choose two lines that, with the x-axis, hold the most water and return that area.

## 2. Key Idea / Pattern

Start with the widest container (both ends). The area is limited by the shorter line, so moving the taller line can never help. Move the shorter line inward, hoping to find a taller one.

## 3. Step-by-Step Approach

1. left = 0, right = n - 1, best = 0.
2. area = min(height[left], height[right]) * (right - left); update best.
3. Move the pointer at the shorter line.
4. Stop when the pointers meet.

## 4. Walkthrough on an Example

**Input:**

```text
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
```

**Trace:**

```text
left right area
0    8     1*8 = 8   (move left)
1    8     7*7 = 49  best
... later areas are smaller
```

**Output:** `49`

## 5. Complexity

**Time Complexity: O(n)**

Pointers move toward each other once.

**Space Complexity: O(1)**

Constant variables.

## 6. Edge Cases

- Two lines only: one area.
- All heights equal: the widest pair wins.
- Zero heights: area 0.
- Heights increasing or decreasing.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Moving the taller line; that can only shrink the width without raising the limit.
