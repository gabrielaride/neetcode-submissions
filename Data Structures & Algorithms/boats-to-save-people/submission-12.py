class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:

        people.sort()
        pointer1 = 0
        pointer2 = len(people) - 1
        counter = 0
        weight = 0

        while pointer2 > pointer1:

            #print(pointer1, pointer2)

            if people[pointer2] == limit:
                counter += 1
                people[pointer2] = 0
                pointer2 -= 1
            
            elif people[pointer2] + people[pointer1] == limit:
                counter += 1
                people[pointer2] = 0
                people[pointer1] = 0
                pointer2 -= 1
                pointer1 += 1

            elif people[pointer2] + people[pointer1] > limit:
                pointer2 -= 1

            elif people[pointer2] + people[pointer1] < limit:

                weight = people[pointer2] + people[pointer1]

                while weight < limit:
                    pointer1 += 1
                    weight += people[pointer1]
                
                counter += 1

        
        print(people)

        for plp in people:
            if plp != 0:
                counter += 1
        
        return counter



            
            

            


        

        

            

        