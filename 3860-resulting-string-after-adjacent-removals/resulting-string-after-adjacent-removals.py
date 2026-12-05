class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            open = False
            if not stack:
                stack.append(c)
            elif stack:
                if (stack[-1] == 'a' and c == 'z') or (stack[-1] == 'z' and c == 'a'):
                    stack.pop()
                    open = True


                elif not open and abs(ord(stack[-1]) - ord(c)) == 1:
                    stack.pop()
                else:
                    stack.append(c)
                
        # print("".join(stack))    
        return "".join(stack)