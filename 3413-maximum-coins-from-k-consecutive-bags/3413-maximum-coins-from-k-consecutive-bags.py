class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        def slide(coins):
            coins.sort()
            res = cur = j = 0
            for i in range(len(coins)):
                cur += (coins[i][1] - coins[i][0]+1) * coins[i][2]
                while coins[j][1] < coins[i][1] - k + 1:
                    cur -= (coins[j][1] - coins[j][0] + 1) * coins[j][2]
                    j += 1
                part = max(0, coins[i][1] - k - coins[j][0] + 1) * coins[j][2]
                res = max(res, cur - part)
            return res
        return max(slide(coins), slide([[-r, -l, w] for l, r, w in coins]))
            



        # for r, l, c in coins:
        #     start = r
        #     end = r + k - 1
        #     total = 0
        #     for a, b, v in coins:
        #         overlap = max(0, min(b, end)-max(a, start)+1)
        #         total += overlap * v
        #     maximum = max(maximum, total)

        #     start = l - k + 1
        #     end = l
        #     total = 0
        #     for a, b, v in coins:
        #         overlap = max(0, min(b, end)-max(a, start)+1)
        #         total += overlap * v
        #     maximum = max(maximum, total)
        # return maximum





        # length = 0
        # for i in range(len(coins)):
        #     length = max(length, coins[i][1])
        
        # lst = [0] * (length+1)
        # for i in range(len(coins)):
        #     for j in range(coins[i][0], coins[i][1]+1):
        #         lst[j] = coins[i][2]
        
        # # print(lst)
        # total = sum(lst[:k])
        # maximum = total
        # for i in range(length+1-k):
        #     total -= lst[i]
        #     total += lst[i+k]
        #     maximum = max(maximum, total)
        # return maximum

