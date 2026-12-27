class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0 : return 1
        if x == 0 : return 0

        if n % 2 == 1:
            if n > 0:
                nNew = (n-1) / 2
            else:
                nNew = -1 * ((n+1) / 2)

            halfVal = self.myPow(x, nNew)
            
            solution = x * halfVal * halfVal

        else:
            if n > 0:
                nNew = n / 2
            else:
                nNew = -1 * (n / 2)

            halfVal = self.myPow(x, nNew)
            
            solution = halfVal * halfVal

        
        if n < 0:
            return 1 / solution
        else:
            return solution
       

