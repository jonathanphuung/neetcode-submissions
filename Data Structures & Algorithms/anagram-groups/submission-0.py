class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        used = [False] * len(strs)

        for i in range(len(strs)):
            if used[i]:
                continue

            group = [strs[i]]
            used[i] = True
            sorted_i = sorted(strs[i])

            for j in range(i + 1, len(strs)):
                if used[j]:
                    continue
                if sorted(strs[j]) == sorted_i:
                    group.append(strs[j])
                    used[j] = True

            output.append(group)

        return output