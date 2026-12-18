# 933. Number of Recent Calls

**Difficulty:** Easy  
**Pattern:** Queue (deque)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/number-of-recent-calls.png)

## 1. Problem in My Own Words

Implement RecentCounter: ping(t) records a request at time t (ms) and returns how many requests happened in [t - 3000, t]. Calls come in strictly increasing t.

## 2. Key Idea / Pattern

Times only increase, so old requests are at the front of a queue. Add the new time to the back and remove from the front while the time is older than t - 3000. The queue size is the answer.

## 3. Step-by-Step Approach

1. Keep a deque of times.
2. In ping: append t.
3. While the front is smaller than t - 3000, popleft.
4. Return len(queue).

## 4. Walkthrough on an Example

**Input:**

```text
ping(1), ping(100), ping(3001), ping(3002)
```

**Trace:**

```text
ping(1)    -> [1]                  1
ping(100)  -> [1,100]              2
ping(3001) -> [1,100,3001]         3  (1 >= 1)
ping(3002) -> remove 1 (< 2) -> [100,3001,3002]  3
```

**Output:** `1, 2, 3, 3`

## 5. Complexity

**Time Complexity: O(1) amortized per ping**

Each time is added and removed once.

**Space Complexity: O(W)**

The queue holds only pings from the last 3000 ms.

## 6. Edge Cases

- First ping: returns 1.
- Pings exactly 3000 ms apart are both counted (the range is inclusive).
- Many pings at close times.
- Time never decreases, so no sorting is needed.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using a list with pop(0), which is O(n); a deque pops from the left in O(1).
