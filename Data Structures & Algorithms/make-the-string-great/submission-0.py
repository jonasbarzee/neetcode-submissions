import string
class Solution:
    def makeGood(self, s: str) -> str:
        tgts = list(zip(string.ascii_lowercase, string.ascii_uppercase)) + list(zip(string.ascii_uppercase, string.ascii_lowercase))
        done = False
        while not done:
            done = True
            for tgt in tgts:
                tgt_strn = tgt[0] + tgt[1]
                s_old = s
                s = s.replace(tgt_strn, '')
                if len(s_old) > len(s):
                    done = False
        return s


                



