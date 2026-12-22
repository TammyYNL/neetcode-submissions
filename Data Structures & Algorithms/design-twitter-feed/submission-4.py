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
        # Heap entry: (-time, userId, index, tweetId)
        maxHeap = []
        result = []

        def add_to_heap(uid, index):
            tweet_id, timestamp = self.tweets[uid][index]
            heapq.heappush(maxHeap, (-timestamp, uid, index, tweet_id))

        relevant_users = self.following[userId] | {userId}

        for uid in relevant_users:
            if self.tweets[uid]:
                add_to_heap(uid, len(self.tweets[uid]) - 1)

        while len(result) < 10 and maxHeap:
            _, uid, index, tId = heapq.heappop(maxHeap)
            result.append(tId)
            # add tweet from the same user to the heap
            if index > 0:
                add_to_heap(uid, index-1)
                
        return result


    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
