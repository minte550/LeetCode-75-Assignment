# 547. Number of Provinces

**Difficulty:** Medium  
**Pattern:** Graph DFS (Connected Components)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/number-of-provinces.png)

## 1. Problem in My Own Words

isConnected[i][j] = 1 means city i and j are directly connected. A province is a group of cities connected directly or indirectly. Return the number of provinces.

## 2. Key Idea / Pattern

Each DFS from an unvisited city explores one whole province. The number of times I need to start a new DFS is the number of provinces.

## 3. Step-by-Step Approach

1. visited = [False] * n, count = 0.
2. For each city i not visited: run dfs(i) and count += 1.
3. dfs(i): mark visited, then visit each j with isConnected[i][j] == 1 that is not visited.
4. Return count.

## 4. Walkthrough on an Example

**Input:**

```text
isConnected = [[1,1,0],[1,1,0],[0,0,1]]
```

**Trace:**

```text
start 0 -> visits 0 and 1 (province 1)
start 2 -> visits 2 (province 2)
```

**Output:** `2`

## 5. Complexity

**Time Complexity: O(n^2)**

Every cell of the matrix is checked once.

**Space Complexity: O(n)**

Visited array and recursion.

## 6. Edge Cases

- All cities isolated: n provinces.
- All connected: 1.
- Single city: 1.
- Symmetric matrix.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Counting every pair of connected cities instead of the number of groups.
