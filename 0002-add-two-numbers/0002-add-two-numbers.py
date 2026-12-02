class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode(0)
        atual = dummy
        carry = 0
        
        while l1 or l2 or carry:
            # Extrair valores ou 0 se a lista terminou
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            
            # divmod devolve (soma // 10, soma % 10)
            carry, out = divmod(v1 + v2 + carry, 10)
            
            atual.next = ListNode(out)
            atual = atual.next
            
            # Avançar ponteiros de forma segura
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            
        return dummy.next
