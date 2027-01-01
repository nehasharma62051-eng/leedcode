
class Solution:
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""

        prefix = strs[0]

        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]

                if prefix == "":
                    return ""

        return prefix


# Main program
strs = ["flower", "flow", "flight"]

obj = Solution()
result = obj.longestCommonPrefix(strs)

print("Longest Common Prefix:", result)
