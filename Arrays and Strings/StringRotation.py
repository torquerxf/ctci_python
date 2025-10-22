# Assume you have a method isSubstring which checks if one word is a substring of another. Given two strings, s1 and s2, write a code to check if s2 is a rotation of s1 using only one call to isSubstring (e.g., 'waterbottle' is a rotation of 'erbottlewat')

def checkRotation(s1, s2):
    # App. - 2times of first string would contain every kind of rotation
    if len(s1) == len(s2) and len(s1) > 0:
        s1s1 = s1 + s1
        return s2 in s1s1
        # return isSubstring(s1, s2)
    return False

s1 = 'waterbottle'
s2 = 'erbottlewat'
print(checkRotation(s1, s2))
