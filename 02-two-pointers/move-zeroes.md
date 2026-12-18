# 283. Move Zeroes

**Difficulty:** Easy  
**Pattern:** Two Pointers (same direction)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-4.png)

## 1. Problem in My Own Words

Move all zeros in the array to the end while keeping the order of the non-zero numbers. Do it in place.

## 2. Key Idea / Pattern

A write pointer marks where the next non-zero number belongs. Each time the read pointer finds a non-zero value, swap it to the write position.

## 3. Step-by-Step Approach

1. write = 0.
2. For each index read: if nums[read] != 0, swap nums[write] and nums[read], then write += 1.

## 4. Walkthrough on an Example

**Input:**

```text
nums = [0, 1, 0, 3, 12]
```

**Trace:**

```text
read=0 (0)  skip
read=1 (1)  swap with write 0 -> [1,0,0,3,12] write=1
read=3 (3)  swap with write 1 -> [1,3,0,0,12] write=2
read=4 (12) swap with write 2 -> [1,3,12,0,0]
```

**Output:** `[1, 3, 12, 0, 0]`

## 5. Complexity

**Time Complexity: O(n)**

One pass.

**Space Complexity: O(1)**

In place.

## 6. Edge Cases

- No zeros: swaps are with itself.
- All zeros: nothing moves.
- Single element.
- Zeros at the end already.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Creating a new list; the problem asks for an in-place change.
