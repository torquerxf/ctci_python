# Implement a method to perform basic string compression using the counts of repeated characters. For example, the string aabcccccaaa would become a2b1c5a3. If the 'compressed' string would not become smaller than the original string, your method should return the orginal string. You can assume the string has only uppercase and lowercase letters (a-z).

def compress(s):
    # App. - two pointers -> one to stay at the first occurence of new character, second to move right till the character is same as first, we then change the first as second, and repeat
    # TC - O(n + k^2), SC - O(n)
    # can improve that O(k^2) (concatenation) by converting string to list which would be O(1) concatenation resulting into O(n) TC
    first, second = 0, 0
    compressed = ''
    while second < len(s):
        if s[first] != s[second]:
            compressed += s[first]
            compressed += str(second-first)
            first = second
        else:
            second += 1
            if second == len(s):
                compressed += s[first]
                compressed += str(second-first)
    return compressed

s = 'aabcccccaaa'
print(compress(s))