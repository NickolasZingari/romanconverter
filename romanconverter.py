class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        numbers = {
            "i" : 1,
            "v" : 5,
            "x" : 10,
            "l" : 50,
            "c" : 100,
            "d" : 500,
            "m" : 1000
        }

        formater = s.lower()
        values = formater
        rep = len(values)
        n = 0
        soma = 0
        while n < (rep):
            if (n+1 < rep) and (numbers[values[n]] < numbers[values[n+1]]):
                soma = soma + (numbers[values[n+1]] - numbers[values[n]])
                n += 2
            else:
                soma = soma + numbers[values[n]]
                n += 1
        return soma

