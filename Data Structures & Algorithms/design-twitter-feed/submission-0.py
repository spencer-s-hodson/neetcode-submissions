class Twitter:

    def __init__(self):
        self.feed = []
        self.user_relationships = defaultdict(set)
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.feed.append((userId, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        following = self.user_relationships[userId]
        feed = [tweetId for id, tweetId in self.feed[::-1]
                if id == userId or id in following]
        return feed[:10]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_relationships[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.user_relationships[followerId].discard(followeeId)