# 437. Path Sum III

**Difficulty:** Medium  
**Pattern:** Tree DFS + Prefix Sum Hash Map  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-5.png)

## 1. Problem in My Own Words

Count the downward paths (parent to child, starting and ending anywhere) whose node values add up to targetSum.

## 2. Key Idea / Pattern

Like the subarray-sum trick: keep the running sum from the root. A path ending here with sum target exists once for every earlier prefix equal to current - target. Store prefix counts in a dictionary and undo the count when leaving a node.

## 3. Step-by-Step Approach

1. prefix = {0: 1}.
2. dfs(node, cur): cur += node.val.
3. count = prefix[cur - targetSum].
4. prefix[cur] += 1, recurse into both children, then prefix[cur] -= 1.
5. Return the total count.

## 4. Walkthrough on an Example

**Input:**

```text
root = [10,5,-3,3,2,null,11,3,-2,null,1]
targetSum = 8
```

**Trace:**

```text
paths with sum 8: 5 -> 3, 5 -> 2 -> 1, -3 -> 11
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

Each node is visited once with O(1) dictionary work.

**Space Complexity: O(h)**

Dictionary and recursion stack follow the current path.

## 6. Edge Cases

- Empty tree: 0.
- Negative values are fine.
- Paths can start at any node, not only the root.
- Single node equal to the target: 1.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Forgetting to decrement the prefix count when returning, which mixes counts from different branches.
