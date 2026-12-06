class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        """
        Goal: work out the alien alphabet from a list of words that is
        already sorted in that alphabet.

        Approach:
          1. Build a graph: an edge a -> b means "a comes before b".
          2. Topologically sort the graph with DFS.

        Things to remember:
          - Only ADJACENT words need comparing (sorted order is transitive).
          - Only the FIRST differing letter of a pair tells us anything.
          - If a longer word comes before its own prefix ("apple" before
            "app"), the input is invalid -> return "".
          - A cycle (a before b AND b before a) means no valid alphabet -> "".
          - Letters with no rules between them can go in any order, so
            more than one answer can be correct.
        """

        # Graph: every letter -> set of letters that must come AFTER it.
        # Start every letter with an empty set so letters with no rules
        # still end up in the answer.
        adj = {c: set() for w in words for c in w}

        # Compare each pair of neighbouring words to find ordering rules
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))

            # Invalid input: w2 is a prefix of w1, but w1 came first.
            # e.g. "apple" before "app" -> no alphabet can explain this
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            # Find the first position where the words differ.
            # That letter in w1 must come before that letter in w2.
            # e.g. "wrt" vs "wrf" -> differ at t/f -> add edge t -> f
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break  # later letters tell us nothing about the order

        # Each letter's state during DFS:
        #   not in visit -> not explored yet
        #   True         -> on the CURRENT path (still being explored)
        #   False        -> fully finished and already added to res
        visit = {}
        res = []  # letters in post-order (this comes out reversed)

        # Post-order DFS: returns True if a cycle is found
        def dfs(c):
            if c in visit:
                # True  -> we came back to a letter on our current path = cycle
                # False -> letter already finished earlier = no problem
                return visit[c]

            visit[c] = True  # mark as "on the current path"

            # Visit every letter that must come after c.
            # If any of them finds a cycle, pass True up right away.
            for nei in adj[c]:
                if dfs(nei):
                    return True

            # Everything after c is done -> c is finished.
            # Add c only AFTER all letters that come after it (post-order).
            visit[c] = False
            res.append(c)
            return False  # no cycle found from c

        # Run DFS from every letter. The graph may have separate pieces,
        # so a single DFS might not reach every letter.
        for c in adj:
            if dfs(c):  # True -> cycle -> no valid alphabet
                return ""

        # Post-order puts the LAST letter first, so reverse it.
        # e.g. [f, t, r, e, w] -> [w, e, r, t, f]
        res.reverse()
        return "".join(res)