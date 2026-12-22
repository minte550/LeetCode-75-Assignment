# 841. Keys and Rooms

**Difficulty:** Medium  
**Pattern:** Graph DFS  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/keys-and-rooms.png)

## 1. Problem in My Own Words

Room 0 is unlocked. Each room contains keys to other rooms. Return true if you can visit every room.

## 2. Key Idea / Pattern

Treat rooms as graph nodes and keys as edges. Run DFS from room 0 and check whether every room was visited.

## 3. Step-by-Step Approach

1. visited = {0}, stack = [0].
2. Pop a room; for each key in rooms[room], if it is not visited, mark and push it.
3. Return len(visited) == len(rooms).

## 4. Walkthrough on an Example

**Input:**

```text
rooms = [[1], [2], [3], []]
```

**Trace:**

```text
visit 0 -> key 1
visit 1 -> key 2
visit 2 -> key 3
visit 3
4 of 4 visited
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(n + e)**

Every room and key is processed once.

**Space Complexity: O(n)**

Visited set and stack.

## 6. Edge Cases

- Room 0 has no keys and there are other rooms: false.
- Single room: true.
- Cycles of keys are handled by visited.
- Keys repeated in different rooms.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Not tracking visited rooms, which loops forever on cycles.
