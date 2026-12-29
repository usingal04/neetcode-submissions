class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        if endWord not in wordList:
            return 0
        
        wordList.append(beginWord)
        d = defaultdict(list)

        for w in wordList:
            for j in range(len(w)):
                pattern = w[:j] + '*' + w[j+1:]
                d[pattern].append(w)
        
        q = deque([beginWord])
        seen = set([beginWord])

        res = 1

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                else:
                    for j in range(len(word)):
                        pattern = word[:j] + '*' + word[j+1:]
                        for nei in d[pattern]:
                            if nei not in seen:
                                seen.add(nei)
                                q.append(nei)
            res += 1
        
        return 0