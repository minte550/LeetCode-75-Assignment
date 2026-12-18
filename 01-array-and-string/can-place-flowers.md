# 605. Can Place Flowers

**Difficulty:** Easy  
**Pattern:** Array / Greedy  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission] ![alt text](images/image.png)

## 1. Problem in My Own Words

The flowerbed is an array of 0 (empty) and 1 (planted). Flowers cannot be planted in adjacent plots. Return true if n new flowers can be planted without breaking that rule.

## 2. Key Idea / Pattern

Greedy: scan left to right and plant whenever a plot is empty and both neighbours are empty (a missing neighbour at the border counts as empty). Planting as early as possible never hurts later choices.

## 3. Step-by-Step Approach

1. Loop over every index i.
2. If flowerbed[i] is 0, check left (i == 0 or the previous plot is 0) and right (last index or the next plot is 0).
3. If both are free, plant (set it to 1) and decrease n.
4. As soon as n <= 0, return True.
5. If the loop ends, return False.

## 4. Walkthrough on an Example

**Input:**

```text
flowerbed = [1, 0, 0, 0, 1]
n = 1
```

**Trace:**

```text
i  value  left  right  action        n
0  1      -     -      skip          1
1  0      False -      skip          1
2  0      True  True   plant at 2    0  -> return True
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(n)**

One pass over the flowerbed.

**Space Complexity: O(1)**

Only a few variables; the input is modified in place.

## 6. Edge Cases

- Single plot [0]: both neighbours count as free, so one flower fits.
- Border plots: i == 0 and the last index are handled by the extra conditions.
- n is 0: nothing to plant (LeetCode guarantees n >= 1).
- All plots planted: always False.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Reading flowerbed[i - 1] at i = 0 or flowerbed[i + 1] at the last index raises or wraps around.
