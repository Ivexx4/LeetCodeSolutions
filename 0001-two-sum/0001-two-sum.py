class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mapa = {}  # Dicionário para guardar {valor: índice}
    
        for i, num in enumerate(nums):
            complemento = target - num
        
            if complemento in mapa:
                # Se o complemento existe, retornamos o índice guardado e o atual
                return [mapa[complemento], i]
        
            # Se não existe, guardamos o número atual para futuras verificações
            mapa[num] = i