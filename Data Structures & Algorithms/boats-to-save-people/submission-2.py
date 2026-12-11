class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:

        hash_ = {}
        counter = 0

        for i in range (len(people)):

            if people[i] == limit:
                people[i] = True
                counter += 1
            
            elif people[i] in hash_.values():
                people[i] = True
                counter += 1
            
            else:
                compl = limit - people[i]
                hash_[people[i]] = compl
        print(people)
        
        return counter

        