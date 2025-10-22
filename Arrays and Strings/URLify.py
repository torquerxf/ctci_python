# Write a methjod to replace all spaces in a string with '%20'. You may assume that the string has sufficient space at the end to hold the additional characters, and that you are given the 'true' length of the string.

def urlify(s):
    return '%20'.join(s.split())
    # ----------------------------------------
    # s = list(s)
    # spaces = 0
    # for c in s:
    #     if c == ' ':
    #         spaces += 1
    
    # index = len(s) + spaces * 2
    # s.extend([''] * (spaces * 2))  # make space for '%20'
    
    # for i in range(len(s) - spaces * 2 - 1, -1, -1):
    #     if s[i] == ' ':
    #         s[index - 1] = '0'
    #         s[index - 2] = '2'
    #         s[index - 3] = '%'
    #         index -= 3
    #     else:
    #         s[index - 1] = s[i]
    #         index -= 1

    # return ''.join(s)

s = 'Mr John Smith    '
print(urlify(s))
print(s)