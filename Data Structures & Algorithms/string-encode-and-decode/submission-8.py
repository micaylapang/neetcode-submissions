class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(str(len(s)) + '#' + s for s in strs)

    def decode(self, s: str) -> List[str]:
        cs = s 
        lst = []
        i = 0 
        while cs != '': 
            l, st = cs.split("#", 1)
            lst.append(st[:int(l)])
            cs = st[int(l):]
        return lst


# [#strs][len of each str]