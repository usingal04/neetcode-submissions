class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        seen = set()
        n = len(points)
        total_cost = 0
        heap = [(0, 0)]

        while heap:
            dist, i = heapq.heappop(heap)
            if i in seen:
                continue
            
            xi, yi = points[i]
            seen.add(i)
            total_cost += dist

            for j in range(n):
                if j not in seen:
                    xj, yj = points[j]
                    nei_dist = abs(xi-xj) + abs(yi-yj)
                    heapq.heappush(heap, [nei_dist, j])
            
        return total_cost
                    