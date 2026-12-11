class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:

        hash_ = {}
        counter = 0

        for i in range (len(people)):

            if people[i] == limit:
                people[i] = True
                counter += 1
            
            elif people[i] in hash_.keys():
                people[hash_[people[i]]] = True
                people[i] = True
                counter += 1
            
            else:
                compl = limit - people[i]
                hash_[compl] = i


        print(people)
        
        return counter

        