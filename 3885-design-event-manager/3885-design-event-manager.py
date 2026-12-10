import heapq

class EventManager:

    def __init__(self, events: list[list[int]]):
        self.rank = {}
        self.events = []
        for event_id, rank in events:
            self.rank[event_id] = -rank
            heapq.heappush(self.events, (-rank, event_id))

    def updatePriority(self, event_id: int, new_priority: int) -> None:
        self.rank[event_id] = -new_priority
        heapq.heappush(self.events, (-new_priority, event_id))
        
    def pollHighest(self) -> int:
        while self.events:
            rank, event_id = heapq.heappop(self.events)
            if event_id in self.rank and rank == self.rank[event_id]:
                del self.rank[event_id]
                return event_id
        return -1


# Your EventManager object will be instantiated and called as such:
# obj = EventManager(events)
# obj.updatePriority(eventId,newPriority)
# param_2 = obj.pollHighest()