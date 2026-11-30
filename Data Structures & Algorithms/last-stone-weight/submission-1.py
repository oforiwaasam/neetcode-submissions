class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        while len(stones) >= 2:
            heapq.heapify_max(stones)
            print(stones)

            x, y = heapq.heappop_max(stones), heapq.heappop_max(stones)
            # if x == y:
            #     stones = stones[2:]
            #     print(stones)
            if x > y:
                
                stones.append(x - y)

        if len(stones) == 1:
            return stones[0]
        else:
            return 0