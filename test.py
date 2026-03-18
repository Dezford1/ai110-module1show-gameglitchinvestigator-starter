def reverseVowels(s):
        """
        :type s: str
        :rtype: str
        """
        vowels = ["a", "e", "i", "o", "u"]
        reverse_v = []
        for i in s:
            if i in vowels:
                reverse_v.append(i.lower())
        reverse_v.reverse()
        n = 0
        for i in s:
            if i in vowels:
                s.replace(i, reverse_v[n])
                n += 1
        return s

print(reverseVowels("IceCreame"))

