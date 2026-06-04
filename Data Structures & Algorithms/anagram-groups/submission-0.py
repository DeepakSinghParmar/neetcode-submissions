class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        freq = [0] * 26

        for i in range(len(s)):
            freq[ord(s[i]) - ord('a')] += 1
            freq[ord(t[i]) - ord('a')] -= 1

        return freq == [0] * 26
        
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupList = {}

        for x in strs:
            found = False

            for key in groupList:
                if self.isAnagram(x, key):
                    groupList[key].append(x)
                    found = True
                    break

            if not found:
                groupList[x] = [x]

        return list(groupList.values())
        