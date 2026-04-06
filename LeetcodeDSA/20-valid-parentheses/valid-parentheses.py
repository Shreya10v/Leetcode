class Solution:
    def isValid(self, s: str) -> bool:
        dict={'(':')','{':'}','[':']'}
        stack=[]
        for char in s:
            if char in dict.keys():
                stack.append(char)
            else:
                if not stack:
                    return False
                if dict[stack[-1]]==char:
                    stack.pop()
                else:
                    return False
        return len(stack)==0
        