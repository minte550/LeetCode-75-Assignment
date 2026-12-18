# 649. Dota2 Senate

**Difficulty:** Medium  
**Pattern:** Queue / Greedy Simulation  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/dota2-senate.png)

## 1. Problem in My Own Words

Radiant and Dire senators vote in rounds; each may ban one opponent's right to vote. The party left with senators announces victory. Return Radiant or Dire.

## 2. Key Idea / Pattern

Each senator should ban the next opponent who would vote. Keep two queues of indexes. Compare the front of each queue: the smaller index votes first and bans the other; the winner goes back to the end of the line with index + n (the next round).

## 3. Step-by-Step Approach

1. Put the indexes of R senators in one deque and D senators in another.
2. While both are non-empty, pop both fronts r and d.
3. If r < d, Radiant wins this duel: append r + n to the Radiant queue; else append d + n to Dire.
4. Return the party whose queue is not empty.

## 4. Walkthrough on an Example

**Input:**

```text
s = "RDD"
```

**Trace:**

```text
radiant=[0]  dire=[1,2]  n=3
0 vs 1 -> 0 wins -> radiant=[3], dire=[2]
3 vs 2 -> 2 wins -> dire=[5], radiant=[]
```

**Output:** `"Dire"`

## 5. Complexity

**Time Complexity: O(n)**

Each duel removes one senator, so at most n duels.

**Space Complexity: O(n)**

Two queues.

## 6. Edge Cases

- One senator: that party wins.
- All same party: that party wins.
- Alternating RDRD: the first senator's party wins.
- Tie in index never happens because indexes are unique.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Not adding n to the winner's index, so they would vote too early in the next round.
