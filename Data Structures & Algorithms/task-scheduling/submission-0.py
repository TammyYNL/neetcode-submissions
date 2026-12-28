class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # each cycle
        # check cooldown queue, add task back
        # get tasks with the max freq left
        # add to cooldown queue
        # if none task executable, idle

        taskFreq = {}
        for task in tasks:
            taskFreq[task] = taskFreq.get(task, 0) + 1
        
        maxFreq = []
        for task, freq in taskFreq.items():
            maxFreq.append((-freq, task))
        
        heapq.heapify(maxFreq)

        cooldownQueue = deque()
        
        t = 0

        while maxFreq or cooldownQueue:
            if cooldownQueue and cooldownQueue[0][0] < t:
                heapq.heappush(maxFreq, cooldownQueue.popleft()[1])
            if maxFreq:
                negFreq, task = heapq.heappop(maxFreq)
                freq = -negFreq
                if freq > 1:
                    cooldownQueue.append((t+n, (-(freq-1), task)))
            t += 1

        return t



