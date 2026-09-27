# WAP to check whether the given string is an anagram or not.

def filterations(s):
    nstr = ""
    for i in s:
        if "A" <= i <= "Z":
            nstr += chr(ord(i) + 32)
        elif "a" <= i <= "z":
            nstr += i
    return nstr


# Logic-2
def isAnagram2(s1, s2):
    s1 = filterations(s1)
    s2 = filterations(s2)
    if len(s1) != len(s2):
        return False
    else:
        dict1 = {}
        dict2 = {}
        for i in range(0, len(s1)):
            if s1[i] in dict1:
                dict1[s1[i]] += 1
            else:
                dict1[s1[i]] = 1
        for i in range(0, len(s2)):
            if s2[i] in dict2:
                dict2[s2[i]] += 1
            else:
                dict2[s2[i]] = 1
        return dict1 == dict2



# Logic-1 [Mam thought in class]
def isAnagram1(s1, s2):
    s1 = filterations(s1)
    s2 = filterations(s2)
    if len(s1) != len(s2):
        return False
    else:
        dict = {}
        for i in range(0, len(s1)):
            if s1[i] in dict:
                dict[s1[i]] = dict[s1[i]] + 1
            else:
                dict[s1[i]] = 1

            if s2[i] in dict:
                dict[s2[i]] = dict[s2[i]] - 1
            else:
                dict[s2[i]] = -1

        for key,value in dict.items():
            if value != 0:
                return False
        return True

s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

flag = isAnagram1(s1, s2)
if flag:
    print("The given strings are anagrams")
else:
    print("The given strings are not anagrams")

flag2 = isAnagram2(s1, s2)
if flag2:
    print("The given strings are Anagrams (logic-2)")
else:
    print("The given strings are Not Anagrams (logic-2)")