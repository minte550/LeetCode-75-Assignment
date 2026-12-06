<1768>. <Merge Strings Alternately> — <Easy> — <Mid Level
Two Pointers
String
Weekly Contest 229
> 
Accepted code (language: python) 
<class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i=0;
        j=0;
        res = []
        while i < len(word1) and j < len(word2):
            res.append(word1[i]);
            res.append(word2[j]);
            i+=1;
            j+=1;   
        res.append(word1[i:])
        res.append(word2[j:])
        return  "".join(res);>
Proof: [alt text](image.png)
1. Problem in my own words 
One or two sentences: what is the input, what must be returned?
The problem use two string and it connect side by side from both and append in new array. 
2. Key idea / pattern 
Which technique did I use and why does it fit this problem? I used a while loop to get character from both string 
 
3. Step-by-step approach 
Numbered steps describing what the code does. 
    1,intialization 
    2,empity string
    3,while loop(boundery)
        apending
        incriment
    4,apending the remining
    5,return 
        but using join()
4. Walkthrough on an example 
Trace the code by hand on one example input, showing how 
the important variables change. 
 Variable	Value
    i	          1
    j	          1
res	['a', 'p']
5. Complexity 
Time: O(n + m) because we visit each character in both strings at most once to merge them.

Space: O(n + m) because the result stores all characters from both strings.
 
6. Edge cases 
Empty input, single element, duplicates, negatives, etc. 
and how my code handles them. 

One string is empty.
Strings have different lengths.
Strings have equal lengths.
Both strings contain one character.
 
7. Attempts and mistakes 
Wrong answers, time-limit errors or ideas I tried first, 
and what I changed to get Accepted.

I used for loop but the correct loop to solve such problem is while loop