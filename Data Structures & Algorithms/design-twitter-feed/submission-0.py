class Twitter:

    def __init__(self):
        self.followMap = defaultdict(set)
        self.postMap = defaultdict(list)
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.postMap[userId].append([self.count, tweetId])
        self.count -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        h = []
        res = []

        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if followeeId in self.postMap:
                idx = len(self.postMap[followeeId]) - 1
                count, tweetId = self.postMap[followeeId][idx]
                h.append([count, tweetId, followeeId, idx - 1])
        
        heapq.heapify(h)
        while h and len(res) < 10:
            count, tweetId, followeeId, idx = heapq.heappop(h)
            res.append(tweetId)
            if idx >= 0:
                count, tweetId = self.postMap[followeeId][idx]
                heapq.heappush(h, [count, tweetId, followeeId, idx-1])
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
