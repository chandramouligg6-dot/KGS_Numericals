# Group Anagrams

def buildOccStr(s):
    ascii = [0] * 26 # builds an array of 0 as default value with lenght 26
    for i in range(0, len(s)):
        # connect character of s to index of ascii array
        ascii[ord(s[i]) -97] = ascii[ord(s[i]) -97] + 1 

    nstr = ""
    for i in range(0, len(ascii)):
        # connect index to character of ascii array
        if ascii[i] > 0:
            nstr = nstr + chr(i + 97) # converting index to character 
            nstr = nstr + chr(ascii[i] + 48) # converting value to character 
    return nstr

word = input("Enter a Word: ")
print(buildOccStr(word))