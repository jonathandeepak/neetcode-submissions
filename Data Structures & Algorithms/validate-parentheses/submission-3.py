class Solution:
    def isValid(self, s: str) -> bool:
        # values = {')':'(', '}': '{', ']':'['}
        # l,r = 0, len(s) -1
        # while l < r:
        #     if s[l] == values[s[r]]:
        #         l +=1
        #         r -= 1
        #     else:
        #         return False
        # return True
        

        '''
        initiate stack
        initiate hashmap

        for loop
            if i is in hashmap:
                if stack is not empty and stack[i] is equal to hashmap[i]
                    pop from stack
                else 
                    retrun false
            
            else:
                stack append i
        
        return True if stack is empty else return false

        '''
        stack = []
        values = {')':'(', '}': '{', ']':'['}
        for i in s:
            if i in values:
                if stack and stack[-1] == values[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return True if not stack else False


