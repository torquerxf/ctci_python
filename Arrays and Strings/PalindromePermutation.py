# Give a string, write a function to check if it is a permutation of a palindrome. A palindrome is a word or phrase that is the same forwards and backwards. A permutation is a rearrangement of letters. The palindrome does not need to limited to just dictionary words.
from collections import Counter
def palidromeCheck(s):
    # App. - using hashmaps, store frequencies, if there are multiple characters having odd frequency it won't work
    # TC - O(n)
    clean_s = s.replace(" ", '')
    final_s = clean_s.lower()
    freq = Counter(final_s)
    odd = False
    for f in freq.values():
        if f%2:
            if odd:
                return False
            odd = True
    
    return True
    # bit vector

s = 'tactcoapapa'
print(palidromeCheck(s))