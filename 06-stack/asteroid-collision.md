# 735. Asteroid Collision

**Difficulty:** Medium  
**Pattern:** Stack  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/asteroid-collision.png)

## 1. Problem in My Own Words

Positive numbers move right, negative move left, all at the same speed; the number's absolute value is the size. When two meet the smaller explodes (equal sizes both explode). Return the asteroids left.

## 2. Key Idea / Pattern

Only a right-moving asteroid on the stack followed by a left-moving new one can collide. Keep resolving collisions with the stack top until the new asteroid dies or no collision remains.

## 3. Step-by-Step Approach

1. stack = [].
2. For each asteroid a, set alive = True.
3. While alive and a < 0 and the stack top is positive: compare sizes; pop a smaller top, pop and kill on a tie, or kill a if the top is larger.
4. If still alive, push a.
5. Return stack.

## 4. Walkthrough on an Example

**Input:**

```text
asteroids = [5, 10, -5]
```

**Trace:**

```text
push 5     -> [5]
push 10    -> [5,10]
-5 meets 10: 10 is bigger, -5 explodes -> [5,10]
```

**Output:** `[5, 10]`

## 5. Complexity

**Time Complexity: O(n)**

Each asteroid is pushed and popped at most once.

**Space Complexity: O(n)**

The stack.

## 6. Edge Cases

- All moving the same direction: no collisions.
- Left-movers first then right-movers: never meet.
- Equal sizes: both removed.
- A big left-mover can destroy many right-movers.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Treating every adjacent pair as a collision; only (right-mover, left-mover) pairs collide.
