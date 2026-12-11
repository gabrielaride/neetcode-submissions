class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:

        hash_ = {}
        counter = 0

        for i in range (len(people)):

            if people[i] == limit:
                people[i] = 0
                counter += 1
            
            elif people[i] in hash_.keys():
                people[hash_[people[i]]] = 0
                people[i] = 0
                counter += 1
            
            else:
                compl = limit - people[i]
                hash_[compl] = i
        
        for num in people:
            if num > 0:
                counter += 1


        
        return counter

        