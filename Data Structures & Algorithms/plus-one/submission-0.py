class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        s = ""
        for i in digits:
            s += str(i)      # Convert int to string

        t = int(s)
        t += 1

        f = str(t)

        ww = []
        for j in f:
            ww.append(int(j))   # Convert each character back to int

        return ww
        