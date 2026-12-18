# 394. Decode String

**Difficulty:** Medium  
**Pattern:** Stack  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-1.png)

## 1. Problem in My Own Words

Decode a string in the form k[encoded], where encoded is repeated k times. Brackets can be nested.

## 2. Key Idea / Pattern

When a '[' appears, save the string built so far and the repeat count on a stack and start fresh. When a ']' appears, pop them and repeat the inner string k times after the saved text.

## 3. Step-by-Step Approach

1. cur = '' and num = 0.
2. Digit: num = num * 10 + digit.
3. '[': push (cur, num), then reset cur and num.
4. ']': pop (prev, k) and set cur = prev + cur * k.
5. Letter: append to cur.
6. Return cur.

## 4. Walkthrough on an Example

**Input:**

```text
s = "3[a2[c]]"
```

**Trace:**

```text
3 -> num=3
[ -> push ('',3)
a -> cur=a
2 -> num=2
[ -> push ('a',2), cur=''
c -> cur=c
] -> cur = 'a' + 'c'*2 = acc
] -> cur = '' + 'acc'*3 = accaccacc
```

**Output:** `"accaccacc"`

## 5. Complexity

**Time Complexity: O(output length)**

The result is built by repeating strings.

**Space Complexity: O(n)**

The stack holds partial strings.

## 6. Edge Cases

- Multi-digit counts like 10[a].
- Nested brackets.
- Letters outside brackets.
- A string without brackets is returned unchanged.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Reading only one digit for the number; counts can be 10, 100 and so on.
