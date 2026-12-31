class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # repeats = Counter(s) 
        # maxk = 1 + k 
        # if any(v > 1 for v in repeats.values()): 
        # return maxk 
        # l = 0 
        # r = 1 
        # freq = defaultdict(int) 
        # freq[s[l]] += 1 
        # freq[s[r]] += 1
        # maxl = 0
        # while r < len(s): 
        #     if s[l] != s[r]:
        #         #replacements = window length - max f 
        #         mostf = max(freq, key = freq.get)
        #         repls = (r - l + 1) - max(freq.values())
        #         if repls <= k:
        #             maxl = max(maxl, r - s + 1)
                
        #     else: 

        #         l += 1 
        # return maxk 
        l = 0
        r = 0
        freq = defaultdict(int)
        maxl = 0

        while r < len(s):
            freq[s[r]] += 1

            while (r - l + 1) - max(freq.values()) > k:
                freq[s[l]] -= 1
                l += 1

            maxl = max(maxl, r - l + 1)
            r += 1

        return maxl