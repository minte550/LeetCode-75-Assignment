# 1732. Find the Highest Altitude

**Difficulty:** Easy  
**Pattern:** Prefix Sum  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/find-the-highest-altitude.png)

## 1. Problem in My Own Words

A biker starts at altitude 0. gain[i] is the net altitude change between point i and i + 1. Return the highest altitude reached.

## 2. Key Idea / Pattern

The altitude at each point is the running (prefix) sum of the gains. Track the maximum of these sums, starting from 0.

## 3. Step-by-Step Approach

1. altitude = 0, highest = 0.
2. For each g in gain: altitude += g; highest = max(highest, altitude).
3. Return highest.

## 4. Walkthrough on an Example

**Input:**

```text
gain = [-5, 1, 5, 0, -7]
```

**Trace:**

```text
g   altitude highest
-5  -5       0
 1  -4       0
 5   1       1
 0   1       1
-7  -6       1
```

**Output:** `1`

## 5. Complexity

**Time Complexity: O(n)**

One pass.

**Space Complexity: O(1)**

Two variables.

## 6. Edge Cases

- All negative gains: the answer is 0 (the start).
- All positive: the final altitude.
- Single gain.
- Zeros only: 0.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Forgetting that the starting altitude 0 counts as a candidate.
