import time

class Twitter:

    def __init__(self):
        # userId -> set of followee
        self.following = defaultdict(set)
        # userId -> list of tweets
        self.tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((tweetId, time.time()))

    def getNewsFeed(self, userId: int) -> List[int]:
        # time, userId, index, tweetId
        maxHeap = []
        result = []
        
        num_tweets = len(self.tweets[userId])
        if num_tweets > 0:
            latest_tweet = self.tweets[userId][num_tweets-1]
            heapq.heappush(maxHeap, (-latest_tweet[1], userId, num_tweets-1, latest_tweet[0]))

        for followee in self.following[userId]:
            num_tweets = len(self.tweets[followee])
            if num_tweets > 0:
                latest_tweet = self.tweets[followee][num_tweets-1]
                heapq.heappush(maxHeap, (-latest_tweet[1], followee, num_tweets-1, latest_tweet[0]))

        while len(result) < 10 and maxHeap:
            _, uId, index, tId = heapq.heappop(maxHeap)
            result.append(tId)
            # add tweet from the same user to the heap
            if index-1 >= 0:
                tweet_to_add = self.tweets[uId][index-1]
                heapq.heappush(maxHeap, (-tweet_to_add[1], uId, index-1, tweet_to_add[0]))
                
        return result


    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
