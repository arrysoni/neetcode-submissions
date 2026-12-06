class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        """
        input given is already sorted
        if the first letters (prefix) are the same, then the shorter word comes first; 
        just like in a dictionary

        1. you can have multiple solns: the graphs do not necessarily connect to each other
        2. a cycle is detected: no soln exists; 
        """
        
        # Create the adj list based on the ordering of characters
        adj = { c: set() for w in words for c in w }

        for i in range(len(words) - 1):

            w1, w2 = words[i], words[i+1]

            # Case: The smaller word gets placed before the longer word, especially 
            # when the prefixes are the same
            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            # Case: The above is not the case
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
        
        visit = {} # False=visited, True=current path
        res = []

        # This is a post order dfs
        def dfs(c):

            if c in visit:
                return visit[c]

            visit[c] = True

            for nei in adj[c]:
                if dfs(nei):
                    return True

            # Visited but not in the current path
            visit[c] = False
            res.append(c)

        # We need to reverse the order of the characters
        for c in adj:
            if dfs(c):
                return ""

        res.reverse()
        return "".join(res)

