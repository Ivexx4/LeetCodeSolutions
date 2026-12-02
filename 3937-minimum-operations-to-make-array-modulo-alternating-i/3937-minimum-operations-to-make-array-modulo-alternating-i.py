class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        n = len(nums)
        
        # Tabelas para armazenar o custo total de definir o resto 'r' 
        # para todas as posições pares e ímpares
        cost_even = [0] * k
        cost_odd = [0] * k
        
        # Calcular os custos para cada número em relação a cada resto alvo 'r'
        for i in range(n):
            curr_rem = nums[i] % k
            for r in range(k):
                # Distância cíclica mínima para mudar o resto de curr_rem para r
                diff = (r - curr_rem) % k
                # Se quisermos o caminho mais curto usando incrementos e decrementos:
                cost = min(diff, k - diff)
                
                if i % 2 == 0:
                    cost_even[r] += cost
                else:
                    cost_odd[r] += cost
                    
        # Procurar a combinação (x, y) com o menor custo total onde x != y
        min_total_operations = float('inf')
        
        for x in range(k):
            for y in range(k):
                if x != y:
                    total = cost_even[x] + cost_odd[y]
                    if total < min_total_operations:
                        min_total_operations = total
                        
        return min_total_operations
