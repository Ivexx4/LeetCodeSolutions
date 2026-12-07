class Solution:
    INT_MIN = -(2**31)   # -2147483648
    INT_MAX = 2**31 - 1  #  2147483647

    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)

        # 1. Ignorar espaços em branco à esquerda
        while i < n and s[i] == " ":
            i += 1

        # 2. Determinar o sinal
        sign = 1
        if i < n and (s[i] == "-" or s[i] == "+"):
            sign = -1 if s[i] == "-" else 1
            i += 1

        # 3. Converter dígitos e limitar ao intervalo de 32 bits
        result = 0
        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")

            # Verificar limite antes de multiplicar por 10
            if result > self.INT_MAX // 10 or (
                result == self.INT_MAX // 10 and digit > 7
            ):
                return self.INT_MAX if sign == 1 else self.INT_MIN

            result = result * 10 + digit
            i += 1

        return result * sign