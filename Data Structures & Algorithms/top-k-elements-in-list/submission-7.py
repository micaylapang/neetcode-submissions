class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hash map: element --> freq, sort by descending freq, turn to array, return top k vals
        count = Counter(nums) # O n 
        #return sorted(count, key=count.get, reverse=True)[:k] O mlogm
        #return heapq.nlargest(k, count, key=count.get) # m log k 
        # O (n + m logk) , space O (m)

        # bucket sort: O n 
        count = Counter(nums) # vals -> freqs
        #list where i represents freq, length = max occurences = len(m)
        freq = [[] for i in range(len(nums) + 1)]
        for num, frq in count.items(): 
            freq[frq].append(num)
        topk = []
        i = len(freq) - 1 
        while len(topk) < k and i >= 0: 
            for n in freq[i]: 
                topk.append(n)
                if len(topk) == k: 
                    return topk
            i -= 1 
        # take top k elements from decr idx 
        # for i in range(len(freq)-1, 0, -1): #skip 0, no element has 0 freq 
        #     for num in freq[i]: 
        #         topk.append(num)
        #         if len(topk) == k: 
        #             return topk 
        # return topk






