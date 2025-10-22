# implement an algorithm to determine if a string has all unique characters. What if you cannot use additional data structures?
def isUnique(s):
    # O(n^2) - two for loops
    # ---------------------------------------------------
    # Approach - sort string and then compare adjacent elements
    # TC - O(nlogn)
    # s = sorted(s)
    # for i in range(1, len(s)):
    #     if s[i] == s[i-1]:
    #         return False
    #     return True
    # ---------------------------------------------------
    # App. - using set and compare lengths
    # TC - O(n) SC - O(n)
    # return len(set(s)) == len(s)
    # ---------------------------------------------------
    # App. - using a boolean list of characters
    # TC - O(1) or O(n) SC - O(1)
    arr = [0] * 256
    for c in s:
        if arr[ord(c)] == 1:
            return False
        arr[ord(c)] = 1
    return True


t = ['abcdef',
     'aabecg',
     'holaa',
     'granik',
     '']
for s in t:
    print(isUnique(s))