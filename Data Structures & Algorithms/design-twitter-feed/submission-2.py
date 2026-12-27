class Twitter:

    def __init__(self):
        self.user_tweets = defaultdict(list)
        self.followings = defaultdict(set)
        self.total_tweets = 0


    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.user_tweets[userId], (-self.total_tweets, tweetId))
        self.total_tweets +=1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        cur_max = []
        for i, followee in enumerate(self.followings[userId]):
            followee_tweets = self.user_tweets[followee][:11]
            for tweet in self.user_tweets[followee]:
                heapq.heappush(cur_max, tweet)
        
        own_tweets = self.user_tweets[userId][:11]
        for tweet in own_tweets:
                heapq.heappush(cur_max, tweet) 

        res = []
        #print(cur_max)
        for _ in range(10):
            if cur_max:
                res.append(heapq.heappop(cur_max)[1])
        return res

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followings[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followings[followerId]:
            self.followings[followerId].remove(followeeId)
        
