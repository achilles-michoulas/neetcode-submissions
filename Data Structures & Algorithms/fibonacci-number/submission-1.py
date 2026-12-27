class Solution:
    def fib(self, n: int) -> int:
        a, b = 1, 0

        for _ in range(n):
            nextNum = a + b
            b = a
            a = nextNum
        
        return b

        


        
