# There are three types of edits that can be performed on strings: insert a character, remove a character, or replace a character. Given two strings, write a function to check if they are one edit (or zero edits) away.

def oneAway(s, t):
    # App. - for insert and remove, the lengths of strings are different so a character set would be 1 or -1 at one point only. For replacement, the strings are different at a single point
    # TC - O(n) SC = O(1)
    def oneInsert(s, t):
        index1 = 0
        index2 = 0
        while index1 < len(s) and index2 < len(t):
            if s[index1] != t[index2]:
                if index1 != index2:
                    return False
                index2 += 1
            else:
                index1 += 1
                index2 += 1
        return True
    
    # if abs(len(s)-len(t))==1:
        # arr = [0] * 26
        # for c in s:
        #     arr[ord(c)-ord('a')] += 1
        # for c in t:
        #     arr[ord(c)-ord('a')] -= 1
        # one = False
        # for c in arr:
        #     if c == 1 or c == -1:
        #         if one:
        #             return False
        #         one = True
        # return True
    if len(s) - len(t) == 1:
        return oneInsert(t, s)
    
    elif len(t) - len(s) == 1:
        return oneInsert(s, t)
    
    elif len(s) == len(t):
        diff = False
        for i in range(len(s)):
            if s[i]!=t[i]:
                if diff:
                    return False
                diff = True
        return True
    
    return False


tests = [['pale', 'ple'],
         ['pales', 'pale'],
         ['pale', 'bale'],
         ['pale', 'bake']]

for s, t in tests:
    print(oneAway(s, t))