import heapq
class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        ordered = sorted((arrival, duration, idx) for idx, (arrival, duration) in enumerate(tasks))
        n = len(ordered)
        result = []
        heap = []
        time = 0
        i = 0
        push = heapq.heappush
        pop = heapq.heappop
        while i < n:
            if not heap:
                time = max(time, ordered[i][0])
            while i < n and ordered[i][0] <= time:
                _, duration, idx = ordered[i]
                push(heap, (duration, idx))
                i += 1
            duration, idx = pop(heap)
            time += duration
            result.append(idx)
        result.extend(idx for _, idx in sorted(heap))
        return result