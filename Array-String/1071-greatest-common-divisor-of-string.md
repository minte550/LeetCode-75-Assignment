<1071>. <Greatesr Common Divisor Of String> — <Easy>  
Accepted code (language: python) 
import math
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2+str1:
            return ""
        size = math.gcd(len(str1),len(str2))
        return str1[:size]
Proof: [alt text](image-1.png)
1. Problem in my own words 
One or two sentences: what is the input, what must be returned?
The problem use two string as a input and it return a string common to both string and made up of both them 
2. Key idea / pattern 
Which technique did I use and why does it fit this problem? I used a conditional clouse if to check if they are contain the some element.
 
3. Step-by-step approach 
Numbered steps describing what the code does. 
    1,exption(conditional cluse) => to return empty string if they are not buit from the some substring 
    2,check gcd by importing math
    3,return from the first elemnt up to the gcd()
       
   
4. Walkthrough on an example 
Trace the code by hand on one example input, showing how 
the important variables change. 
 Variable	Value
    str1	  no change        
    str2	  no change        1

5. Complexity 
Time: O(n+m) because we visit each character in both strings at most once to merge them.

Space: O(n + m) String concatenation creates temporary strings proportional to the input lengths.
 
6. Attempts and mistakes 
Wrong answers, time-limit errors or ideas I tried first, 
and what I changed to get Accepted.

I used print() to call the result but the right is return