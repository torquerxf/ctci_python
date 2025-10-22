# Given two strings, write a method to decide if one is a  permutation of the other.
from collections import Counter
def checkPermutation(s, t):
    # App. - sort the strings and compare
    # O(nlogn)
    # return sorted(s) == sorted(t)
    # ---------------------------------------
    # App. - using hashmaps
    # TC - O(n) SC - O(n)
    # s_dict = Counter(s)
    # t_dict = Counter(t)
    # return s_dict == t_dict
    # App. - using a character set
    # TC - O(n) SC - O(1)
    arr = [0] * 256
    for c in s:
        arr[ord(c)] += 1
    for c in t:
        arr[ord(c)] -= 1
    for c in arr:
        if c != 0:
            return False
    return True
    pass

test = [['acbdef', 'fedcab'],
        ['hello', 'world'],
        ['start', 'tstra']]
for s, t in test:
    print(checkPermutation(s, t))