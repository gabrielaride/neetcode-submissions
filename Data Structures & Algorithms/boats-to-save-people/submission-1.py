class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:

        resultado = -(-sum(people) // limit)
        return resultado

        